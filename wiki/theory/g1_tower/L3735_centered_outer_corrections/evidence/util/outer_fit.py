"""Numerical outer factors for exploratory finite fits, not certificates.

One BLAS thread. The full autocorrelation and omitted factor tail are checked
numerically. Passing these diagnostics is not an interval proof.
"""
import os

os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

import json
import math
import random
import sys

import numpy as np


def require(condition):
    if not condition:
        raise ArithmeticError("numerical factor/projection diagnostic failed")


def orbit(n, length, a=3, c=1):
    xs = []
    for _ in range(length):
        if n <= 0:
            raise ValueError("positive source required")
        xs.append(n)
        n = (a*n+c)//2 if n % 2 else n//2
    return xs


def outer_factor(coefficients, tolerance=2e-9):
    n = len(coefficients)
    size = 1 << max(10, (16*n-1).bit_length())
    target = np.correlate(coefficients, coefficients, mode="full").astype(complex)
    target[n-1] += 1
    while size <= (1 << 19):
        values = np.fft.fft(coefficients, size)
        logw = np.log1p(abs(values)**2)
        fourier = np.fft.ifft(logw)
        analytic = np.zeros(size, dtype=complex)
        analytic[0] = fourier[0].real/2
        analytic[1:size//2] = fourier[1:size//2]
        g_values = np.exp(np.fft.fft(analytic))
        g_full = np.fft.ifft(g_values)
        g = g_full[:n].copy()
        g[0] = g[0].real
        actual = np.correlate(g, g, mode="full")
        error = float(np.max(abs(actual-target)))
        tail = float(np.sum(abs(g_full[n:])**2))
        if error <= tolerance and tail <= tolerance**2:
            require(g[0].real > 0)
            return g, error, tail, size
        size *= 2
    raise ArithmeticError(("spectral factor failed", n, error, tail, size))
