"""Sparse witnesses for L149's retarded recursion, with actual depth budgets.

This enumerates the constructive subset, not the whole enormous box closure.
Every retained integer is odd and fertile. All arithmetic comparisons are exact.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from util.branches import three_children
from util.graph import step
from util.selected import child, mantissa

FLOOR_PATH = (
    Path(__file__).resolve().parents[5]
    / 'theory/g2_divergence/b1/L149_kl_ladder_rung4/evidence/main.py'
)
spec = spec_from_file_location('boxed_floor_certificate', FLOOR_PATH)
if spec is None or spec.loader is None:
    raise ValueError('cannot load the retained L149 certificate')
floor149 = module_from_spec(spec)
spec.loader.exec_module(floor149)
CV = floor149.CLASS_VECTOR
CMAX = max(CV.values())


def above_base(a, b):
    if a >= 32 * 54:
        return a > 32 * 54 or b > 0
    return 3 ** (32 * b) > 2 ** (32 * 54 - a)


def construct(root, y):
    X = root << y
    stack = [(root, 32 * y, 0, 0)]
    seen = set()
    leaves = {}
    max_peak = root
    shifts = Counter()
    while stack:
        v, a, b, d = stack.pop()
        if not v not in seen:
            raise ValueError(('cycle or repeated child', root, y, v))
        seen.add(v)
        if not len(seen) <= 2000000:
            raise ValueError('explicit construction cap; no silent truncation')
        if not (v > 0 and v % 2 and v % 3):
            raise ValueError('v > 0 and v % 2 and v % 3')
        if not d <= 32 * max(0, y - 54):
            raise ValueError('d <= 32 * max(0, y - 54)')
        if not above_base(a, b):
            leaves[v] = d
            continue
        e0 = 1 if v % 3 == 2 else 2
        children = 0
        for e in range(e0, e0 + 54, 2):
            u = ((1 << e) * v - 1) // 3
            if not (1 << e) * v == 3 * u + 1:
                raise ValueError('(1 << e) * v == 3 * u + 1')
            if u % 3 == 0:
                continue
            children += 1
            shifts[e] += 1
            peak = (1 << e) * v
            if not peak <= X:
                raise ValueError('peak <= X')
            max_peak = max(max_peak, peak)
            if e == 1:
                stack.append((u, a - 1, b, d + 1))
            else:
                stack.append((u, a - 32 * e, b + 1, d + 1))
        if not children == 18:
            raise ValueError('children == 18')
    rhs = (CV[root % 81] / CMAX) ** 64
    if y >= 54:
        rhs *= 2 ** (41 * (y - 54))
    else:
        rhs /= 2 ** (41 * (54 - y))
    if not len(leaves) ** 64 >= rhs:
        raise ValueError('len(leaves) ** 64 >= rhs')
    return (
        leaves,
        dict(
            root=str(root),
            y=y,
            nodes=len(seen),
            leaves=len(leaves),
            max_depth=max(leaves.values()),
            max_peak=str(max_peak),
            activated_shifts=sorted(shifts),
            depth_bound=32 * max(0, y - 54),
        ),
    )


def resolve_small_root(w):
    v = w
    seen = set()
    while v != 1:
        if not (v not in seen and len(seen) < 10000):
            raise ValueError('v not in seen and len(seen) < 10000')
        seen.add(v)
        v = step(v, 3, 1)
    if not w != 1:
        raise ValueError('w != 1')


def code(n, A):
    v, e = child(n)
    depth = 1
    j = next(
        j for j in range(5) if Fraction(25, 16) <= mantissa(v, 3**j) <= Fraction(31, 16)
    )
    for _ in range(j):
        v, e = child(v)
        depth += 1
    top = v
    while 2 * top < A // 2:
        top *= 2
    h, b = (A, top) if top % 3 == 2 else (2 * A, 2 * top)
    source = (8 * b - 1) // 3
    if not (source >= h and source % 4 == 1 and (3 * source + 1 < 4 * h)):
        raise ValueError('source >= h and source % 4 == 1 and (3 * source + 1 < 4 * h)')
    if not [step(source, 3, 1), step(4 * b, 3, 1), step(2 * b, 3, 1)] == [
        4 * b,
        2 * b,
        b,
    ]:
        raise ValueError(
            '[step(source, 3, 1), step(4 * b, 3, 1), step(2 * b, 3, 1)] == [4 * b, 2 * b, b]'
        )
    if not (3 * h <= 8 * b and 64 * b <= 31 * h):
        raise ValueError('3 * h <= 8 * b and 64 * b <= 31 * h')
    return (h, b, v, depth)


def cone_test(w, y, finite_t=None):
    e, roots = three_children(w)
    limit = (max(roots) << y + 40) + 1
    A = 1 << limit.bit_length() + 1
    groups = [{A: {}, 2 * A: {}} for _ in roots]
    records = []
    for i, r in enumerate(roots):
        leaves, rec = construct(r, y)
        records.append(rec)
        collisions = Counter()
        for n, d in leaves.items():
            h, b, v, j = code(n, A)
            collisions[v] += 1
            groups[i][h][b] = d + j + 1
            if not d + j + 1 <= 32 * (h.bit_length() - 1) + 7:
                raise ValueError('d + j + 1 <= 32 * (h.bit_length() - 1) + 7')
        if not max(collisions.values()) <= 9330:
            raise ValueError('max(collisions.values()) <= 9330')
        if not sum(len(z) for z in groups[i].values()) * 9330 >= len(leaves):
            raise ValueError(
                'sum((len(z) for z in groups[i].values())) * 9330 >= len(leaves)'
            )
    selected = [max((A, 2 * A), key=lambda h: len(g[h])) for g in groups]
    h = next(h for h in (A, 2 * A) if selected.count(h) >= 2)
    i, j = [k for k in range(3) if selected[k] == h][:2]
    if not set(groups[i][h]).isdisjoint(groups[j][h]):
        raise ValueError('set(groups[i][h]).isdisjoint(groups[j][h])')
    if finite_t:
        v = w
        exits = {A: None, 2 * A: None}
        for k in range(1, finite_t + 1):
            if not v == 3**k * 2 ** (finite_t - k) - 1:
                raise ValueError('v == 3 ** k * 2 ** (finite_t - k) - 1')
            for z in exits:
                if exits[z] is None and v >= 2 * z:
                    exits[z] = v
            if k < finite_t:
                v = step(v, 3, 1)
        if not all(exits.values()):
            raise ValueError('all(exits.values())')
    elif not w == 1:
        raise ValueError('w == 1')
    return dict(
        w=str(w),
        y=y,
        A_bits=A.bit_length() - 1,
        roots=records,
        support_by_cone=[[len(g[A]), len(g[2 * A])] for g in groups],
        common_height_bits=h.bit_length() - 1,
        ordered_cross_pairs=2 * len(groups[i][h]) * len(groups[j][h]),
        max_used_depth=max(
            max(z.values(), default=0) for g in groups for z in g.values()
        ),
        future='proved finite exit' if finite_t else 'known cycle killed',
    )
