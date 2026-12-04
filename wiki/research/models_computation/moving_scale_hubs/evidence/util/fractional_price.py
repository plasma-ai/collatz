"""Certified 5/3 component prices on the SAME sources n<4096.

The integer cube-root enclosure gives each price an absolute error <2**-32.
The entire unresolved quinary future is enclosed geometrically.
"""

from __future__ import annotations

from fractions import Fraction as F
from functools import lru_cache

from . import complete_pairs as cp
from .exit_partitions import require

MU = F(21, 10)
T = 1 / MU
S = 2**32


def root3(n):
    lo, hi = (0, 1 << (n.bit_length() + 2) // 3)
    while lo + 1 < hi:
        m = (lo + hi) // 2
        if m**3 <= n:
            lo = m
        else:
            hi = m
    return hi if hi**3 == n else lo


@lru_cache(None)
def power(n):
    a = n**5 * S**3
    r = root3(a)
    require(r**3 <= a < (r + 1) ** 3, 'r ** 3 <= a < (r + 1) ** 3')
    return (F(r, S), F(r + (r**3 != a), S))


def energy(counts):
    vals = [power(v) for v in counts.values()]
    return (sum(v[0] for v in vals), sum(v[1] for v in vals))


def birth(L, N):
    if not N:
        return (F(0), F(0))
    a, b = (power(L + N), power(L))
    return (a[0] - b[1], a[1] - b[0])


def encode(x):
    if isinstance(x, F):
        return {'exact': str(x), 'decimal': float(x)}
    raise TypeError(type(x))


def solve(q, c):
    records, done, cycles, peak = cp.trajectories(q, c)
    top = 2**22 if q == 5 else 1 << peak.bit_length()
    qs = {}
    es = {}
    total = {}
    for A in [256, 512, 1024, 2048, 4096]:
        Qlo = Qhi = F(0)
        Flo = Fhi = F(0)
        J = (2 * (A.bit_length() - 1) + 2) // 3
        j = 0
        B = A
        while top >= B:
            ctr = cp.at_height(records, done, B, 1, A)
            elo, ehi = energy(ctr)
            if j == 0:
                es[A] = (elo, ehi)
            Qlo += T**j * elo
            Qhi += T**j * ehi
            if j <= J:
                Flo += T**j * elo
                Fhi += T**j * ehi
            j += 1
            B *= 2
        tail = T**j / (1 - T) * power(sum(ctr.values()))[1]
        if q == 3:
            require(tail == 0, 'tail == 0')
        qs[A] = (Qlo, Qhi + tail)
        require(Qhi + tail <= Fhi + F(10, 11) * A, 'Qhi + tail <= Fhi + F(10, 11) * A')
        total[A] = dict(
            A=A,
            E_lo=es[A][0],
            E_hi=es[A][1],
            Q_lo=Qlo,
            Q_hi=Qhi + tail,
            ratio_lo=Qlo / es[A][1],
            ratio_hi=(Qhi + tail) / es[A][0],
            tail=tail,
            J=J,
            H=A * 2**J,
            F_lo=Flo,
            F_hi=Fhi,
            finite_coalescence_cost=(Fhi - 2 * es[A][0]) / A,
            full_coalescence_cost=(Qhi + tail - 2 * es[A][0]) / A,
        )
        finite_K = {(3, 1): 3, (3, -1): 0, (5, 1): 4}[q, c]
        require(
            Qhi + tail <= 2 * es[A][0] + finite_K * A,
            'Qhi + tail <= 2 * es[A][0] + finite_K * A',
        )
    for A in [256, 512, 1024, 2048]:
        B = 2 * A
        j = 0
        Blo = Bhi = F(0)
        Glo = Ghi = Hlo = Hhi = F(0)
        previous = {}
        levels = []
        while top >= B:
            old = cp.at_height(records, done, B, 1, A)
            new = cp.at_height(records, done, B, A, 2 * A)
            sources = {}
            for n in range(1, 2 * A):
                from bisect import bisect_left

                k = bisect_left(records[n], B)
                if k < len(records[n]):
                    sources.setdefault(records[n][k], []).append(n)
                else:
                    require(done[n], 'done[n]')
            d = [birth(old[f], new[f]) for f in sources]
            dlo, dhi = (sum(x[0] for x in d), sum(x[1] for x in d))
            if j == 0:
                D0 = (dlo, dhi)
                glo = ghi = hlo = hhi = F(0)
            else:
                slo = shi = hlo = hhi = F(0)
                for L, N, members in previous.values():
                    n = members[0]
                    k = bisect_left(records[n], B)
                    val = birth(L, N)
                    if k < len(records[n]):
                        slo += val[0]
                        shi += val[1]
                    else:
                        require(done[n], 'done[n]')
                        hlo += val[0]
                        hhi += val[1]
                glo, ghi = (dlo - shi, dhi - slo)
                require(ghi >= 0, 'ghi >= 0')
                glo = max(F(0), glo)
            Blo += T**j * dlo
            Bhi += T**j * dhi
            Glo += T**j * glo
            Ghi += T**j * ghi
            Hlo += T**j * hlo
            Hhi += T**j * hhi
            previous = {f: (old[f], new[f], members) for f, members in sources.items()}
            levels.append(
                dict(B=B, D_lo=dlo, D_hi=dhi, G_lo=glo, G_hi=ghi, H_lo=hlo, H_hi=hhi)
            )
            j += 1
            B *= 2
        tail = T**j / (1 - T) * birth(sum(old.values()), sum(new.values()))[1]
        if q == 3:
            require(tail == 0, 'tail == 0')
            require(
                D0[0] + Glo - Hhi <= (1 - T) * Bhi, 'D0[0] + Glo - Hhi <= (1 - T) * Bhi'
            )
            require(
                D0[1] + Ghi - Hlo >= (1 - T) * Blo, 'D0[1] + Ghi - Hlo >= (1 - T) * Blo'
            )
        rhslo = MU * (qs[A][0] - es[A][1]) + Blo
        rhshi = MU * (qs[A][1] - es[A][0]) + Bhi + tail
        require(
            rhslo <= qs[2 * A][1] and rhshi >= qs[2 * A][0],
            'rhslo <= qs[2 * A][1] and rhshi >= qs[2 * A][0]',
        )
        total[A].update(
            B_lo=Blo,
            B_hi=Bhi + tail,
            birth_tail=tail,
            drift_lo=(Blo - MU * es[A][1]) / A,
            drift_hi=(Bhi + tail - MU * es[A][0]) / A,
            gain_lo=Glo,
            gain_hi=Ghi,
            loss_lo=Hlo,
            loss_hi=Hhi,
            D0_lo=D0[0],
            D0_hi=D0[1],
            levels=levels,
        )
    return dict(
        q=q,
        c=c,
        mu=MU,
        p='5/3',
        completed=sum(done.values()),
        unresolved=sum(not x for x in done.values()),
        rows=list(total.values()),
    )
