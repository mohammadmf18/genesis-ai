"""Small neural-network components built on scalar autodiff.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import random
from collections.abc import Iterable, Sequence

from genesis_ai.autodiff import Value


class Neuron:
    """A fully connected tanh neuron."""

    def __init__(self, input_size: int, rng: random.Random) -> None:
        if input_size <= 0:
            raise ValueError("input_size must be positive")
        scale = input_size**-0.5
        self.weights = [
            Value(rng.uniform(-scale, scale), label=f"w{index}")
            for index in range(input_size)
        ]
        self.bias = Value(0.0, label="bias")

    def __call__(self, inputs: Sequence[float | Value]) -> Value:
        if len(inputs) != len(self.weights):
            raise ValueError(
                f"expected {len(self.weights)} inputs, received {len(inputs)}"
            )
        activation = sum(
            (weight * value for weight, value in zip(self.weights, inputs)),
            self.bias,
        )
        return activation.tanh()

    def parameters(self) -> list[Value]:
        return [*self.weights, self.bias]


class Layer:
    """A list of neurons sharing the same input width."""

    def __init__(self, input_size: int, output_size: int, rng: random.Random) -> None:
        if output_size <= 0:
            raise ValueError("output_size must be positive")
        self.neurons = [Neuron(input_size, rng) for _ in range(output_size)]

    def __call__(self, inputs: Sequence[float | Value]) -> list[Value]:
        return [neuron(inputs) for neuron in self.neurons]

    def parameters(self) -> list[Value]:
        return [
            parameter
            for neuron in self.neurons
            for parameter in neuron.parameters()
        ]


class MLP:
    """A deterministic multilayer perceptron for small educational problems."""

    def __init__(self, input_size: int, layer_sizes: Sequence[int], seed: int = 7) -> None:
        if input_size <= 0:
            raise ValueError("input_size must be positive")
        if not layer_sizes:
            raise ValueError("layer_sizes must not be empty")
        rng = random.Random(seed)
        sizes = [input_size, *layer_sizes]
        self.layers = [
            Layer(previous, current, rng)
            for previous, current in zip(sizes, sizes[1:])
        ]

    def __call__(self, inputs: Sequence[float | Value]) -> list[Value]:
        outputs: list[float | Value] = list(inputs)
        for layer in self.layers:
            outputs = layer(outputs)
        return [value if isinstance(value, Value) else Value(value) for value in outputs]

    def parameters(self) -> list[Value]:
        return [parameter for layer in self.layers for parameter in layer.parameters()]

    def step(self, learning_rate: float) -> None:
        if learning_rate <= 0:
            raise ValueError("learning_rate must be positive")
        for parameter in self.parameters():
            parameter.data -= learning_rate * parameter.grad

    def zero_grad(self) -> None:
        for parameter in self.parameters():
            parameter.grad = 0.0


def mean_squared_error(
    predictions: Iterable[Value], targets: Iterable[float]
) -> Value:
    """Return mean squared error for equally sized, non-empty iterables."""

    pairs = list(zip(predictions, targets, strict=True))
    if not pairs:
        raise ValueError("predictions and targets must not be empty")
    return sum(((prediction - target) ** 2 for prediction, target in pairs), Value(0.0)) / len(pairs)
