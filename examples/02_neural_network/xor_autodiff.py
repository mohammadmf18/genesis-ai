#!/usr/bin/env python3
"""Train a tiny scalar-autodiff multilayer perceptron on XOR.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import argparse

from genesis_ai.nn import MLP, mean_squared_error

INPUTS = [[-1.0, -1.0], [-1.0, 1.0], [1.0, -1.0], [1.0, 1.0]]
TARGETS = [-1.0, 1.0, 1.0, -1.0]


def train(steps: int, learning_rate: float, seed: int) -> tuple[MLP, list[float]]:
    if steps <= 0:
        raise ValueError("steps must be positive")
    model = MLP(input_size=2, layer_sizes=[4, 1], seed=seed)
    losses: list[float] = []

    for step in range(steps):
        predictions = [model(row)[0] for row in INPUTS]
        loss = mean_squared_error(predictions, TARGETS)
        model.zero_grad()
        loss.backward()
        model.step(learning_rate)
        losses.append(loss.data)

        if step in {0, steps - 1}:
            print(f"step={step:04d} loss={loss.data:.6f}")

    return model, losses


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=800)
    parser.add_argument("--learning-rate", type=float, default=0.08)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()

    model, losses = train(args.steps, args.learning_rate, args.seed)
    predictions = [model(row)[0].data for row in INPUTS]
    for row, target, prediction in zip(INPUTS, TARGETS, predictions, strict=True):
        print(f"input={row} target={target:+.0f} prediction={prediction:+.4f}")

    if losses[-1] >= 0.05:
        raise SystemExit(
            "the model did not reach the educational loss threshold; "
            "try more steps or a different learning rate"
        )


if __name__ == "__main__":
    main()
