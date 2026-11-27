"""First test of source-selected growth/contraction excursions.

This grammar has an intrinsic minimum comparison using both boundaries:
U_2 grows, U_3 contracts above 19/5.  Every binary cyclic source can be
partitioned at its valleys into 2^a 3^b excursions, a,b>=1.
"""

from audit import need, OUT
from fractions import Fraction as Q
from itertools import product
import json
from pathlib import Path
from phase_rules import carry, decode, evenlift, word
from ternary_shifts import positive_cycle


def follow(n, w):
    out = [n]
    for a in w:
        z = 3 * out[-1] + 1
        need(z % 2**a == 0 and z // 2**a % 2, 'z % 2 ** a == 0 and z // 2 ** a % 2')
        out.append(z // 2**a)
    return out


def realize(w, j):
    A, K = (sum(w), len(w))
    B = 2 ** (A + 1)
    r = (2**A - carry(w)) * pow(3**K, -1, B) % B
    n = r + B * ((-j * pow(35, -1, 59) - r) * pow(B, -1, 59) % 59)
    while n < 55 or n % 3 == 0:
        n += 59 * B
    return n


def main():
    edges = []
    first_new = None
    counts = dict(tested=0, decoded=0, not_singleton_concatenations=0)
    for a, b in product(range(1, 31), repeat=2):
        bs = (2,) * a + (3,) * b
        w = word(bs)
        C, K, A = (carry(w), len(w), sum(w))
        for j in range(2, 118, 2):
            counts['tested'] += 1
            jp = evenlift(j * pow(2, a, 59))
            num = 35 * C + 2**A * jp - 3**K * j
            need(num % 59 == 0, 'num % 59 == 0')
            t = decode(num // 59, K, A)
            if t is None:
                continue
            counts['decoded'] += 1
            x = j
            singles = []
            for bb in bs:
                xx = evenlift(x * pow(2, 3 - bb, 59))
                cc = (35 * 1121 + 2 ** (bb + 7) * xx - 729 * x) // 59
                singles.append(decode(cc, 6, bb + 7))
                x = xx
            new = any((z is None for z in singles))
            counts['not_singleton_concatenations'] += new
            e = dict(j=j, jp=jp, bs=bs, delta=a, target=t, new_joint=new)
            edges.append(e)
            if new and first_new is None:
                n = realize(w, j)
                ns = follow(n, w)
                need(
                    min(ns) >= 55 and all((x % 3 for x in ns)),
                    'min(ns) >= 55 and all((x % 3 for x in ns))',
                )
                y = (35 * n + j) // 59
                ts = follow(y, t)
                need(59 * ts[-1] == 35 * ns[-1] + jp, '59 * ts[-1] == 35 * ns[-1] + jp')
                need(min(ts) < min(ns[:-1]), 'min(ts) < min(ns[:-1])')
                first_new = dict(
                    a=a,
                    b=b,
                    j=j,
                    jp=jp,
                    source_start=n,
                    source_word=w,
                    target_word=t,
                    source_minimum=min(ns),
                    target_minimum=min(ts),
                    target_start=y,
                    target_end=ts[-1],
                )
    audit = positive_cycle(list(range(2, 118, 2)), edges)
    need(
        counts == dict(tested=52200, decoded=30, not_singleton_concatenations=0),
        'counts == dict(tested=52200, decoded=30, not_singleton_concatenations=0)',
    )
    need(
        all((e['j'] == 48 and e['jp'] == 96 and (e['delta'] == 1) for e in edges)),
        "all((e['j'] == 48 and e['jp'] == 96 and (e['delta'] == 1) for e in edges))",
    )
    summary = dict(
        counts=counts,
        max_growth_run=30,
        max_contraction_run=30,
        accepted_max_growth_run=max([e['delta'] for e in edges], default=None),
        positive_winding_cycle=audit['positive_cycle'] is not None,
        first_new=first_new,
    )
    (OUT / 'excursions.json').write_text(
        json.dumps(dict(summary=summary, edges=edges, audit=audit), indent=2) + '\n'
    )
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
