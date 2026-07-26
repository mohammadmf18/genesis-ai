"""Tests for scalar automatic differentiation.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import unittest

from genesis_ai.autodiff import Value


class ValueTests(unittest.TestCase):
    def test_chain_rule(self) -> None:
        x = Value(2.0)
        y = Value(-3.0)
        result = (x * y + x**2).tanh()
        result.backward()

        raw = x.data * y.data + x.data**2
        local = 1.0 - math.tanh(raw) ** 2
        self.assertAlmostEqual(x.grad, (y.data + 2 * x.data) * local)
        self.assertAlmostEqual(y.grad, x.data * local)

    def test_shared_value_accumulates_gradient(self) -> None:
        x = Value(3.0)
        result = x * x + x
        result.backward()
        self.assertAlmostEqual(x.grad, 7.0)

    def test_invalid_power_domain(self) -> None:
        with self.assertRaises(ValueError):
            Value(0.0) ** -1


if __name__ == "__main__":
    unittest.main()
