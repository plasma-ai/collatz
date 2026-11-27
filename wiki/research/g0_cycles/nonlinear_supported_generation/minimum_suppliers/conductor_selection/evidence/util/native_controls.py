"""Finite exact certificates for the minimum/coset controls; no silent cutoff."""

from storage import output_path
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
from transfer_checks import subgroup
import json


def step(y, a, c):
    t = a * y + c
    if not t != 0:
        raise RuntimeError('Failed obligation: t != 0')
    e = 0
    while t % 2 == 0:
        t //= 2
        e += 1
    if not e >= 1:
        raise RuntimeError('Failed obligation: e >= 1')
    return (t, e)


def classify(d, bound, limit=100000):
    labels = {}
    cycles = {}
    unresolved = []
    for start in range(1, bound + 1, 2):
        if start in labels:
            continue
        path = []
        pos = {}
        exponents = []
        y = start
        while y not in labels and y not in pos and (len(path) < limit):
            pos[y] = len(path)
            path.append(y)
            y, e = step(y, 3, d)
            exponents.append(e)
        if y in labels:
            label = labels[y]
        elif y in pos:
            cs, ws = (path[pos[y] :], exponents[pos[y] :])
            j = min(range(len(cs)), key=lambda j: cs[j])
            cs, ws = (cs[j:] + cs[:j], ws[j:] + ws[:j])
            label = cs[0]
            cycles[label] = (len(ws), sum(ws), tuple(ws))
        else:
            unresolved.append(start)
            continue
        for z in path:
            labels[z] = label
    if not not unresolved:
        raise RuntimeError((d, unresolved))
    return {m: v for m, v in cycles.items() if m <= bound}


def one_runs(w):
    return sum((x == 1 and w[i - 1] != 1 for i, x in enumerate(w))) or int(
        all((x == 1 for x in w))
    )


def main():
    reports = []
    for d in (5, 13, 47, 55, 59, 65, 73, 83, 91, 119, 167, 191):
        B = 200 * d
        cycles = classify(d, B)
        byratio = defaultdict(list)
        for m, (n, A, w) in cycles.items():
            if n < A < 2 * n:
                byratio[F(A, n)].append((m, n, A, w))
        for rho, rows in sorted(byratio.items()):
            rows.sort()
            m, n, A, w = rows[0]
            complete = 2**A * B**n > (3 * B + d) ** n
            signed = {}
            unsigned = {}
            for y, nn, aa, ww in rows:
                dd = F(y, d).denominator
                Y = F(y, d).numerator
                for signs, out in ((False, unsigned), (True, signed)):
                    key = (
                        dd,
                        0
                        if dd == 1
                        else min((Y * h % dd for h in subgroup(dd, signs))),
                    )
                    out.setdefault(str(key), []).append([y, nn])
            if len(rows) > 1 or d == 5:
                reports.append(
                    dict(
                        d=d,
                        rho=str(rho),
                        bound=B,
                        all_starts_resolved=True,
                        complete_ratio_class=complete,
                        minimum=m,
                        minimum_runs=one_runs(w),
                        primitive_period=n,
                        unsigned_classes=unsigned,
                        signed_classes=signed,
                    )
                )
    controls = []
    for a, c, start in (
        (3, -1, 1),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 1, -5),
        (3, 1, -17),
        (3, 1, 1),
    ):
        seen = {}
        y = start
        values = []
        w = []
        while y not in seen:
            seen[y] = len(values)
            values.append(y)
            y, e = step(y, a, c)
            w.append(e)
        if not y == start:
            raise RuntimeError('Failed obligation: y == start')
        controls.append(
            dict(
                a=a,
                c=c,
                source=start,
                values=values,
                word=w,
                ratio=str(F(sum(w), len(w))),
            )
        )
    result = dict(class_controls=reports, map_controls=controls)
    output_path('native_controls.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
