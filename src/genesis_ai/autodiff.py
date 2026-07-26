"""A tiny scalar reverse-mode automatic differentiation engine.

This module optimizes for readability. It is not intended for large tensors or
production training.

SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
from collections.abc import Callable, Iterable


class Value:
    """A scalar value and its local computation graph."""

    def __init__(
        self,
        data: float,
        children: Iterable[Value] = (),
        operation: str = "",
        label: str = "",
    ) -> None:
        self.data = float(data)
        self.grad = 0.0
        self.label = label
        self.operation = operation
        self._previous = tuple(children)
        self._backward: Callable[[], None] = lambda: None

    def __repr__(self) -> str:
        return f"Value(data={self.data:.6g}, grad={self.grad:.6g})"

    @staticmethod
    def _coerce(other: float | Value) -> Value:
        return other if isinstance(other, Value) else Value(other)

    def __add__(self, other: float | Value) -> Value:
        other = self._coerce(other)
        result = Value(self.data + other.data, (self, other), "+")

        def backward() -> None:
            self.grad += result.grad
            other.grad += result.grad

        result._backward = backward
        return result

    def __radd__(self, other: float | Value) -> Value:
        return self + other

    def __mul__(self, other: float | Value) -> Value:
        other = self._coerce(other)
        result = Value(self.data * other.data, (self, other), "*")

        def backward() -> None:
            self.grad += other.data * result.grad
            other.grad += self.data * result.grad

        result._backward = backward
        return result

    def __rmul__(self, other: float | Value) -> Value:
        return self * other

    def __neg__(self) -> Value:
        return self * -1.0

    def __sub__(self, other: float | Value) -> Value:
        return self + -self._coerce(other)

    def __rsub__(self, other: float | Value) -> Value:
        return self._coerce(other) - self

    def __pow__(self, exponent: float) -> Value:
        if not isinstance(exponent, (int, float)):
            raise TypeError("exponent must be an int or float")
        if self.data == 0.0 and exponent < 1:
            raise ValueError("this educational power operation is undefined here")
        result = Value(self.data**exponent, (self,), f"**{exponent}")

        def backward() -> None:
            self.grad += exponent * (self.data ** (exponent - 1)) * result.grad

        result._backward = backward
        return result

    def __truediv__(self, other: float | Value) -> Value:
        return self * self._coerce(other) ** -1

    def tanh(self) -> Value:
        output = math.tanh(self.data)
        result = Value(output, (self,), "tanh")

        def backward() -> None:
            self.grad += (1.0 - output**2) * result.grad

        result._backward = backward
        return result

    def exp(self) -> Value:
        output = math.exp(self.data)
        result = Value(output, (self,), "exp")

        def backward() -> None:
            self.grad += output * result.grad

        result._backward = backward
        return result

    def backward(self) -> None:
        """Backpropagate from this scalar, accumulating gradients on ancestors."""

        ordered: list[Value] = []
        visited: set[Value] = set()

        def visit(node: Value) -> None:
            if node in visited:
                return
            visited.add(node)
            for child in node._previous:
                visit(child)
            ordered.append(node)

        visit(self)
        self.grad = 1.0
        for node in reversed(ordered):
            node._backward()


def zero_grad(parameters: Iterable[Value]) -> None:
    """Reset a collection of parameter gradients in place."""

    for parameter in parameters:
        parameter.grad = 0.0
