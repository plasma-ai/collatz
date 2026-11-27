"""Exact rational control for the first positive-winding shared-59 clock.

This is a rational/offset instance, not a positive unit-source cycle.
"""

from audit import need, OUT
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json


def carry(w):
    c, p = (0, 1)
    for a in w:
        c = 3 * c + p
        p *= 2**a
    return c


def decode(c, k, A):
    aa = []
    for i in range(k - 1):
        c -= 3 ** (k - i - 1)
        if c <= 0 or c % 2:
            return None
        a = (c & -c).bit_length() - 1
        aa.append(a)
        c >>= a
    return tuple(aa + [A - sum(aa)]) if c == 1 and A > sum(aa) else None


def val(n, p):
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e


def main():
    r = 119
    bs = [3 - ((i + 1) * 58 // r - i * 58 // r) for i in range(r)]
    need(sum((3 - b for b in bs)) == 58, 'sum((3 - b for b in bs)) == 58')
    w = tuple((a for b in bs for a in (1, 1, 3, 1, 1, b)))
    K, A = (len(w), sum(w))
    D = 2**A - 3**K
    C = carry(w)
    need(
        (K, A) == (714, 1132) and D > 0 and (D % 59 == 0),
        '(K, A) == (714, 1132) and D > 0 and (D % 59 == 0)',
    )
    need(2 ** (10 * 118 - 58) < 3 ** (6 * 118), '2 ** (10 * 118 - 58) < 3 ** (6 * 118)')
    need(32 * 216 > 19**3, '32 * 216 > 19 ** 3')
    cs = [C]
    for a in w:
        numerator = 3 * cs[-1] + D
        need(numerator % 2**a == 0, 'numerator % 2 ** a == 0')
        cs.append(numerator // 2**a)
    need(cs[-1] == C, 'cs[-1] == C')
    cs.pop()
    minimum = Q(min(cs), D)
    need(minimum > 7, 'minimum > 7')
    offset = D // gcd(C, D)
    need(offset > 1, 'offset > 1')
    shared = (val(C, 59), val(D, 59))
    anchorable = all((Q(c, D).denominator % 59 for c in cs))
    count = dict(
        boundaries=r,
        anchored_candidates=0,
        descending_candidates=0,
        decoded=0,
        descending_decoded=0,
        all_shift_candidates=0,
        all_shift_decoded=0,
    )
    hits = []
    failed_at_minimum = None
    if anchorable:
        for i in range(r):
            n = Q(cs[6 * i], D)
            residue = n.numerator * pow(n.denominator, -1, 59) % 59
            j = -35 * residue % 59
            if j % 2:
                j += 59
            numerator = 35 * cs[6 * i] + j * D
            need(numerator % 59 == 0, 'numerator % 59 == 0')
            cp = numerator // 59
            y = Q(cp, D)
            need(
                y.denominator == n.denominator or n.denominator % y.denominator == 0,
                'y.denominator == n.denominator or n.denominator % y.denominator == 0',
            )
            count['anchored_candidates'] += 1
            desc = y < minimum
            count['descending_candidates'] += desc
            t = decode(cp, K, A)
            if t is not None:
                count['decoded'] += 1
                count['descending_decoded'] += desc
                hits.append(dict(phase=i, j=j, start=str(y), word=t, descending=desc))
            if min(cs[6 * i : 6 * i + 6]) == min(cs):
                failed_at_minimum = dict(
                    phase=i,
                    j=j,
                    source_boundary=str(n),
                    target_boundary=str(y),
                    decoded=t is not None,
                )
            lower = -y / 2
            upper = (minimum - y) / 2
            first_t = lower.numerator // lower.denominator + 1
            last_t = -(-upper.numerator // upper.denominator) - 1
            for shift in range(first_t, last_t + 1):
                cc = cp + 2 * shift * D
                need(0 < Q(cc, D) < minimum, '0 < Q(cc, D) < minimum')
                count['all_shift_candidates'] += 1
                tt = decode(cc, K, A)
                if tt is not None:
                    count['all_shift_decoded'] += 1
                    hits.append(
                        dict(
                            phase=i,
                            j=j + 118 * shift,
                            start=str(Q(cc, D)),
                            word=tt,
                            descending=True,
                        )
                    )
    result = dict(
        bs=bs,
        K=K,
        A=A,
        D=D,
        C=C,
        primitive_offset=offset,
        minimum=str(minimum),
        minimum_float=float(minimum),
        shared59_valuations=shared,
        anchorable=anchorable,
        counts=count,
        hits=hits,
        minimal_tile=failed_at_minimum,
    )
    need(shared == (1, 1) and anchorable, 'shared == (1, 1) and anchorable')
    need(
        count['decoded'] == count['all_shift_decoded'] == 0,
        "count['decoded'] == count['all_shift_decoded'] == 0",
    )
    need(
        count['all_shift_candidates'] == 28420, "count['all_shift_candidates'] == 28420"
    )
    (OUT / 'winding.json').write_text(json.dumps(result, indent=2) + '\n')
    print(
        json.dumps(
            {
                k: result[k]
                for k in [
                    'K',
                    'A',
                    'minimum_float',
                    'shared59_valuations',
                    'anchorable',
                    'counts',
                ]
            },
            indent=2,
        )
    )
