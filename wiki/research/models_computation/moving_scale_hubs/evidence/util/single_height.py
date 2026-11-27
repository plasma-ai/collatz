"""A phase-complete selected-source code, and the deeper boxed certificate.

Two fertile sibling outputs v and 4v+1 have tops of opposite residues modulo
three at the same height. This repairs the two-height pigeonhole loss by
constructing actual endpoints, without counting words as different integers.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from util.graph import step
from util.selected import mantissa
from util.short_floor import above_base

candidate = json.loads(
    (Path(__file__).resolve().parents[1] / 'assets/boxed_243_21_32.json').read_text()
)
CV = {int(m): Fraction(c) for m, c in candidate['vector'].items()}
CMAX = max(CV.values())
if not (min(CV.values()) == 1 and CMAX < 16):
    raise ValueError('positive normalized vector with bounded maximum')


def residue_one_child(w):
    for e in range(5, 11):
        if ((1 << e) * w) % 9 == 4:
            return ((1 << e) * w - 1) // 3, e
    raise ValueError('powers of two do not cover fertile residue')


def code_pair(w):
    u, e = residue_one_child(w)
    j = next(
        j for j in range(5) if Fraction(25, 16) <= mantissa(u, 3**j) <= Fraction(31, 16)
    )
    chain = [(w, u, e)]
    v = u
    for _ in range(j):
        nxt, e = residue_one_child(v)
        chain.append((v, nxt, e))
        v = nxt
    parent, _, e = chain[-1]
    v2 = 4 * v + 1
    if not (v % 3 == 1 and v2 % 3 == 2 and 3 * v2 + 1 == (1 << (e + 2)) * parent):
        raise ValueError('literal fertile sibling pair')
    if not (
        v >= 11
        and Fraction(3, 2) <= mantissa(v) <= Fraction(31, 16)
        and Fraction(3, 2) <= mantissa(v2) <= Fraction(63, 32)
    ):
        raise ValueError('mantissa corridor')
    if v2.bit_length() != v.bit_length() + 2:
        raise ValueError('binary normalization crossed a boundary')
    peak = w
    for root, child, exp in chain + [(parent, v2, e + 2)]:
        n = child
        for _ in range(exp):
            peak = max(peak, n)
            n = step(n, 3, 1)
        if n != root:
            raise ValueError('code path does not return')
    if peak > (1 << 52) * w or max(v, v2) > (1 << 52) * w:
        raise ValueError('code ceiling')
    return v, v2, peak, len(chain)


def endpoint(w, A):
    v, v2, peak, depth = code_pair(w)
    if not peak < A // 2:
        raise ValueError('not in the consumer box')
    tops = []
    for z in (v, v2):
        y = z
        while 2 * y < A // 2:
            y *= 2
        if not (8 * y >= 3 * A and 128 * y <= 63 * A):
            raise ValueError('top corridor')
        tops.append(y)
    if sorted(y % 3 for y in tops) != [1, 2]:
        raise ValueError('opposite residues at one height')
    which = next(i for i, y in enumerate(tops) if y % 3 == 2)
    b = tops[which]
    n = (8 * b - 1) // 3
    if not (A <= n < 2 * A and n % 4 == 1 and 3 * n + 1 < 4 * A):
        raise ValueError('selected source')
    if [step(n, 3, 1), step(4 * b, 3, 1), step(2 * b, 3, 1)] != [4 * b, 2 * b, b]:
        raise ValueError('first dip prefix')
    if not (
        A // 2 <= n < 2 * A
        and A // 2 <= 4 * b < 2 * A
        and A // 2 <= 2 * b < 2 * A
        and A // 4 <= b < A // 2
    ):
        raise ValueError('first dip class')
    return b, (v, v2)[which], depth


def construct(root, y):
    stack = [(root, 32 * y, 0, 0)]
    X = root << y
    seen = set()
    leaves = {}
    peak = root
    while stack:
        v, a, b, d = stack.pop()
        if v in seen or len(seen) >= 2000000:
            raise ValueError('repeated vertex or explicit construction limit')
        seen.add(v)
        if not (v % 2 and v % 3):
            raise ValueError('fertile odd inputs')
        if d > 32 * max(0, y - 54):
            raise ValueError('depth')
        if not above_base(a, b):
            leaves[v] = d
            continue
        e0 = 1 if v % 3 == 2 else 2
        for e in range(e0, e0 + 54, 2):
            u = ((1 << e) * v - 1) // 3
            if u % 3 == 0:
                continue
            if not (3 * u + 1 == (1 << e) * v and (1 << e) * v <= X):
                raise ValueError('integral physical box')
            peak = max(peak, (1 << e) * v)
            stack.append(
                (u, a - 1, b, d + 1) if e == 1 else (u, a - 32 * e, b + 1, d + 1)
            )
    rhs = (CV[root % 243] / CMAX) ** 32 * 2 ** (21 * (y - 54))
    if len(leaves) ** 32 < rhs:
        raise ValueError('new boxed exponent')
    return leaves, dict(
        root=root,
        y=y,
        nodes=len(seen),
        leaves=len(leaves),
        max_depth=max(leaves.values()),
        max_peak=str(peak),
    )


def two_cones(w, finite_steps=None):
    e = next(e for e in range(1, 7) if pow(2, e, 9) * w % 9 == 7)
    roots = [((1 << (e + 6 * j)) * w - 1) // 3 for j in range(2)]
    A = 1 << ((max(roots) << 111) + 2).bit_length()
    if (max(roots) << 58) > (A // 2 - 1) // (1 << 52):
        raise ValueError('single-height physical box')
    populations = []
    interiors = []
    longest = 0
    for r in roots:
        leaves, _ = construct(r, 58)
        results = [endpoint(n, A) for n in leaves]
        population = {b for b, _, _ in results}
        if len(population) * 18660 < len(leaves):
            raise ValueError('code multiplicity')
        interior = set()
        for b in population:
            n = b
            odd_depth = 0
            seen = set()
            while n != w:
                if n in seen or not 0 < n < 2 * A:
                    raise ValueError('pre-root cycle or premature upper exit')
                seen.add(n)
                if n % 2:
                    interior.add(n)
                    odd_depth += 1
                n = step(n, 3, 1)
            if not 1 <= odd_depth <= 32 * (A.bit_length() - 1) + 7:
                raise ValueError('finite nonempty incoming arm')
            longest = max(longest, odd_depth)
        populations.append(population)
        interiors.append(interior)
    if not interiors[0].isdisjoint(interiors[1]):
        raise ValueError('first common odd vertex is not w')
    label = None
    if finite_steps is not None:
        n = w
        for j in range(finite_steps):
            if n != 3 ** (j + 1) * 2 ** (finite_steps - 1 - j) - 1:
                raise ValueError('Mersenne forward-prefix formula')
            if n >= 2 * A:
                label = n
                break
            n = step(n, 3, 1)
        if label is None:
            raise ValueError('not a proved finite exit')
    elif w != 1:
        raise ValueError('only known cycle root may lack an exit test')
    return dict(
        root=str(w),
        roots=[str(r) for r in roots],
        A_exponent=A.bit_length() - 1,
        counts=[len(z) for z in populations],
        ordered_pairs=2 * len(populations[0]) * len(populations[1]),
        max_arm=longest,
        label=str(label) if label else 'known cycle killed',
    )
