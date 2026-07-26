"""A tiny count-based character bigram language model.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import random
from collections import Counter, defaultdict


class BigramLanguageModel:
    """Estimate P(next character | current character) with additive smoothing."""

    def __init__(self, smoothing: float = 0.5) -> None:
        if smoothing <= 0:
            raise ValueError("smoothing must be positive")
        self.smoothing = float(smoothing)
        self.vocabulary: list[str] = []
        self.counts: dict[str, Counter[str]] = {}

    def fit(self, text: str) -> BigramLanguageModel:
        if not isinstance(text, str):
            raise TypeError("text must be a string")
        if len(text) < 2:
            raise ValueError("training text must contain at least two characters")
        self.vocabulary = sorted(set(text))
        table: defaultdict[str, Counter[str]] = defaultdict(Counter)
        for current, following in zip(text, text[1:]):
            table[current][following] += 1
        self.counts = dict(table)
        return self

    def distribution(self, current: str) -> list[tuple[str, float]]:
        self._require_fitted()
        if len(current) != 1:
            raise ValueError("current must be exactly one character")
        counts = self.counts.get(current, Counter())
        denominator = sum(counts.values()) + self.smoothing * len(self.vocabulary)
        return [
            (character, (counts[character] + self.smoothing) / denominator)
            for character in self.vocabulary
        ]

    def generate(
        self,
        prompt: str = "",
        *,
        length: int = 80,
        seed: int = 7,
        temperature: float = 1.0,
    ) -> str:
        self._require_fitted()
        if length < 0:
            raise ValueError("length must be non-negative")
        if temperature < 0:
            raise ValueError("temperature must be non-negative")
        rng = random.Random(seed)
        output = list(prompt)
        current = prompt[-1] if prompt else self.vocabulary[0]

        for _ in range(length):
            distribution = self.distribution(current)
            if temperature == 0:
                following = max(distribution, key=lambda item: (item[1], item[0]))[0]
            else:
                characters = [item[0] for item in distribution]
                weights = [item[1] ** (1.0 / temperature) for item in distribution]
                following = rng.choices(characters, weights=weights, k=1)[0]
            output.append(following)
            current = following
        return "".join(output)

    def average_negative_log_likelihood(self, text: str) -> float:
        self._require_fitted()
        if len(text) < 2:
            raise ValueError("evaluation text must contain at least two characters")
        total = 0.0
        pairs = 0
        for current, following in zip(text, text[1:]):
            probabilities = dict(self.distribution(current))
            probability = probabilities.get(following)
            if probability is None:
                raise ValueError("evaluation text contains a character outside the vocabulary")
            total -= math.log(probability)
            pairs += 1
        return total / pairs

    def to_dict(self) -> dict[str, object]:
        self._require_fitted()
        return {
            "model_type": "character_bigram",
            "format_version": 1,
            "smoothing": self.smoothing,
            "vocabulary": self.vocabulary,
            "counts": {
                current: dict(counter)
                for current, counter in sorted(self.counts.items())
            },
        }

    @classmethod
    def from_dict(cls, payload: dict[str, object]) -> BigramLanguageModel:
        if payload.get("model_type") != "character_bigram":
            raise ValueError("unsupported model type")
        if payload.get("format_version") != 1:
            raise ValueError("unsupported format version")
        model = cls(float(payload["smoothing"]))
        vocabulary = payload.get("vocabulary")
        counts = payload.get("counts")
        if not isinstance(vocabulary, list) or not all(
            isinstance(character, str) and len(character) == 1
            for character in vocabulary
        ):
            raise ValueError("invalid vocabulary")
        if not isinstance(counts, dict):
            raise ValueError("invalid counts")
        model.vocabulary = list(vocabulary)
        model.counts = {
            str(current): Counter(
                {str(following): int(count) for following, count in transitions.items()}
            )
            for current, transitions in counts.items()
            if isinstance(transitions, dict)
        }
        return model

    def _require_fitted(self) -> None:
        if not self.vocabulary:
            raise RuntimeError("fit the model before using it")
