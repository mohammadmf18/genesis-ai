"""Tests for the attention reference implementation.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import unittest

from genesis_ai.attention import scaled_dot_product_attention, softmax


class AttentionTests(unittest.TestCase):
    def test_softmax_is_stable(self) -> None:
        values = softmax([1000.0, 1000.0])
        self.assertEqual(len(values), 2)
        self.assertAlmostEqual(values[0], 0.5)
        self.assertAlmostEqual(values[1], 0.5)

    def test_causal_mask(self) -> None:
        vectors = [[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]]
        outputs, weights = scaled_dot_product_attention(
            vectors, vectors, vectors, causal=True
        )
        self.assertEqual(len(outputs), 3)
        for row_index, row in enumerate(weights):
            self.assertAlmostEqual(sum(row), 1.0)
            self.assertTrue(all(value == 0.0 for value in row[row_index + 1 :]))

    def test_shape_validation(self) -> None:
        with self.assertRaisesRegex(ValueError, "feature width"):
            scaled_dot_product_attention([[1.0, 2.0]], [[1.0]], [[3.0]])


if __name__ == "__main__":
    unittest.main()
