# 04 — Neural Networks

## Learning objectives

Build and train a small neural network, trace gradients through its computation graph, diagnose optimization failures, and distinguish capacity from learned behavior.

## Curriculum

1. Linear units, activation functions, multilayer perceptrons, and universal approximation context.
2. Computation graphs, reverse-mode automatic differentiation, and gradient accumulation.
3. Loss functions, initialization, batching, learning rates, and regularization.
4. SGD, momentum, adaptive methods, clipping, and schedules.
5. Train/validation/test separation and leakage.
6. Gradient saturation, exploding values, dead activations, overfitting, and underfitting.
7. Convolutional and recurrent networks as historical and practical foundations.

## Build

Run [`xor_autodiff.py`](../../../examples/02_neural_network/xor_autodiff.py). It uses scalar automatic differentiation to train a tiny multilayer network on XOR. Change the seed, hidden width, and learning rate one at a time. Record convergence and failure.

## Production gap

Scalar nodes are excellent for inspection and terrible for throughput. Production frameworks use vectorized kernels, optimized memory schedules, parallel execution, and extensive numerical safeguards.

## Completion evidence

- Hand-derived and automatic gradients agree.
- The XOR model reaches the documented threshold with the default seed.
- A failed run is explained with measurements rather than guesswork.

## References

- [Learning representations by back-propagating errors](https://doi.org/10.1038/323533a0)
- [Deep Learning](https://www.deeplearningbook.org/)

Next: [Transformer](../05-transformer/index.md) · [العربية](../../ar/04-neural-networks/index.md)
