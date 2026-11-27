"""Exact affine reset-path test, with both integer parity guards.

The search is formal until a single original cylinder is checked. It does
not claim existence of an infinite positive ordinary orbit.
"""
from collections import deque
from fractions import Fraction as F
from math import gcd, lcm
import json
import sys


def need(test, message):
    if not test:
        raise RuntimeError(message)


def height(q):
    return max(abs(q.numerator), q.denominator)


def edges(a, b):
    D = lcm(a.denominator, b.denominator)
    A, B = int(a * D), int(b * D)
    for i in (0, 1):
        for j in (0, 1):
            if (j * D - A * i - B) % gcd(2 * A, 2 * D):
                continue
            aa = a * F(3**j, 3**i)
            bb = (3**j * b + j - aa * i) / 2
            yield (aa, bb), (i, j)


def search(a0, cap, depthcap):
    start = (a0, F(0))
    paths = {start: ("", "")}
    todo = deque([start])
    targets = []
    while todo:
        state = todo.popleft()
        wx, wy = paths[state]
        if state[1] == state[0] - 1:
            targets.append((state, wx, wy))
        if len(wx) == depthcap:
            continue
        for nxt, (i, j) in edges(*state):
            if max(height(nxt[0]), height(nxt[1])) > cap:
                continue
            if nxt not in paths:
                paths[nxt] = (wx + str(i), wy + str(j))
                todo.append(nxt)
    return paths, targets


def word(w):
    p, c = 1, 0
    for t, v in enumerate(w):
        if v == "1":
            p *= 3
            c = 3 * c + 2**t
    return p, c, 2**len(w)


def cylinder(a0, wx, wy):
    px, cx, q = word(wx)
    py, cy, qy = word(wy)
    need(q == qy, "synchronous")
    # x residue for wx and y residue for wy; y=a0*x.
    rx = -cx * pow(px, -1, q) % q
    ry = -cy * pow(py, -1, q) % q
    A, D = a0.numerator, a0.denominator
    # x=D*k, y=A*k. Solve both congruences by searching only the small
    # gcd(D,q) choices after solving the y congruence (A may be even).
    g = gcd(A, q)
    if ry % g:
        return None
    kk = (ry // g) * pow(A // g, -1, q // g) % (q // g)
    for j in range(g):
        k = kk + j * (q // g)
        if (D * k - rx) % q == 0:
            if k == 0:
                k += q
            x, y = D * k, A * k
            xx, yy = x, y
            for i, j in zip(wx, wy):
                need(xx % 2 == int(i) and yy % 2 == int(j), "literal guard")
                xx = (3 * xx + 1) // 2 if xx % 2 else xx // 2
                yy = (3 * yy + 1) // 2 if yy % 2 else yy // 2
            return dict(x=x, y=y, end_x=xx, end_y=yy, period=D*q)
    return None
