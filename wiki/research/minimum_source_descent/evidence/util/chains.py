"""Repair: signed dyadic exponents and exact exponent ranges in H1 chains.

Initial states remain 1 <= a <= 10, odd 0 < u < 2**a. Successors may
have 1-|R| <= a' <= 10, including integer expanding scales. e has no
arbitrary cutoff: O' <= |R|+10 and D' <= 3**(|R|+9) give finite bounds.
"""
import json
from pathlib import Path
import random
import sys
from fractions import Fraction as Q
import numpy as np
from .words import D1, info, source, follow
from . import decoder as F
AMAX = 10
L = 14
F.AMAX, F.L = (AMAX, L)

def v3(u):
    j = 0
    while u % 3 == 0:
        u //= 3
        j += 1
    return j

def transitions(states, R, signed=True):
    l, o, _ = info(R)
    dr = D1(R)
    maxdeposit = 3 ** (l + AMAX - 1)
    out = {}
    for a, u in states:
        for e in range(-v3(u), l + AMAX - o - a + 1):
            up = u * 3 ** e if e >= 0 else u // 3 ** (-e)
            op = o + a + e
            if op < 0 or up * dr > maxdeposit:
                continue
            w = F.decode_word(up * dr, op)
            if w and w.startswith('0') and ((1 - l if signed else 0) <= len(w) - l <= AMAX):
                out.setdefault((len(w) - l, up), ((a, u), w))
    return out

def verify(tape, layers, final):
    states, outwords = ([final], [])
    for i in range(len(tape), 0, -1):
        prev, word = layers[i][states[-1]]
        outwords.append(word)
        states.append(prev)
    states.reverse()
    outwords.reverse()
    d = max(13, max((a for a, u in states)) + 3)
    sourceword = ''.join(('1' * d + r for r in tape)) + '1' * (d + 2)
    n = source(sourceword) + 5 * 2 ** len(sourceword)
    alpha0 = Q(states[0][1], 1) * Q(2) ** (-states[0][0])
    m = alpha0 * (n + 1) - 1
    if not (m.denominator == 1 and 0 < m < n):
        raise ValueError('Exact evidence obligation failed')
    x, y = (n, int(m))
    cx, cy = (Q(1), Q(1))
    for r, rp, (a, u), (ap, up) in zip(tape, outwords, states, states[1:]):
        alpha, beta = (Q(u) * Q(2) ** (-a), Q(up) * Q(2) ** (-ap))
        if not Q(y + 1, x + 1) == alpha:
            raise ValueError('Exact evidence obligation failed')
        wi, wo = ('1' * d + r, '1' * (d - a) + rp)
        x, y = (follow(x, wi), follow(y, wo))
        ni, oi, _ = info(wi)
        no, oo, _ = info(wo)
        cx *= Q(3 ** oi, 2 ** ni)
        cy *= Q(3 ** oo, 2 ** no)
        if not Q(y + 1, x + 1) == beta:
            raise ValueError('Exact evidence obligation failed')
        if not cy / cx == beta / alpha0:
            raise ValueError('Exact evidence obligation failed')
    return (states, outwords)

def census():
    words = ['0' + format(i, '013b') for i in range(8192)]
    dr = np.array([D1(w) for w in words], dtype=np.int64)
    o = np.array([w.count('1') for w in words], dtype=np.int64)
    fixed = np.zeros(8192, dtype=bool)
    old = np.zeros(8192, dtype=bool)
    expanded = np.zeros(8192, dtype=bool)
    maxdeposit = 3 ** (L + AMAX - 1)
    maxup = maxdeposit // int(dr.min())
    for a in range(1, AMAX + 1):
        for u in range(1, 2 ** a, 2):
            for e in range(-v3(u), L + AMAX - a + 1):
                up = u * 3 ** e if e >= 0 else u // 3 ** (-e)
                if up > maxup:
                    break
                op = o + a + e
                admissible = (op >= 0) & (op <= L + AMAX) & (up * dr <= maxdeposit)
                lens = F.decode_len(up * dr, np.where(admissible, op, -1))
                ok = (lens >= 1) & (lens <= L + AMAX)
                expanded |= ok
                if e == 0:
                    fixed |= ok & (lens == L + a)
                old |= ok & (lens >= L)
    return (words, dict(fixed_class=int(fixed.sum()), nonnegative_exact=int(old.sum()), signed_exact=int(expanded.sum()), total=8192, added=[words[i] for i in np.flatnonzero(expanded & ~old)[:20]]))
