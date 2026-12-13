"""Deterministic lexical strategies, with an injected RNG for the baseline."""
from __future__ import annotations

from collections import Counter, defaultdict
from enum import Enum
from math import fsum, log2
import random
from typing import Iterable

from engine import ALPHABET, PublicState, fold, spelling


class Strategy(str, Enum):
    RANDOM = 'random'
    FREQUENCY = 'frequency'
    ADAPTIVE = 'adaptive'
    ENTROPY = 'entropy'


def revelation_pattern(word: str, letter: str) -> int:
    """Bitmask of every position revealed by a letter; zero means a miss."""
    return sum(1 << i for i, c in enumerate(word) if c == letter)


def consistent(word: str, state: PublicState) -> bool:
    if len(word) != len(state.mask):
        return False
    # Every occurrence of a previously hit letter must already be revealed.
    return all((c if c in state.tried else None) == revealed
               for c, revealed in zip(word, state.mask))


def information_gain(pattern_counts: Iterable[int]) -> float:
    counts = tuple(n for n in pattern_counts if n > 0)
    total = sum(counts)
    if not total:
        return 0.0
    return -fsum((n / total) * log2(n / total) for n in counts)


class Guesser:
    """Uniform prior over unique accent-folded reference groups.

    The reference is supplied externally. The only round input is PublicState.
    For empty candidate sets (e.g. unseen words), use static frequency.
    """
    def __init__(self, reference: Iterable[str], rng: random.Random | None = None):
        self._rng = rng if rng is not None else random.Random()
        self._reference = tuple(sorted({fold(spelling(w)) for w in reference}))
        self._frequency = Counter(c for word in self._reference for c in set(word))
        by_length: dict[int, list[str]] = defaultdict(list)
        for word in self._reference:
            by_length[len(word)].append(word)
        self._by_length = {length: tuple(words) for length, words in by_length.items()}

    def candidates(self, state: PublicState) -> tuple[str, ...]:
        return tuple(w for w in self._by_length.get(len(state.mask), ()) if consistent(w, state))

    def choose(self, strategy: Strategy | str, state: PublicState) -> str:
        strategy = Strategy(strategy)
        if state.finished:
            raise ValueError('finished')
        available = [c for c in ALPHABET if c not in state.tried]
        if not available:
            raise ValueError('no_available_letter')
        if strategy is Strategy.RANDOM:
            return self._rng.choice(available)
        if strategy is Strategy.FREQUENCY:
            return max(available, key=lambda c: self._frequency[c])
        candidates = self.candidates(state)
        if not candidates:
            return max(available, key=lambda c: self._frequency[c])
        if strategy is Strategy.ADAPTIVE:
            presence = Counter(c for word in candidates for c in set(word) if c not in state.tried)
            return max(available, key=lambda c: presence[c])
        patterns = {c: Counter() for c in available}
        for word in candidates:
            masks: dict[str, int] = {}
            for i, c in enumerate(word):
                if c in patterns:
                    masks[c] = masks.get(c, 0) | (1 << i)
            for c, mask in masks.items():
                patterns[c][mask] += 1
        for counts in patterns.values():
            counts[0] = len(candidates) - sum(counts.values())
        # Prefer greater probability of a hit on an information-gain tie;
        # then stable alphabetical order (max returns the first equal key).
        return max(available, key=lambda c: (information_gain(patterns[c].values()),
                                             len(candidates) - patterns[c][0]))
