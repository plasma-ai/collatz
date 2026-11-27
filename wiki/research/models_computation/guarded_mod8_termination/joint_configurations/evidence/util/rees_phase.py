"""Exact adjacent-11 transformations and signed Fourier recurrences, with a specified arithmetic progression sample."""
from checking import require, OUTPUT
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from math import lcm
from pathlib import Path
import sys
import numpy as np
from reader_checks import make_tail
from group_words import compose, gen_group

def basic():
    seen = set()
    for n in range(1, 9):
        for bits in product((0, 1), repeat=n):
            f, last = (bits[0], bits[-1])
            h = sum((x * y for x, y in zip(bits, bits[1:]))) % 2
            transformation = []
            for q, old in product((0, 1), repeat=2):
                qq, ll = (q, old)
                for bit in bits:
                    qq, ll = ((qq + ll * bit) % 2, bit)
                require((qq, ll) == ((q + old * f + h) % 2, last), '(qq, ll) == ((q + old * f + h) % 2, last)')
                transformation.append(2 * qq + ll)
            require(len(set(transformation)) == 2, 'len(set(transformation)) == 2')
            seen.add(tuple(transformation))
    require(len(seen) == 8, 'len(seen) == 8')
    gs = [(1, 0, 2), (1, 2, 0)]
    mats = []
    for g in gs:
        m = np.zeros((3, 3), dtype=complex)
        for i, j in enumerate(g):
            m[i, j] = 1
        mats.append(m)
    for phase in (1, 1j, -1, -1j):
        f = np.eye(3, dtype=complex)
        h = f.copy()
        for n in range(1, 9):
            a, b = (f @ mats[0], phase * h @ mats[1])
            f, h = (a + b, a - b)
            energy = int((f * f.conjugate()).real.sum() + (h * h.conjugate()).real.sum())
            require(energy == 3 * 2 ** (n + 1), 'energy == 3 * 2 ** (n + 1)')
    fs = [np.eye(3, dtype=complex) for _ in range(4)]
    hs = [x.copy() for x in fs]
    for n in range(1, 7):
        next_fs, next_hs = ([], [])
        for k in range(4):
            left = fs[2 * k % 4] @ mats[0]
            right = 1j ** k * (hs[2 * k % 4] @ mats[1])
            next_fs.append(left + right)
            next_hs.append(left - right)
        fs, hs = (next_fs, next_hs)
        direct_f = [np.zeros((3, 3), dtype=complex) for _ in range(4)]
        direct_h = [x.copy() for x in direct_f]
        for bits in product((0, 1), repeat=n):
            val, mat = (0, np.eye(3, dtype=complex))
            for bit in bits:
                val, mat = (2 * val + bit, mat @ mats[bit])
            sign = (-1) ** sum((x * y for x, y in zip(bits, bits[1:])))
            for k in range(4):
                term = sign * 1j ** (k * val % 4) * mat
                direct_f[k] += term
                direct_h[k] += (-1) ** bits[-1] * term
        require(all((np.array_equal(x, y) for x, y in zip(fs, direct_f))), 'all((np.array_equal(x, y) for x, y in zip(fs, direct_f)))')
        require(all((np.array_equal(x, y) for x, y in zip(hs, direct_h))), 'all((np.array_equal(x, y) for x, y in zip(hs, direct_h)))')
    elems, idx = gen_group(gs)
    transition = [[idx[compose(g, b)] for b in gs] for g in elems]
    counts = {}
    for v in range(2 ** 16, 2 ** 17):
        x = 2 * 3 ** 7 * v + 1
        g, q, last = (0, 0, 0)
        for b in bin(x)[2:]:
            bit = int(b)
            g = transition[g][bit]
            q, last = ((q + last * bit) % 2, bit)
        counts.setdefault(x.bit_length(), Counter())[2 * g + q] += 1
    return dict(nonempty_semigroup_size=len(seen), energy_checks=32, direct_fourier_checks=24, AP={str(k): [v[i] for i in range(12)] for k, v in counts.items()})

def tail(K):
    period = {6: 545746, 8: 13485010}[K]
    word, _ = make_tail(K, period)
    elems, idx = gen_group([(1, 0, 2), (1, 2, 0)])
    mul = np.array([[idx[compose(x, y)] for y in elems] for x in elems], dtype=np.uint8)
    pref = np.array([idx[1, 0, 2], idx[1, 2, 0]], dtype=np.uint8)[word]
    shift = 1
    while shift < period:
        nxt = pref.copy()
        nxt[shift:] = mul[pref[:-shift], pref[shift:]]
        pref = nxt
        shift *= 2
    pi = int(pref[-1])
    order, state = (1, pi)
    while state:
        state = int(mul[state, pi])
        order += 1
    group = np.empty_like(pref)
    group[0], group[1:] = (0, pref[:-1])
    previous = np.roll(word, 1)
    increment = previous * word
    phases = (np.cumsum(increment, dtype=np.int64) & 1).astype(np.uint8)
    twist = int(phases[-1])
    before = np.empty_like(phases)
    before[0], before[1:] = (0, phases[:-1])
    cycles = lcm(order, 2 if twist else 1)
    counts = np.zeros(48, dtype=np.int64)
    state, phase = (0, 0)
    for _ in range(cycles):
        codes = ((mul[state, group] * 2 + (before ^ phase)) * 2 + previous) * 2 + word
        counts += np.bincount(codes, minlength=48)
        state, phase = (int(mul[state, pi]), phase ^ twist)
    require(state == phase == 0, 'state == phase == 0')
    total = period * cycles
    log_lower, m = (Fraction(5151, 250), 20) if K == 6 else (Fraction(26944, 1000), 26)
    margin = log_lower / 48 - m * Fraction(int(counts.max()), total)
    return dict(K=K, joint_period=total, max_count=int(counts.max()), min_count=int(counts.min()), margin_lower=str(margin), bracket_holds=margin > 0, counts=counts.tolist())
