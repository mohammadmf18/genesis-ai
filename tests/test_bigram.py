"""Tests for the character bigram model.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import unittest

from genesis_ai.bigram import BigramLanguageModel


class BigramTests(unittest.TestCase):
    def setUp(self) -> None:
        self.model = BigramLanguageModel(smoothing=0.25).fit("abab العربية")

    def test_distribution_sums_to_one(self) -> None:
        total = sum(probability for _, probability in self.model.distribution("a"))
        self.assertAlmostEqual(total, 1.0)

    def test_generation_is_deterministic_with_seed(self) -> None:
        first = self.model.generate("a", length=20, seed=11)
        second = self.model.generate("a", length=20, seed=11)
        self.assertEqual(first, second)

    def test_round_trip_serialization(self) -> None:
        restored = BigramLanguageModel.from_dict(self.model.to_dict())
        self.assertEqual(
            restored.generate("a", length=20, seed=11),
            self.model.generate("a", length=20, seed=11),
        )

    def test_requires_training_text(self) -> None:
        with self.assertRaises(ValueError):
            BigramLanguageModel().fit("x")


if __name__ == "__main__":
    unittest.main()
