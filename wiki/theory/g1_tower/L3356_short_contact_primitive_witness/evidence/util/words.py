"""Exact critical words and prescribed real affine trajectories."""

import random
from fractions import Fraction as F
from checks import check


def critical_codes(count, seed=1):
    word, stages = ([], [])
    q, odds, evens, state = (20, 0, 0, seed)
    while len(word) < count:
        choices = []
        for _ in range(q):
            state = (1664525 * state + 1013904223) % 2**32
            choices.append(state >> 31 & 1)
        while sum(choices) > q // 2:
            choices[choices.index(1)] = 0
        h = sum(choices)
        for bit in choices:
            word += [1, bit, 0]
        odds += 4 * q + h
        target = (3**odds).bit_length() - 1 - odds - 5 * (q - 19)
        e = target - evens - (2 * q - h)
        anchor = len(word)
        word += [1] * (3 * q) + [0] * e
        stages.append(dict(q=q, len=len(word), anchor=anchor, depth=3 * q, e=e))
        evens, q = (target, q + 1)
    return (word, stages)


def values(word, x0, a=3):
    """Exact x_t=num_t/2^t for the formal word at real seed x0."""
    nums, num = ([], x0)
    for t, w in enumerate(word):
        nums.append(num)
        if w:
            num = a * num + 2**t
    nums.append(num)
    return nums


def critical_entropic(count, seed):
    rng = random.Random(seed)
    word, stages = ([], [])
    q, odds, evens = (20, 0, 0)
    while len(word) < count:
        while True:
            choices = [rng.randrange(2) for _ in range(q)]
            if sum(choices) <= q // 2:
                break
        h = sum(choices)
        for bit in choices:
            word += [1, bit, 0]
        anchor = len(word)
        odds += 4 * q + h
        target = (3**odds).bit_length() - 1 - odds - 5 * (q - 19)
        e = target - evens - (2 * q - h)
        check(e >= 1, 'e >= 1')
        word += [1] * (3 * q) + [0] * e
        stages.append(dict(q=q, anchor=anchor, depth=3 * q, e=e))
        evens, q = (target, q + 1)
    return (word, stages)


def nullspace(rows, ncol):
    A = [r[:] for r in rows]
    piv = []
    r = 0
    for c in range(ncol):
        p = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = (A[p], A[r])
        inv = 1 / A[r][c]
        A[r] = [x * inv for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                t = A[i][c]
                A[i] = [a - t * b for a, b in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    free = [c for c in range(ncol) if c not in piv]
    out = []
    for fc in free:
        v = [F(0)] * ncol
        v[fc] = F(1)
        for i, pc in enumerate(piv):
            v[pc] = -A[i][fc]
        out.append(v)
    return out
