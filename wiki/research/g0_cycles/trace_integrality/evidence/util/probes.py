"""Finite equal-half and unmodified-window experiments."""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd

from .arithmetic import (
    carry,
    compositions,
    is_arc,
    is_subseq,
    minval,
    primitive,
    rots,
    transport_ring,
    vals,
)


def test_density():
    # Complete positive exponent-word domain K<=8, A<=2K+4; every odd d<=200.
    by_d = defaultdict(set)
    scanned = 0
    for K in range(1, 9):
        for A in range(K, 2 * K + 5):
            D = (1 << A) - 3**K
            if D <= 0:
                continue
            for w in compositions(K, A):
                scanned += 1
                q = D // gcd(D, carry(w))
                if q > 200 or not primitive(w) or w != min(rots(w)):
                    continue
                for d in range(q, 201, 2 * q):
                    by_d[d].add(w)
    total = arc = splice = 0
    no_arc = []
    no_splice = []
    for d, ww in sorted(by_d.items()):
        for w in sorted(ww, key=lambda v: (len(v), v)):
            # Exclude the scaled fixed point, and require original odd period decrease.
            smaller = [
                v
                for v in ww
                if 1 < len(v) < len(w) and sum(v) * len(w) != sum(w) * len(v)
            ]
            if not smaller:
                continue
            total += 1
            aa = any(is_arc(v, w) for v in smaller)
            ss = any(is_subseq(v, w) for v in smaller)
            arc += aa
            splice += ss
            rec = dict(
                d=d,
                source=w,
                smaller=sorted(smaller),
                values=[int(x) for x in vals(w, b=d)],
            )
            if not aa:
                no_arc.append(rec)
            if not ss:
                no_splice.append(rec)
    return dict(
        scanned=scanned,
        maps=len(by_d),
        necklaces=sum(map(len, by_d.values())),
        sources_with_lower=total,
        arc=arc,
        unmodified_splice=splice,
        no_arc=no_arc[:10],
        no_splice=no_splice[:10],
    )


def test_equal_halves():
    # Hashing single-block carries tests all equal-mass pairs without quadratic work.
    out = []
    for t in range(1, 9):
        for a in range(t, 2 * t + 1):
            U, M = 1 << a, 3**t
            if U <= M:
                continue
            D, P = U - M, U + M
            groups = defaultdict(list)
            ws = list(compositions(t, a))
            for w in ws:
                r = carry(w)
                groups[r % P].append((r, w))
            unequal = both = 0
            examples = []
            for vv in groups.values():
                for (r, u), (s, v) in combinations(vv, 2):
                    unequal += 1
                    full = (r + s) % D == 0
                    both += full
                    if len(examples) < 3:
                        e = u + v
                        q = ((U - M) * (U + M)) // gcd((U - M) * (U + M), carry(e))
                        xx = vals(e, b=q)
                        if any(x.denominator != 1 for x in xx):
                            raise RuntimeError('denominator not common')
                        if F(s - r, P) != F(xx[0] - xx[t], q):
                            raise RuntimeError('anti-gap identity')
                        examples.append(
                            dict(
                                u=u,
                                v=v,
                                carries=(r, s),
                                gap=(s - r) // P,
                                q=q,
                                source_values=[int(x) for x in xx],
                                full=full,
                            )
                        )
            out.append(
                dict(
                    t=t,
                    a=a,
                    blocks=len(ws),
                    Phi=P,
                    Delta=D,
                    unequal_phi_collisions=unequal,
                    full_pairs=both,
                    examples=examples,
                )
            )
    return out


def test_scalar_cancellation():
    # Two actual 5x+1 cycles in the same (3,7) cell.
    e, v = (1, 1, 5), (1, 3, 3)
    c, T, u = transport_ring(e, v)
    xx, yy = vals(e, 5), vals(v, 5)
    got = sum(cj * xj for cj, xj in zip(c, xx))
    if got != yy[0] or any(x.denominator != 1 for x in xx + yy):
        raise RuntimeError('literal control transfer')
    return dict(
        source=e,
        target=v,
        c=[str(x) for x in c],
        source_values=[int(x) for x in xx],
        target_values=[int(x) for x in yy],
        v3_c=int(minval(c, 3)),
        v5_c=int(minval(c, 5)),
        sum_c=str(sum(c)),
    )
