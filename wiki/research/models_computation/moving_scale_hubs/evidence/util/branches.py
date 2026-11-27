"""Exact finite tests of three disjoint branches and the retained exit mask.

The predecessor-floor cardinality is an author-recorded mathematical input.
These checks validate constructed integer witnesses, not that asymptotic floor.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction

from .graph import step
from .selected import child, mantissa


def require(condition, message):
    if not condition:
        raise ValueError(message)


def three_children(w):
    require(w % 2 == 1 and w % 3 != 0, 'fertile odd common root')
    e = next(e for e in range(1, 7) if ((1 << e) * w) % 9 == 7)
    children = [((1 << (e + 6 * j)) * w - 1) // 3 for j in range(3)]
    for j, r in enumerate(children):
        require(r % 6 == 5, 'child is odd and two modulo three')
        path = [r]
        for _ in range(e + 6 * j):
            path.append(step(path[-1], 3, 1))
        require(
            path[-1] == w and all(n % 2 == 0 for n in path[1:-1]),
            'distinct odd inverse children',
        )
    require(max(children) < (1 << 17) * w, 'uniform branch height')
    return e, children


def entrance(r, A):
    D = A // 2
    require(64 * r <= (D - 1) // (1 << 40), 'boxed floor domain')
    u, _ = child(r)
    j = next(
        j for j in range(5) if Fraction(25, 16) <= mantissa(u, 3**j) <= Fraction(31, 16)
    )
    v = u
    for _ in range(j):
        v, _ = child(v)
    require(Fraction(3, 2) <= mantissa(v) <= Fraction(31, 16), 'output phase')
    require((1 << 40) * r < D, 'inverse-code box')
    y = v
    while 2 * y < D:
        y *= 2
    height, z = (A, y) if y % 3 == 2 else (2 * A, 2 * y)
    require(
        z % 3 == 2 and 3 * height <= 8 * z and 64 * z <= 31 * height,
        'selected lower entrance band',
    )
    n = (8 * z - 1) // 3
    require(n >= height and n % 4 == 1 and 3 * n < 4 * height - 1, 'selected source')
    p = [n]
    for _ in range(3):
        p.append(step(p[-1], 3, 1))
    require(p == [n, 4 * z, 2 * z, z], 'exact first dip')
    require(
        all(height // 2 <= a < 2 * height for a in p[:-1]) and z < height // 2,
        'first boundary is the supported endpoint',
    )
    p = [z]
    seen = {z}
    while p[-1] != r:
        x = step(p[-1], 3, 1)
        require(x not in seen and x < height // 2, 'boxed cone path')
        p.append(x)
        seen.add(x)
    return height, z, p


def branch_check(w, A, t=None):
    e, roots = three_children(w)
    groups = defaultdict(list)
    for j, r in enumerate(roots):
        height, z, path = entrance(r, A)
        x = r
        for _ in range(e + 6 * j):
            x = step(x, 3, 1)
            path.append(x)
        require(path[-1] == w, 'entrance reaches common root')
        require(all(x < height // 2 for x in path), 'whole entrance prefix remains low')
        groups[height].append((r, z, path))
    candidates = [
        (height, entries) for height, entries in groups.items() if len(entries) >= 2
    ]
    require(bool(candidates), 'three branches pigeonhole into two heights')
    height, entries = candidates[0]
    (r, b, p), (s, c, q) = entries[:2]
    op, oq = [n for n in p if n % 2], [n for n in q if n % 2]
    require(set(op) & set(oq) == {w}, 'sample odd cones disjoint until the common root')
    distance = sum(
        (Fraction(1, 1 << (n.bit_length() - 1)) for n in op[:-1] + oq[:-1]), Fraction()
    )
    require(
        distance
        >= Fraction(1, 1 << (r.bit_length() - 1))
        + Fraction(1, 1 << (s.bit_length() - 1)),
        'fixed nonzero arm distance',
    )
    if t is not None:
        # This is the explicit finite Mersenne prefix.  No later fate is used.
        x = w
        exits = dict.fromkeys(groups)
        for j in range(1, t + 1):
            require(x == 3**j * 2 ** (t - j) - 1, 'finite Mersenne prefix')
            for h in groups:
                if exits[h] is None and x >= 2 * h:
                    exits[h] = x
            if j < t:
                x = step(x, 3, 1)
        require(
            all(exits.values()), 'each chosen height has a proved finite upper exit'
        )
    else:
        require(w == 1 and roots == [5, 341, 21845], 'explicit bounded branch roots')
        require(
            all(
                max(path) < 2 * h
                for h, entries in groups.items()
                for _, _, path in entries
            ),
            'cycle-bound witnesses have no upper exit',
        )
    return dict(
        root_bits=w.bit_length(),
        A_bits=A.bit_length(),
        root_exponent=e,
        roots=roots if w == 1 else [r.bit_length() for r in roots],
        same_height_sample_entrances=2,
        sample_distance=str(distance),
        outcome='finite_upper_exit' if t else 'bounded_cycle_masked_out',
    )


def shared_modulus():
    # Exact two-arm family underlying the A=128 pair (41,55).
    for t in range(50):
        v = 54 * t + 47
        b = (8 * v - 7) // 9
        c = (32 * v - 19) // 27
        require(
            (8 * v - 7) % 9 == 0 and (32 * v - 19) % 27 == 0, 'compatible nested moduli'
        )
        p = [b]
        for e in [2, 1]:
            for _ in range(e):
                p.append(step(p[-1], 3, 1))
        q = [c]
        for e in [1, 1, 3]:
            for _ in range(e):
                q.append(step(q[-1], 3, 1))
        require(p[-1] == q[-1] == v and set(p) & set(q) == {v}, 'two disjoint arms')
    # Among odd roots modulo 54 the joint condition has one class, not one
    # class modulo 2*9*27.  The two arm congruences share one root variable.
    residues = [
        v for v in range(1, 54, 2) if (8 * v - 7) % 9 == 0 and (32 * v - 19) % 27 == 0
    ]
    require(residues == [47], 'one joint root class modulo 54')
    return dict(joint_modulus=54, class_representative=47, checked_family_members=50)
