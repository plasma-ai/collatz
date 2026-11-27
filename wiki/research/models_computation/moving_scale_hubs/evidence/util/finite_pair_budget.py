"""Uniform finite-height and heavy-component reductions, same n<4096 sources.

All rational checks rerun the underlying integer trajectories. The full quinary
future is enclosed after a declared cutoff, never assumed bounded or divergent.
"""

from __future__ import annotations

from bisect import bisect_left
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import isqrt

from . import complete_pairs as cp
from .exit_partitions import require
from .pair_resolvent import MU, T, energy, exits


def label(records, done, n, B):
    r = records[n]
    k = bisect_left(r, B)
    if k == len(r):
        require(done[n], 'no unresolved source omitted from a finite first-exit count')
        return 0
    return r[k]


def level(records, done, A, j):
    B = A * 2 ** (j + 1)
    old = cp.at_height(records, done, B, 1, A)
    new = cp.at_height(records, done, B, A, 2 * A)
    total = old + new
    m = isqrt(isqrt(A))
    heavy = {f for f, V in total.items() if m < V}
    D = sum(2 * old[f] * new[f] + new[f] ** 2 for f in total)
    DH = sum(2 * old[f] * new[f] + new[f] ** 2 for f in heavy)
    DL = D - DH
    require(2 * A * m >= DL, 'light destination-pair price')
    u = {f: 2 * new[f] - old[f] for f in total}
    C = sum(old[f] * u[f] for f in total)
    Z = sum(v * v for v in u.values())
    EL = energy(old)
    require(4 * D == 5 * EL + 6 * C + Z, 'exact centered birth-pair identity')
    odd = Counter(label(records, done, n, B) for n in range(1, 2 * A, 2))
    odd.pop(0, None)
    require(odd == new, 'exact complete doubling-ray identity')
    only = max((new[f] for f in heavy if not old[f]), default=0)
    return (
        dict(
            j=j,
            B=B,
            D=D,
            DH=DH,
            DL=DL,
            C=C,
            Z=Z,
            EL=EL,
            old_mass=sum(old.values()),
            new_mass=sum(new.values()),
            heavy_count=len(heavy),
            new_only_heavy_max=only,
        ),
        old,
        new,
    )


def solve(q, c):
    records, done, cycles, peak = cp.trajectories(q, c)
    top = cp.CEILING if q == 5 else max(cp.CEILING, 1 << peak.bit_length())
    result = dict(
        q=q,
        c=c,
        source_cutoff=4096,
        completed=sum(done.values()),
        unresolved=sum(not x for x in done.values()),
        top=top,
        peak=peak,
        centered_quantities_complete=(q == 3),
        centered_quantities_cutoff=top,
        rows=[],
    )
    require(12**4 > 32 * 5**4, 'mu > 2^(5/4)')
    require(12**16 < 2**21 * 5**16, 'mu < 2^(21/16)')
    for A in [256, 512, 1024, 2048]:
        k = A.bit_length() - 1
        J = (3 * k + 4) // 5
        Jlin = 0
        while MU**Jlin < F(36, 7) * A:
            Jlin += 1
        require(A * 2**Jlin <= top, 'fixed source traces reach the linear-tail ceiling')
        oldex, atoms, _ = exits(q, c, A)
        E = sum(len(s) ** 2 for s in atoms.values())
        m = isqrt(isqrt(A))
        EH = sum(len(s) ** 2 for s in atoms.values() if len(s) > m)
        require(A * m >= E - EH, 'light old-atom square price')
        rows = []
        vals = F(0)
        heavy = F(0)
        linear = F(0)
        C = F(0)
        Z = F(0)
        EL = F(0)
        full = F(0)
        light_witness = None
        newonly_witness = None
        j = 0
        while A * 2 ** (j + 1) <= top:
            row, old, new = level(records, done, A, j)
            rows.append(row)
            full += T**j * row['D']
            C += T**j * row['C']
            Z += T**j * row['Z']
            EL += T**j * row['EL']
            if j < J:
                vals += T**j * row['D']
                heavy += T**j * row['DH']
            if j < Jlin:
                linear += T**j * row['D']
            if j < J and light_witness is None:
                groups = defaultdict(list)
                for e, src in atoms.items():
                    if len(src) <= m:
                        f = label(records, done, src[0], row['B'])
                        if f:
                            groups[f].append([e, len(src)])
                f = max(groups, key=lambda f: sum(v for _, v in groups[f]), default=0)
                if f and sum(v for _, v in groups[f]) > m:
                    light_witness = dict(
                        B=row['B'],
                        target=f,
                        threshold=m,
                        old_light_atoms=groups[f],
                        merged_mass=sum(v for _, v in groups[f]),
                    )
            if j < J and newonly_witness is None:
                f = max((f for f in new if not old[f]), key=lambda f: new[f], default=0)
                if f and new[f] > m:
                    newonly_witness = dict(
                        B=row['B'],
                        target=f,
                        new_mass=new[f],
                        original_sources=[
                            n
                            for n in range(A, 2 * A)
                            if label(records, done, n, row['B']) == f
                        ],
                    )
            j += 1
        tail = (
            T**j
            / (1 - T)
            * (
                2 * rows[-1]['old_mass'] * rows[-1]['new_mass']
                + rows[-1]['new_mass'] ** 2
            )
        )
        natural_tail = T**J / (1 - T) * (3 * A * A - 2 * A)
        linear_tail = T**Jlin / (1 - T) * (3 * A * A - 2 * A)
        require(
            natural_tail**4 <= F(36, 7) ** 4 * A**5,
            'uniform natural-height tail exponent',
        )
        require(linear_tail <= A, 'uniform linear tail')
        require(
            vals <= full <= full + tail <= vals + natural_tail,
            'complete natural-height enclosure',
        )
        require(
            linear <= full <= full + tail <= linear + linear_tail,
            'complete linear-tail enclosure',
        )
        error = (vals - heavy) + natural_tail
        require(
            error**4 <= F(60, 7) ** 4 * A**5, 'all light destinations and far tail paid'
        )
        Q = E + T * EL
        M = Q - E / (1 - T)
        require(
            full - MU * E == 3 * Q - F(27, 5) * E + F(3, 2) * C + Z / 4,
            'complete centered identity through the evaluated cutoff',
        )
        require(
            full - MU * E == 3 * M - F(9, 35) * E + F(3, 2) * C + Z / 4,
            'merger and centered-source compensation identity',
        )
        out = dict(
            A=A,
            J=J,
            H=A * 2**J,
            J_linear=Jlin,
            H_linear=A * 2**Jlin,
            E=E,
            E_heavy=EH,
            m=m,
            Bhat=vals,
            Bhat_heavy=heavy,
            natural_tail=natural_tail,
            light_and_far_error=error,
            Bfull_lo=full,
            Bfull_hi=full + tail,
            Blinear=linear,
            linear_tail=linear_tail,
            full_normalized_drift=(full - MU * E) / A,
            finite_heavy_residual=heavy - MU * EH,
            M=M,
            C=C,
            Z=Z,
            centered_joint=3 * M + F(3, 2) * C,
            levels=rows,
            light_witness=light_witness,
            newonly_witness=newonly_witness,
        )
        if q == 3:
            require(tail == 0, 'ternary pair future completed by actual cycles')
        result['rows'].append(out)
    return result
