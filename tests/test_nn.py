"""Tests for the tiny neural network.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import unittest

from genesis_ai.nn import MLP, mean_squared_error


class NeuralNetworkTests(unittest.TestCase):
    def test_shapes_and_parameter_update(self) -> None:
        model = MLP(2, [3, 1], seed=3)
        prediction = model([1.0, -1.0])
        self.assertEqual(len(prediction), 1)
        loss = mean_squared_error(prediction, [1.0])
        model.zero_grad()
        loss.backward()
        before = [parameter.data for parameter in model.parameters()]
        model.step(0.01)
        after = [parameter.data for parameter in model.parameters()]
        self.assertNotEqual(before, after)

    def test_input_width_validation(self) -> None:
        model = MLP(2, [1])
        with self.assertRaisesRegex(ValueError, "expected 2"):
            model([1.0])


if __name__ == "__main__":
    unittest.main()
