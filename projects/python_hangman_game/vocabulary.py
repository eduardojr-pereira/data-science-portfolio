"""Responsibility: Read the canonical lexical schema and sample eligible entries in memory.
Boundaries: No acquisition or benchmark execution.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import json
import random

from engine import fold, spelling

LANGUAGES = {'en': ('en.json', 'en_US'), 'pt-BR': ('pt_br.json', 'pt_BR')}
LEVELS = ('easy', 'medium', 'hard')
COLUMNS = ['word', 'zipf_x100', 'difficulty_proxy', 'difficulty_game', 'draw_candidate']


@dataclass(frozen=True)
class Entry:
    word: str
    zipf_x100: int
    difficulty_proxy: str
    difficulty_game: str
    draw_candidate: bool


class Vocabulary:
    def __init__(self, language: str, entries: tuple[Entry, ...]):
        if language not in LANGUAGES or not entries:
            raise ValueError('invalid_vocabulary')
        self.language = language
        self.entries = entries
        self._pools = {level: tuple(e for e in entries if e.draw_candidate and e.difficulty_game == level)
                       for level in LEVELS}

    @classmethod
    def load(cls, directory: Path, language: str) -> Vocabulary:
        filename, dictionary = LANGUAGES[language]
        payload = json.loads((directory / filename).read_text(encoding='utf-8'))
        if (not isinstance(payload, dict) or payload.get('columns') != COLUMNS
                or payload.get('dictionary') != dictionary or not isinstance(payload.get('rows'), list)):
            raise ValueError('invalid_schema')
        entries = []
        seen = set()
        for row in payload['rows']:
            if not isinstance(row, list) or len(row) != len(COLUMNS):
                raise ValueError('invalid_entry')
            w, z, proxy, game, eligible = row
            if (not isinstance(w, str) or spelling(w) != w or w in seen or type(z) is not int or not 101 <= z <= 900
                    or proxy not in LEVELS or game not in LEVELS or type(eligible) is not bool):
                raise ValueError('invalid_entry')
            seen.add(w)
            entries.append(Entry(w, z, proxy, game, eligible))
        return cls(language, tuple(entries))

    def reference(self) -> tuple[str, ...]:
        """All scientific entries, including non-draw entries; no secret input."""
        return tuple(e.word for e in self.entries)

    def pool(self, difficulty: str) -> tuple[Entry, ...]:
        return self._pools[difficulty]


class DrawSession:
    """Session-only set of folded words, shared across difficulty levels."""
    def __init__(self, rng: random.Random | None = None):
        self._rng = rng if rng is not None else random.Random()
        self._seen: set[tuple[str, str]] = set()

    def choose(self, vocabulary: Vocabulary, difficulty: str) -> str:
        available = [e.word for e in vocabulary.pool(difficulty)
                     if (vocabulary.language, fold(e.word)) not in self._seen]
        if not available:
            raise LookupError('pool_exhausted')
        word = self._rng.choice(available)
        self._seen.add((vocabulary.language, fold(word)))
        return word
