"""Exact positive paired-return reconstruction and literal word utilities."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import json
import random


def need(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def numerator(beta, p=3):
    n = len(beta)
    acc = pref = 0
    for j, e in enumerate(beta):
        acc += p ** (n - 1 - j) * 2 ** pref
        pref += e
    return acc


def period(seq):
    n = len(seq)
    for d in range(1, n + 1):
        if n % d == 0 and all(seq[i] == seq[i % d] for i in range(n)):
            return d


def build(H, beta, rev, p=3, f=1):
    B = 2 ** H
    t, a = len(beta), sum(beta)
    X, Y = 2 ** a, p ** t
    need(X != Y and len(rev) % 2 == 1 and t - 1 in rev, 'input')
    E = O = pref = parity = 0
    for j, e in enumerate(beta):
        term = p ** (t - 1 - j) * 2 ** pref
        if parity:
            O += term
        else:
            E += term
        pref += e
        parity ^= j in rev
    P = F(f * (X * E + Y * O), (X - Y) * (X + Y))
    Z = F(f * (Y * E + X * O), (X - Y) * (X + Y))
    ell, sig = Z + B * P, Z + P / B
    initial = (ell, sig)
    phases = []
    literal = [[], []]
    side = 0
    for j, e in enumerate(beta):
        need(0 < sig < ell < B * B * sig, 'positive cone')
        phases.append((ell, sig))
        ee, es = (e + H, e - H) if j in rev else (e, e)
        literal[side].append(ee)
        literal[1 - side].append(es)
        ell, sig = (p * ell + f) / 2 ** ee, (p * sig + f) / 2 ** es
        if j in rev:
            ell, sig = sig, ell
            side ^= 1
    need((ell, sig) == initial, 'full rational closure')
    return phases, literal[0] + literal[1]
