"""Exact six-mode moment recursion; test the proposed Schur closure."""
import json
from pathlib import Path
from flint import fmpq, fmpq_mat
from inverse_bound import D, t, theta, u, v, h4, vq
HERE = Path(__file__).resolve().parent

def initial(b):
    pure = [(fmpq(1), fmpq(1)), (D * u ** b, u), (5 * t * v ** b / 2, v), (5 * t * theta * (u * v) ** b / 2, u * v)]
    signed = [(t * v ** b / 2, v, b - 1), (t * theta * (u * v) ** b / 2, u * v, b - 1)]
    return (pure, signed)

def at(state, n):
    pure, signed = state
    return sum((c * z ** n for c, z in pure), fmpq(0)) + sum((c * z ** n * (-1) ** ((n + s).bit_count() % 2) for c, z, s in signed), fmpq(0))

def decimate(state, r):
    pure, signed = state
    return ([(c * z ** r, z * z) for c, z in pure], [(c * z ** r * (-1) ** ((s + r) % 2), z * z, (s + r) // 2) for c, z, s in signed])

def shift(state):
    pure, signed = state
    return ([(c * z, z) for c, z in pure], [(c * z, z, s + 1) for c, z, s in signed])

def hankel(state, n):
    return fmpq_mat(n, n, [at(state, i + j) for i in range(n) for j in range(n)])
