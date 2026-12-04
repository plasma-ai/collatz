"""Retain every boundary and precision defect in the actual A=512 panel."""

from __future__ import annotations

import bisect
import json
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path

from util import complete_pairs as cp
from util.fractional_price import power

OUT = Path(__file__).resolve().parents[1] / 'output' / 'residue'
OUT.mkdir(parents=True, exist_ok=True)
A, B, t, J = 512, 1024, F(10, 21), 6


def need(test, why):
    if not test:
        raise ValueError(why)


def p_sum(values):
    ps = [power(abs(x)) for x in values]
    return tuple(sum(p[i] for p in ps) for i in (0, 1))


def run(q, c):
    records, done, _, peak = cp.trajectories(q, c)
    top = 2**22 if q == 5 else 1 << peak.bit_length()

    def label(n, H):
        if n >= H:
            return n
        k = bisect.bisect_left(records[n], H)
        if k < len(records[n]):
            return records[n][k]
        need(done[n], ('unresolved', n, H))
        return 0

    prices = {k: [F(0), F(0)] for k in ['Zhat', 'Zeval', 'delta', 'roots']}
    top_norms = dict.fromkeys((9, 27), 0)
    defect_norms = dict.fromkeys((9, 27), 0)
    nonclosure = {}
    levels = []
    for j in range((top // B).bit_length()):
        H = B * 2**j
        labels = [0] + [label(n, H) for n in range(1, 4096)]
        atoms = defaultdict(list)
        for n in range(1, B):
            if labels[n]:
                atoms[labels[n]].append(n)
        U, D, R = [], [], []
        for e, members in atoms.items():
            m = len(members)
            N = sum(n >= A for n in members)
            roots = sum(n % 2 and (q * n + c) // 2 >= B for n in members)
            inside = sum(
                (2 * x - c) % q == 0 and 0 < (2 * x - c) // q < B for x in members
            )
            U.append(3 * N - m)
            D.append(3 * inside - m)
            R.append(roots)
            need(3 * N - m == 3 * inside - m + 3 * roots, 'root identity')
            for M in (9, 27):
                counts = Counter(n % M for n in members if A // 2 <= n < B)
                total = sum(counts.values())
                err = max(abs(F(counts[r]) - F(total, M)) for r in range(M))
                top_norms[M] += float(t**j) * float(err) ** (5 / 3) / A
                if q != 3:
                    continue
                for lo, hi in [(1, A // 2), (A // 2, A), (A, B)]:
                    parent_interval = [
                        x for x in members if q * lo + c <= 2 * x < q * hi + c
                    ]
                    parent_coarse = Counter(x % M for x in parent_interval)
                    parent_fine = Counter(x % (3 * M) for x in parent_interval)
                    even = Counter(x % M for x in members if lo <= 2 * x < hi)
                    target = Counter(n % M for n in members if lo <= n < hi)
                    boundary = Counter(
                        n % M
                        for n in members
                        if lo <= n < hi and n % 2 and (3 * n + c) // 2 >= B
                    )
                    etas = []
                    for r in range(M):
                        s = ((3 * r + c) * pow(2, -1, 3 * M)) % (3 * M)
                        eta3 = 3 * parent_fine[s] - parent_coarse[s % M]
                        lhs = 3 * target[r]
                        rhs = (
                            3 * even[(r * pow(2, -1, M)) % M]
                            + parent_coarse[s % M]
                            + eta3
                            + 3 * boundary[r]
                        )
                        need(
                            lhs == rhs,
                            (
                                'exact forced recurrence',
                                q,
                                c,
                                j,
                                e,
                                M,
                                lo,
                                hi,
                                r,
                                lhs,
                                rhs,
                            ),
                        )
                        etas.append(eta3)
                    need(sum(etas) == 0, 'zero-sum precision defect')
                    defect_norms[M] += (
                        float(t**j) * sum(abs(v / 3) ** (5 / 3) for v in etas) / A
                    )
                if M not in nonclosure:
                    groups = defaultdict(list)
                    for x in members:
                        if x % 3 == (c * 2) % 3:
                            sh = -1 if x >= A else 9 - x.bit_length()
                            groups[(sh, x % M)].append(x)
                    for cell, xs in groups.items():
                        found = False
                        for x in xs:
                            for y in xs:
                                if (
                                    x < y
                                    and ((2 * x - c) // 3) % M != ((2 * y - c) // 3) % M
                                ):
                                    nonclosure[M] = dict(
                                        j=j,
                                        exit=e,
                                        cell=cell,
                                        parents=[x, y],
                                        children=[(2 * x - c) // 3, (2 * y - c) // 3],
                                    )
                                    found = True
                                    break
                            if found:
                                break
                        if found:
                            break
        for name, values in [('Zeval', U), ('delta', D), ('roots', R)] + (
            [('Zhat', U)] if j < J else []
        ):
            vals = p_sum(values)
            for k in (0, 1):
                prices[name][k] += t**j * vals[k] / A
        levels.append(dict(j=j, survivors=sum(map(len, atoms.values()))))
    # Complete quinary future bounds; all ternary sources below B are absorbed.
    count = levels[-1]['survivors']
    tailZ = t ** len(levels) / (1 - t) * power(3 * count)[1] / A
    tailRoots = t ** len(levels) / (1 - t) * power(count)[1] / A
    need(q == 5 or count == 0, 'complete ternary tails')
    report = dict(
        q=q,
        c=c,
        prices={k: [str(v) for v in x] for k, x in prices.items()},
        decimal_prices={k: [float(v) for v in x] for k, x in prices.items()},
        tail_Z_bound=float(tailZ),
        tail_roots_bound=float(tailRoots),
        top_discrepancy_price=top_norms,
        precision_defect_price=defect_norms,
        nonclosure=nonclosure,
    )
    (OUT / f'residue_forcing_{q}_{c}.json').write_text(
        json.dumps(report, indent=2) + '\n'
    )
    print(json.dumps({k: v for k, v in report.items() if k != 'prices'}), flush=True)


for q, c in [(3, 1), (3, -1), (5, 1)]:
    run(q, c)
