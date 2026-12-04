"""Exact finite first test of a compulsory-prefix terminal box.

N=615, cut h=88, remaining clock s>=16.  Earlier m<104 are checked
directly. Complete upper prices g(z) are proved only for the finite
terminal set by actual paths to the 1,2 cycle, never inferred uniformly.
"""
from __future__ import annotations

import json
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path

from exact_box_obstruction import (
    S,
    T,
    al,
    au,
    bl,
    bu,
    cdiv,
    check,
    exact_rows,
    green,
    groups,
    root,
)

OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)


def prefix(z, L):
    o = 0
    lower = 0
    for t in range(L):
        lower += root(F(3**o, 2**t))[0]
        o += z & 1
        z = T(z)
    return F(lower, S)


def check_clocks(N, last):
    data = groups(F(N))
    xs = set((x for A, O, ql, qh in data.values() for x in O))
    rows = {x: [x, 0, 0, S, S] for x in xs}
    maximum = (F(0), 0)
    for m in range(1, last + 1):
        for row in rows.values():
            z, pl, pu, wl, wu = row
            row[1] += wl
            row[2] += wu
            aa, bb = (bl, bu) if z & 1 else (al, au)
            row[3] = wl * aa // S
            row[4] = cdiv(wu * bb, S)
            row[0] = T(z)
        value = F(0)
        for M, (A, O, ql, qh) in data.items():
            value += (
                qh
                * 3**M
                * F(sum((rows[x][2] for x in A)), sum((rows[x][1] for x in O)))
            )
        check(value < F(27, 20), (m, float(value)))
        if value > maximum[0]:
            maximum = (value, m)
    return {
        'through': last,
        'max_upper': str(maximum[0]),
        'decimal_upper': float(maximum[0]),
        'clock': maximum[1],
    }


def packet():
    h, L = (88, 16)
    data, rows = exact_rows(615, h)
    eta = {
        M: F(n, 100000)
        for M, n in enumerate((62739, 28886, 17621, 9637, 6907, 6088, 1984, 525), 1)
    }
    check(sum(eta.values()) < F(27, 20), 'mathematical obligation')
    ret = []
    for M, (A, O, ql, qh) in data.items():
        n = defaultdict(F)
        d = defaultdict(F)
        nlo = defaultdict(F)
        dhi = defaultdict(F)
        for x in A:
            n[rows[x][0]] += qh * 3**M * F(rows[x][4], S)
            nlo[rows[x][0]] += ql * 3**M * F(rows[x][3], S)
        for x in O:
            d[rows[x][0]] += F(rows[x][3], S)
            dhi[rows[x][0]] += F(rows[x][4], S)
        value = qh * 3**M * sum((F(rows[x][2], S) for x in A)) - eta[M] * sum(
            (F(rows[x][1], S) for x in O)
        )
        positive = []
        for z in d:
            c = n[z] - eta[M] * d[z]
            lo = prefix(z, L)
            hi = F(green(z)[1], S)
            check(lo <= hi, 'mathematical obligation')
            value += c * (hi if c >= 0 else lo)
            if c > 0 and z > 1024:
                clo = nlo[z] - eta[M] * dhi[z]
                check(clo > 0, 'nonbase signed coefficient is strictly positive')
                positive.append(
                    {
                        'terminal': z,
                        'coefficient_lower': str(clo),
                        'coefficient_upper': str(c),
                        'complete_green_upper': str(hi),
                    }
                )
        check(value < 0, (M, float(value)))
        ret.append(
            {
                'M': M,
                'eta': str(eta[M]),
                'support_upper': str(value),
                'decimal_upper': float(value),
                'positive_nonbase': positive,
            }
        )
    return {
        'N': 615,
        'h': h,
        'L': L,
        'eta_sum': str(sum(eta.values())),
        'rows': ret,
        'earlier_clocks': check_clocks(615, h + L - 1),
    }


if __name__ == '__main__':
    out = packet()
    (OUT / 'exact_prefix_floor.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))
