"""Responsibility: Check Hangman rules, vocabulary, strategies and saved figure contracts.
Boundaries: No acquisition or benchmark execution; figure reproduction is separate.
"""
import json
from pathlib import Path
import random
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from engine import Game, MAX_ERRORS, Outcome, fold, letter, spelling
from hangman import DRAWINGS, MESSAGES, run_game
from strategies import Guesser, Strategy, consistent, information_gain, revelation_pattern
from vocabulary import COLUMNS, DrawSession, Entry, Vocabulary


def assert_scientific_fields(*traces):
    for field in ('x', 'y', 'z', 'customdata', 'error_x', 'error_y', 'type'):
        assert all((field in trace) == (field in traces[0]) for trace in traces), field
        if field in traces[0]:
            assert all(trace[field] == traces[0][field] for trace in traces), field


class GameTests(unittest.TestCase):
    def test_normalize_and_validate(self):
        self.assertEqual(fold('maçã'), 'maca')
        self.assertEqual(spelling('  MAÇÃ '), 'maçã')
        for text in ('', 'AB C', 'ABC3', 'ABC-', 'ßaa', 'İaa', 'aa', 'a'*21):
            with self.subTest(text=text), self.assertRaises(ValueError): spelling(text)

    def test_win_repeated_letters(self):
        game = Game('BABA')
        self.assertEqual(game.guess('b'), Outcome.HIT)
        self.assertEqual(game.masked, 'b _ b _')
        self.assertEqual(game.guess('a'), Outcome.HIT)
        self.assertTrue(game.won)
        self.assertFalse(game.lost)
        self.assertEqual(game.answer, 'baba')

    def test_accented_display_and_repeat(self):
        game = Game('maçã')
        self.assertEqual(game.guess('á'), Outcome.HIT)
        self.assertEqual(game.masked, '_ a _ ã')
        self.assertEqual(game.guess('a'), Outcome.REPEATED)
        self.assertEqual(game.guess('ç'), Outcome.HIT)
        self.assertEqual(game.guess('m'), Outcome.HIT)
        self.assertEqual(game.answer, 'maçã')

    def test_repeated_miss_does_not_count(self):
        game = Game('gato'); game.guess('z')
        self.assertEqual(game.guess('Z'), Outcome.REPEATED)
        self.assertEqual(game.incorrect, ('z',))

    def test_invalid_guess_does_not_count(self):
        game = Game('gato')
        for value in ('12', '', 'AB', '@', 'ß', '😀'):
            self.assertEqual(game.guess(value), Outcome.INVALID)
        self.assertEqual(game.incorrect, ())
        self.assertEqual(game.public.tried, frozenset())

    def test_loses_at_limit(self):
        game = Game('gato')
        for c in 'bcdefh': game.guess(c)
        self.assertEqual(len(game.incorrect), MAX_ERRORS)
        self.assertTrue(game.lost)
        self.assertEqual(game.guess('a'), Outcome.FINISHED)
        self.assertEqual(game.answer, 'gato')
        self.assertEqual(len(DRAWINGS), MAX_ERRORS+1)

    def test_bad_secret(self):
        with self.assertRaises(ValueError): Game('duas palavras')

    def test_public_state_does_not_expose_secret(self):
        a,b = Game('gato'),Game('rato')
        for c in 'az': a.guess(c); b.guess(c)
        self.assertEqual(a.public,b.public)
        self.assertIsNone(a.answer)
        self.assertEqual(set(vars(a.public)), {'mask','tried','misses'})
        with self.assertRaises(AttributeError): a.public.mask = ()

    def test_guess_unicode(self):
        self.assertEqual(letter('Ç'), 'c')
        self.assertEqual(letter(' Á '), 'a')


class VocabularyTests(unittest.TestCase):
    def setUp(self):
        self.rows = [['maçã',400,'easy','easy',True], ['maca',350,'medium','medium',True],
                     ['gato',450,'easy','easy',True], ['rato',200,'hard','hard',False]]

    def load(self, rows):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d); (p/'pt_br.json').write_text(json.dumps({'columns':COLUMNS,'dictionary':'pt_BR','rows':rows}),encoding='utf-8')
            return Vocabulary.load(p,'pt-BR')

    def test_schema_and_full_reference(self):
        v = self.load(self.rows)
        self.assertEqual(v.reference(), ('maçã','maca','gato','rato'))
        self.assertEqual([e.word for e in v.pool('easy')], ['maçã','gato'])
        self.assertEqual(v.pool('hard'),())

    def test_schema_rejects_duplicate_and_wrong_type(self):
        for rows in (self.rows + [self.rows[0]], [['gato',400,'easy','easy',1]], [['gato',True,'easy','easy',True]]):
            with self.assertRaises(ValueError): self.load(rows)

    def test_schema_rejects_malformed_rows(self):
        for rows in (None, {}, [None], ['abcde'], [[123,400,'easy','easy',True]],
                     [['gato',400,'easy','easy']], [['gato',400,[], 'easy',True]]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                self.load(rows)

    def test_seed_and_no_folded_repetition(self):
        v = self.load(self.rows)
        a,b = DrawSession(random.Random(42)),DrawSession(random.Random(42))
        chosen = [a.choose(v,'easy'),a.choose(v,'easy')]
        self.assertEqual(chosen,[b.choose(v,'easy'),b.choose(v,'easy')])
        self.assertEqual(len(set(chosen)),2)
        for level in ('easy','medium','hard'):
            with self.assertRaises(LookupError): a.choose(v,level)


class StrategyTests(unittest.TestCase):
    def test_frequency_uses_presence_not_occurrence(self):
        g = Guesser(['aaaa','bbbb','bcdd','bcde'])
        self.assertEqual(g.choose('frequency',Game('gato').public),'b')

    def test_candidate_filter_exact_revelation_and_misses(self):
        g = Guesser(['baba','baca','bada','baza','baaa','caba','babe'])
        game=Game('baba'); game.guess('a'); game.guess('z'); game.guess('b')
        self.assertEqual(g.candidates(game.public),('baba',))
        game=Game('baba'); game.guess('a'); game.guess('z')
        self.assertEqual(g.candidates(game.public),('baba','baca','bada','caba'))

    def test_folded_dedup(self):
        self.assertEqual(Guesser(['maca','maçã']).candidates(Game('maca').public),('maca',))

    def test_adaptive_uses_length(self):
        g=Guesser(['abc','bcd','bce','xxxx','xxyy','xxzz','xxyz'])
        self.assertEqual(g.choose('frequency',Game('abc').public),'x')
        self.assertEqual(g.choose('adaptive',Game('abc').public),'b')

    def test_entropy_exact_patterns_and_zero(self):
        self.assertEqual(revelation_pattern('baba','a'),10)
        self.assertEqual(revelation_pattern('baba','z'),0)
        self.assertAlmostEqual(information_gain([1,1,2,0]),1.5)
        self.assertEqual(information_gain([4]),0)
        g=Guesser(['abc','bac','bca','bbb'])
        self.assertEqual(g.choose('entropy',Game('abc').public),'a')

    def test_ties_and_unseen_fallback(self):
        g=Guesser(['abc','bcd'])
        state=Game('zzzz').public
        for strategy in ('frequency','adaptive','entropy'):
            self.assertEqual(g.choose(strategy,state),'b')
        self.assertEqual(Guesser(['abc']).choose('entropy',Game('abc').public),'a')

    def test_random_seed(self):
        state=Game('gato').public
        a,b=Guesser([],random.Random(5)),Guesser([],random.Random(5))
        self.assertEqual([a.choose('random',state) for _ in range(30)], [b.choose('random',state) for _ in range(30)])

    def test_strategies_do_not_guess_tried_or_play_after_end(self):
        for strategy in Strategy:
            for secret in ('baba','maçã','gato','zzzz'):
                g=Guesser(['baba','maçã','gato','rato','casa'],random.Random(7)); game=Game(secret); attempts=0
                while not game.finished:
                    c=g.choose(strategy,game.public)
                    self.assertNotIn(c,game.public.tried)
                    self.assertIn(game.guess(c),(Outcome.HIT,Outcome.MISS))
                    attempts+=1; self.assertLessEqual(attempts,26)
                with self.assertRaises(ValueError): g.choose(strategy,game.public)

    def test_identical_public_state_same_decision(self):
        a,b=Game('gato'),Game('rato')
        for c in 'az': a.guess(c); b.guess(c)
        for strategy in Strategy:
            reference=['gato','rato','pato','sapo']
            self.assertEqual(Guesser(reference,random.Random(4)).choose(strategy,a.public),Guesser(reference,random.Random(4)).choose(strategy,b.public))


class TerminalTests(unittest.TestCase):
    def test_translation_parity(self):
        self.assertEqual(set(MESSAGES['en']),set(MESSAGES['pt-BR']))
        self.assertTrue(all(o.value in MESSAGES['en'] for o in Outcome))

    def test_two_player_no_data(self):
        for lang in MESSAGES:
            inputs=iter(['2','m','a','c','n']); outputs=[]
            run_game(lang,input_fn=lambda _:next(inputs),secret_fn=lambda _:'maçã',output=outputs.append)
            self.assertIn('maçã',outputs[-1]); self.assertTrue(all('maçã' not in line for line in outputs[:-1]))

    def test_missing_data_does_not_draw_fallback(self):
        inputs=iter(['1','q']); outputs=[]
        run_game('en',input_fn=lambda _:next(inputs),output=outputs.append)
        self.assertIn(MESSAGES['en']['data_required'],outputs)




class SavedFigureTests(unittest.TestCase):
    def test_native_public_figures(self):
        import ast
        import csv
        import math
        from unittest.mock import patch
        import plotly.graph_objects as go
        from plotly.subplots import make_subplots
        from benchmark import LANGUAGES, SCENARIOS, N, linguistics
        from vocabulary import LEVELS
        root=Path(__file__).resolve().parents[1]
        notebook=json.loads((root/'hangman.ipynb').read_text())
        nodes=ast.parse(''.join(notebook['cells'][2]['source'])).body
        start=next(i for i,node in enumerate(nodes) if isinstance(node,ast.Import) and node.names[0].name=='plotly.graph_objects')
        scope=dict(go=go,make_subplots=make_subplots,LANGUAGES=LANGUAGES,SCENARIOS=SCENARIOS,N=N,LEVELS=LEVELS,math=math,csv=csv,input_tables=root/'outputs/tables')
        exec(compile(ast.Module(body=nodes[start:],type_ignores=[]),'<Hangman native producer>','exec'),scope)
        vocabs=[Vocabulary.load(root/'content/vocabulary',lang) for lang in LANGUAGES]
        self.assertEqual([len(v.entries) for v in vocabs],[80336,131532])
        profiles=[linguistics(v) for v in vocabs]
        with patch.object(go.Figure,'show'):
            scope['lexical_figures'](profiles,[sum(e.draw_candidate for e in v.entries) for v in vocabs])
            scope['difficulty_figure'](profiles)
            exec(compile(''.join(notebook['cells'][9]['source']),'<historical aggregates>','exec'),scope)
            scope['benchmark_figures'](scope['results'])
        figures=scope['plotly_figures']; folder=root/'outputs/figures'
        _, saved = chart_contract(root)
        expected = {Path(item['path']).stem for item in saved}
        self.assertEqual(set(figures),expected)
        self.assertEqual(len(figures),7)
        self.assertEqual({p.stem for p in folder.glob('*.json')},expected)
        self.assertEqual({p.stem for p in (folder/'pt-BR').glob('*.json')},expected)
        for name,figure in figures.items():
            en=json.loads((folder/f'{name}.json').read_text())
            pt=json.loads((folder/'pt-BR'/f'{name}.json').read_text())
            actual=json.loads(figure.to_json())
            for spec in (en,pt):
                go.Figure(spec)
                self.assertEqual(spec['layout']['paper_bgcolor'], 'rgba(0,0,0,0)')
                self.assertEqual(spec['layout']['plot_bgcolor'], 'rgba(0,0,0,0)')
            actual['layout'].pop('template',None);en['layout'].pop('template',None)
            self.assertEqual(actual,en)
            for a,b in zip(en['data'],pt['data'],strict=True):
                assert_scientific_fields(a,b)




def chart_contract(root):
    # The report selection is independent of the complete saved scientific inventory.
    mounted_names = ('presence', 'zipf', 'difficulty', 'wins', 'cost')
    retained_only = ('vocabulary', 'lengths')
    def descriptor(name):
        return {'id': 'plot-' + name.replace('_', '-'),
                'path': f'outputs/figures/{name}.json',
                'label': f'content.hangman.chart.{name}.title'}
    mounted = [descriptor(name) for name in mounted_names]
    saved = [descriptor(name) for name in (*mounted_names, *retained_only)]
    declared = json.loads((root / 'project.json').read_text(encoding='utf-8'))['report']['charts']
    assert declared == mounted, 'Mounted report chart selection or descriptor differs'
    assert len({item['id'] for item in saved}) == len(saved)
    assert len({item['path'] for item in saved}) == len(saved)
    return mounted, saved

if __name__=='__main__': unittest.main()
