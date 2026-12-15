
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
@File: test_environment.py

Verify the Waymo Open Dataset development environment,
including TensorFlow GPU execution and training operations.

Usage:
    python tests/test_environment.py
"""

import sys
from importlib.metadata import version

import numpy as np
import tensorflow as tf

from waymo_open_dataset import dataset_pb2
from waymo_open_dataset import label_pb2

from waymo_open_dataset.utils import (
    frame_utils,
    box_utils,
    range_image_utils,
    transform_utils,
)

from waymo_open_dataset.protos import (
    metrics_pb2,
    submission_pb2,
)

from waymo_open_dataset.metrics.ops import py_metrics_ops


def test_environment():

    # Environment information
    print("\n===== ENVIRONMENT =====")

    print("Python:", sys.version)
    print("TensorFlow:", tf.__version__)
    print("NumPy:", np.__version__)

    print(
        "Waymo:",
        version("waymo-open-dataset-tf-2-11-0")
    )

    print("Waymo imports: OK")


def test_gpu():

    print("\n===== GPU AVAILABILITY =====")

    gpus = tf.config.list_physical_devices("GPU")

    assert gpus, "No GPU detected"

    for gpu in gpus:
        tf.config.experimental.set_memory_growth(
            gpu, True
        )

    # Prevent silent fallback to CPU
    tf.config.set_soft_device_placement(False)

    print("Available GPUs:", gpus)


def test_matrix_multiplication():

    print("\n===== MATRIX MULTIPLICATION =====")

    with tf.device("/GPU:0"):

        a = tf.random.normal((1024, 1024))
        b = tf.random.normal((1024, 1024))

        result = tf.matmul(a, b)

        tf.debugging.assert_all_finite(
            result, "Invalid matrix result"
        )

    assert "GPU:0" in result.device
    assert result.shape == (1024, 1024)

    print("Shape:", result.shape)
    print("Device:", result.device)
    print("Result mean:", tf.reduce_mean(result).numpy())
    print("PASS")


def test_training():

    print("\n===== TRAINING OPERATIONS =====")

    with tf.device("/GPU:0"):

        # Simulated batch of RGB images
        images = tf.random.normal((2, 224, 224, 3))

        # Trainable convolution parameters
        kernel = tf.Variable(
            tf.random.normal((3, 3, 3, 32), stddev=0.1)
        )

        bias = tf.Variable(tf.zeros((32,)))

        # Record forward-pass operations
        with tf.GradientTape() as tape:

            # Convolution
            features = tf.nn.conv2d(
                images,
                kernel,
                strides=1,
                padding="SAME"
            )

            features = tf.nn.bias_add(features, bias)

            # Activation
            activated = tf.nn.relu(features)

            # Pooling
            pooled = tf.nn.max_pool2d(
                activated,
                ksize=2,
                strides=2,
                padding="VALID"
            )

            # Simulated training targets
            targets = tf.zeros_like(pooled)

            # Mean squared error
            loss = tf.reduce_mean(
                tf.square(pooled - targets)
            )

        # Backpropagation
        gradients = tape.gradient(
            loss, [kernel, bias]
        )

        # Validate forward pass
        assert features.shape == (2, 224, 224, 32)
        assert pooled.shape == (2, 112, 112, 32)

        for tensor in (features, activated, pooled, loss):
            assert "GPU:0" in tensor.device

            tf.debugging.assert_all_finite(
                tensor, "Invalid forward-pass result"
            )

        # Validate gradients
        for gradient in gradients:

            assert gradient is not None
            assert "GPU:0" in gradient.device

            tf.debugging.assert_all_finite(
                gradient, "Invalid gradient"
            )

        # Save original parameters
        previous_kernel = tf.identity(kernel)
        previous_bias = tf.identity(bias)

        # Optimizer update
        optimizer = tf.keras.optimizers.SGD(
            learning_rate=0.001
        )

        optimizer.apply_gradients(
            zip(gradients, [kernel, bias])
        )

        # Verify parameters actually changed
        assert bool(
            tf.reduce_any(
                previous_kernel != kernel
            ).numpy()
        ), "Kernel was not updated"

        assert bool(
            tf.reduce_any(
                previous_bias != bias
            ).numpy()
        ), "Bias was not updated"

    print("Input shape:", images.shape)
    print("Convolution shape:", features.shape)
    print("Activation shape:", activated.shape)
    print("Pooling shape:", pooled.shape)
    print("Loss:", loss.numpy())

    print("Kernel gradient:", gradients[0].shape)
    print("Bias gradient:", gradients[1].shape)

    print("Convolution device:", features.device)
    print("Gradient device:", gradients[0].device)

    print("Optimizer update: OK")
    print("PASS")


if __name__ == "__main__":

    tf.random.set_seed(42)

    test_environment()
    test_gpu()
    test_matrix_multiplication()
    test_training()

    print("\n===== ALL ENVIRONMENT TESTS PASSED =====")
