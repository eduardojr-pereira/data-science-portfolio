"""Responsibility: Reproducible paired Hangman benchmark.
Boundaries: Private evidence stored externally; explicit execution only.
"""
from __future__ import annotations
from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
import random
import sqlite3
import statistics
import time

from engine import Game, Outcome, fold
from strategies import Guesser, Strategy, information_gain, revelation_pattern
from vocabulary import Vocabulary, LEVELS

SEED = 'hangman08-20261208-v1'
PRIOR_SEED = 'hangman04-20261208-v1'
LANGUAGES = ('en', 'pt-BR')
SCENARIOS = ('closed', 'unseen')
N = 500


def rank(*parts):
    return hashlib.sha256('|'.join(map(str, parts)).encode()).hexdigest()


def reserved(word):
    return int(rank(PRIOR_SEED, fold(word))[:16], 16) % 100 >= 80


def sample(vocab, n=N):
    """Allocate a folded group once, then select equally by game level."""
    groups = {}
    for entry in vocab.entries:
        if not entry.draw_candidate or not reserved(entry.word):
            continue
        key = fold(entry.word)
        priority = rank(SEED, 'representative', vocab.language, entry.word)
        if key not in groups or priority < groups[key][0]:
            groups[key] = (priority, entry)
    strata = defaultdict(list)
    for key, (_, entry) in groups.items():
        strata[entry.difficulty_game].append((rank(SEED, 'sample', vocab.language, key), entry))
    selected = {level: sorted(strata[level], key=lambda pair: pair[0])[:n] for level in LEVELS}
    if any(len(rows) != n for rows in selected.values()):
        raise ValueError('Insufficient unique reserved groups')
    return [dict(language=vocab.language, level=level, word=selected[level][i][1].word,
                 folded=fold(selected[level][i][1].word), index=i)
            for i in range(n) for level in LEVELS]


def plan(vocabs, n=N):
    samples = {v.language: sample(v, n) for v in vocabs}
    rows = [r for pair in zip(*(samples[v.language] for v in vocabs)) for r in pair]
    assert len({(r['language'], r['folded']) for r in rows}) == len(rows)
    return rows


def references(vocab, selected):
    excluded = {r['folded'] for r in selected if r['language'] == vocab.language}
    closed = vocab.reference()
    unseen = tuple(w for w in closed if fold(w) not in excluded)
    assert excluded <= {fold(w) for w in closed}
    assert not excluded & {fold(w) for w in unseen}
    return {'closed': closed, 'unseen': unseen}


class ObservedGuesser(Guesser):
    """Observe the canonical candidate query without changing its result."""
    observed = None
    def candidates(self, state):
        self.observed = super().candidates(state)
        return self.observed


def play(secret, strategy, guesser, seed):
    if strategy == Strategy.RANDOM:
        guesser = Guesser((), random.Random(seed))
    game = Game(secret)
    guesses = hits = fallback = observed_turns = 0
    reductions, gains = [], []
    elapsed = 0
    while not game.finished:
        state = game.public
        if isinstance(guesser, ObservedGuesser):
            guesser.observed = None
        start = time.perf_counter_ns()
        choice = guesser.choose(strategy, state)
        elapsed += time.perf_counter_ns() - start
        candidates = getattr(guesser, 'observed', None)
        result = game.guess(choice)
        if result not in (Outcome.HIT, Outcome.MISS):
            raise RuntimeError('Illegal strategy decision')
        guesses += 1
        hits += result == Outcome.HIT
        if candidates is not None:
            observed_turns += 1
            if not candidates:
                fallback += 1
            else:
                counts = Counter(revelation_pattern(w, choice) for w in candidates)
                actual = sum(1 << i for i,c in enumerate(game.public.mask) if c == choice)
                reductions.append(1 - counts[actual]/len(candidates))
                gains.append(information_gain(counts.values()))
        if guesses > 26:
            raise RuntimeError('Exceeded alphabet')
    return dict(win=int(game.won), errors=len(game.incorrect), guesses=guesses, hits=hits,
                choice_ns=elapsed, fallback=fallback, observed_turns=observed_turns,
                reduction_sum=sum(reductions), gain_sum=sum(gains), measured_turns=len(gains))


FIELDS = ('win','errors','guesses','hits','choice_ns','fallback','observed_turns','reduction_sum','gain_sum','measured_turns')


def connect(path, protocol):
    db = sqlite3.connect(path)
    db.execute('PRAGMA synchronous=FULL')
    db.execute('CREATE TABLE IF NOT EXISTS metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL)')
    db.execute('CREATE TABLE IF NOT EXISTS results (trial TEXT PRIMARY KEY, language TEXT NOT NULL, level TEXT NOT NULL, scenario TEXT NOT NULL, strategy TEXT NOT NULL, word_id TEXT NOT NULL, win INTEGER, errors INTEGER, guesses INTEGER, hits INTEGER, choice_ns INTEGER, fallback INTEGER, observed_turns INTEGER, reduction_sum REAL, gain_sum REAL, measured_turns INTEGER)')
    existing = db.execute("SELECT value FROM metadata WHERE key='protocol'").fetchone()
    serialized = json.dumps(protocol, sort_keys=True, separators=(',',':'))
    if existing is None:
        if db.execute('SELECT COUNT(*) FROM results').fetchone()[0]: raise RuntimeError('Missing protocol')
        db.execute('INSERT INTO metadata VALUES (?,?)', ('protocol',serialized)); db.commit()
    elif existing[0] != serialized:
        raise RuntimeError('Resume protocol mismatch')
    if db.execute('PRAGMA quick_check').fetchone()[0] != 'ok': raise RuntimeError('Database integrity failure')
    return db


def trials(rows):
    for r in rows:
        word_id=rank(SEED,'word',r['language'],r['folded'])
        for scenario in SCENARIOS:
            for strategy in Strategy:
                yield rank(SEED,word_id,scenario,strategy.value), r, scenario, strategy, word_id


def existing_trials(db, rows):
    expected={tid:(r['language'],r['level'],scenario,strategy.value,word_id) for tid,r,scenario,strategy,word_id in trials(rows)}
    done=set()
    for row in db.execute('SELECT * FROM results'):
        tid,*values=row
        if tid not in expected or tuple(values[:5])!=expected[tid]: raise RuntimeError('Unexpected completed trial')
        m=dict(zip(FIELDS,values[5:]))
        if any(type(m[k]) is not int for k in FIELDS if k not in ('reduction_sum','gain_sum')):
            raise RuntimeError('Invalid saved integer result')
        if any(type(m[k]) not in (int,float) or not math.isfinite(m[k]) for k in ('reduction_sum','gain_sum')):
            raise RuntimeError('Invalid saved real result')
        if not (m['win'] in (0,1) and 0<=m['errors']<=6 and 1<=m['guesses']<=26 and m['hits']+m['errors']==m['guesses'] and (m['win']==1)==(m['errors']<6) and m['choice_ns']>=0 and 0<=m['fallback']<=m['observed_turns']<=m['guesses'] and m['measured_turns']==m['observed_turns']-m['fallback'] and 0<=m['reduction_sum']<=m['measured_turns'] and 0<=m['gain_sum']<=26*m['measured_turns'] and all(math.isfinite(m[k]) for k in FIELDS)):
            raise RuntimeError('Invalid saved result')
        if values[3] in ('random','frequency') and m['observed_turns']!=0: raise RuntimeError('Unexpected observation')
        if values[3] in ('adaptive','entropy') and m['observed_turns']!=m['guesses']: raise RuntimeError('Missing observation')
        done.add(tid)
    return done


def execute(db, rows, vocabs, *, allow_long=False, pilot_limit=5400):
    done=existing_trials(db,rows)
    total=len(rows)*8
    if len(done)==total: return True
    paused=db.execute("SELECT value FROM metadata WHERE key='pilot_pause'").fetchone()
    if paused and paused[0]=='yes' and not allow_long:
        print('PAUSED | previously recorded pilot threshold; use --continue-long after review',flush=True)
        return False
    guessers={}
    for v in vocabs:
        for scenario, ref in references(v,rows).items():
            guessers[v.language,scenario]=ObservedGuesser(ref)
    pilot={t[0] for t in trials(rows) if t[1]['index']<2}
    began=time.monotonic(); new=0
    prior=db.execute("SELECT value FROM metadata WHERE key='pilot_seconds'").fetchone()
    pilot_seconds=float(prior[0]) if prior else 0.0
    if pilot<=done and len(done)==len(pilot) and pilot_seconds/len(pilot)*(total-len(done))>pilot_limit and not allow_long:
        db.execute("INSERT OR REPLACE INTO metadata VALUES ('pilot_pause','yes')"); db.commit()
        print('PAUSED | pilot threshold exceeded; review before continuing',flush=True); return False
    for tid,r,scenario,strategy,word_id in trials(rows):
        if tid in done: continue
        trial_start=time.monotonic()
        metrics=play(r['word'],strategy,guessers[r['language'],scenario],int(rank(SEED,'random',word_id)[:16],16))
        db.execute('INSERT INTO results VALUES ('+','.join('?'*16)+')', (tid,r['language'],r['level'],scenario,strategy.value,word_id,*(metrics[k] for k in FIELDS)))
        if tid in pilot:
            pilot_seconds+=time.monotonic()-trial_start
            db.execute("INSERT OR REPLACE INTO metadata VALUES ('pilot_seconds',?)",(str(pilot_seconds),))
        db.commit(); done.add(tid); new+=1
        if new%100==0 or len(done)==total: print(f'BENCHMARK | {len(done):,}/{total:,} committed | elapsed {time.monotonic()-began:.1f}s',flush=True)
        if tid in pilot and pilot<=done:
            estimate=pilot_seconds/len(pilot)*(total-len(done))
            print(f'PILOT | {len(pilot)} retained trials | rough remaining {estimate/60:.1f} min',flush=True)
            if estimate>pilot_limit and not allow_long:
                db.execute("INSERT OR REPLACE INTO metadata VALUES ('pilot_pause','yes')"); db.commit()
                print('PAUSED | pilot exceeds 90-minute planning threshold; use --continue-long to resume',flush=True)
                return False
    assert len(existing_trials(db,rows))==total
    return True


def summary(db):
    groups=defaultdict(list)
    for row in db.execute('SELECT language,level,scenario,strategy,'+','.join(FIELDS)+' FROM results ORDER BY trial'):
        groups[tuple(row[:4])].append(dict(zip(FIELDS,row[4:])))
    out=[]
    for key, items in sorted(groups.items()):
        n=len(items); sums={k:sum(m[k] for m in items) for k in FIELDS}; p=sums['win']/n
        z=1.959963984540054; d=1+z*z/n; center=(p+z*z/(2*n))/d; half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
        out.append(dict(zip(('language','level','scenario','strategy'),key), n=n, win_rate=p, wilson_low=0.0 if p==0 else max(0,center-half),wilson_high=1.0 if p==1 else min(1,center+half),mean_errors=sums['errors']/n,mean_guesses=sums['guesses']/n,hit_rate=sums['hits']/sums['guesses'],mean_choice_ms=sums['choice_ns']/n/1e6, fallback_rate=sums['fallback']/sums['observed_turns'] if sums['observed_turns'] else None,mean_candidate_reduction=sums['reduction_sum']/sums['measured_turns'] if sums['measured_turns'] else None,mean_expected_gain_bits=sums['gain_sum']/sums['measured_turns'] if sums['measured_turns'] else None))
    return out


def paired(db):
    """Paired win differences vs random; descriptive, not independent trials."""
    groups=defaultdict(dict)
    for lang,level,scenario,strategy,word_id,win in db.execute('SELECT language,level,scenario,strategy,word_id,win FROM results'):
        groups[lang,level,scenario,word_id][strategy]=win
    result=defaultdict(Counter)
    for (lang,level,scenario,_), vals in groups.items():
        if len(vals)!=4: raise RuntimeError('Incomplete paired results')
        for s in ('frequency','adaptive','entropy'):
            result[lang,level,scenario,s][vals[s]-vals['random']]+=1
    return [dict(zip(('language','level','scenario','strategy'),key),wins_only=c[1],losses_only=c[-1],ties=c[0],paired_difference=(c[1]-c[-1])/sum(c.values())) for key,c in sorted(result.items())]


def linguistics(vocab):
    lengths=Counter(); letters=Counter(); bigrams=Counter(); presence=Counter(); zipf=Counter(); transitions=Counter(); accented=0
    for e in vocab.entries:
        w=fold(e.word); lengths[len(w)]+=1; letters.update(w); presence.update(set(w)); bigrams.update(w[i:i+2] for i in range(len(w)-1)); zipf[e.zipf_x100//100]+=1; transitions[e.difficulty_proxy,e.difficulty_game]+=1; accented+=w!=e.word
    return dict(language=vocab.language,entries=len(vocab.entries),folded_groups=len({fold(e.word) for e in vocab.entries}),accented=accented,lengths=dict(sorted(lengths.items())),letters=dict(sorted(letters.items())),presence=dict(sorted(presence.items())),bigrams=dict(bigrams.most_common(20)),zipf=dict(sorted(zipf.items())),letter_entropy=information_gain(letters.values()),difficulty_transitions={'|'.join(k):v for k,v in sorted(transitions.items())})
