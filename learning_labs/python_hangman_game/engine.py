"""Pure Hangman rules. Presentation and guessing strategies are separate."""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from string import ascii_lowercase
import unicodedata

ALPHABET = ascii_lowercase
MAX_ERRORS = 6
MIN_LENGTH, MAX_LENGTH = 3, 20


def fold(value: str) -> str:
    """Map supported diacritics to base letters, without transliteration."""
    return ''.join(c for c in unicodedata.normalize('NFD', value.lower())
                   if unicodedata.category(c) != 'Mn')


def spelling(value: str) -> str:
    """Validate and retain display spelling; reject expansions and symbols."""
    text = unicodedata.normalize('NFC', value.strip().lower())
    base = fold(text)
    if (not MIN_LENGTH <= len(text) <= MAX_LENGTH or not text.isalpha()
            or len(base) != len(text) or any(c not in ALPHABET for c in base)):
        raise ValueError('invalid_word')
    return text


def letter(value: str) -> str:
    text = unicodedata.normalize('NFC', value.strip())
    base = fold(text)
    if len(text) != 1 or not text.isalpha() or len(base) != 1 or base not in ALPHABET:
        raise ValueError('invalid_letter')
    return base


class Outcome(str, Enum):
    HIT = 'hit'
    MISS = 'miss'
    REPEATED = 'repeated'
    INVALID = 'invalid'
    FINISHED = 'finished'


@dataclass(frozen=True)
class PublicState:
    """Only revealed base letters and attempted letters, never the answer."""
    mask: tuple[str | None, ...]
    tried: frozenset[str]
    misses: frozenset[str]

    @property
    def won(self) -> bool:
        return None not in self.mask

    @property
    def lost(self) -> bool:
        return len(self.misses) >= MAX_ERRORS

    @property
    def finished(self) -> bool:
        return self.won or self.lost


class Game:
    def __init__(self, secret: str):
        self._secret = spelling(secret)
        self._folded = fold(self._secret)
        self._tried: set[str] = set()
        self._misses: list[str] = []

    @property
    def public(self) -> PublicState:
        return PublicState(tuple(c if c in self._tried else None for c in self._folded),
                           frozenset(self._tried), frozenset(self._misses))

    @property
    def masked(self) -> str:
        return ' '.join(c if b in self._tried else '_' for c, b in zip(self._secret, self._folded))

    @property
    def incorrect(self) -> tuple[str, ...]:
        return tuple(self._misses)

    @property
    def won(self) -> bool:
        return self.public.won

    @property
    def lost(self) -> bool:
        return self.public.lost

    @property
    def finished(self) -> bool:
        return self.public.finished

    @property
    def answer(self) -> str | None:
        return self._secret if self.finished else None

    def guess(self, value: str) -> Outcome:
        if self.finished:
            return Outcome.FINISHED
        try:
            base = letter(value)
        except ValueError:
            return Outcome.INVALID
        if base in self._tried:
            return Outcome.REPEATED
        self._tried.add(base)
        if base in self._folded:
            return Outcome.HIT
        self._misses.append(base)
        return Outcome.MISS
