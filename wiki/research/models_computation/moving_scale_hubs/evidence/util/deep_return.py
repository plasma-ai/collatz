"""Exact complete-escape counts after a clocked first ordinary lower dip."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from util.graph import boundary_graph, step


def trace(n, R, H, q, c, K):
    seen = set()
    j = 0
    while R <= n < H:
        if n in seen:
            return 'cycle', n, j
        seen.add(n)
        j += n % 2
        n = step(n, q, c)
        if j > K:
            return 'beyond_clock', n, j
    return ('low' if n < R else 'high'), n, j


def stopped_balance(p, full, H, q, c):
    occupation = Counter()
    terminal = 0
    initial = sum(u * m for u, m in p.items())
    escaped = 0
    for u, mass in p.items():
        endpoint = abs(full[u])
        escaped += mass * (full[u] >= H)
        terminal += mass * endpoint
        n = u
        seen = set()
        while n != endpoint:
            if n in seen or not 0 < n < H:
                raise ValueError('complete exit-or-cycle-minimum stopping')
            seen.add(n)
            occupation[n] += mass
            n = step(n, q, c)
    positive = sum(
        m * (step(n, q, c) - n) for n, m in occupation.items() if step(n, q, c) > n
    )
    negative = sum(
        m * (n - step(n, q, c)) for n, m in occupation.items() if step(n, q, c) < n
    )
    defect = sum(m * ((q - 2) * n + c if n % 2 else -n) for n, m in occupation.items())
    if not (
        positive - negative == terminal - initial and defect == 2 * (terminal - initial)
    ):
        raise ValueError('exact stopped potential and parity defect')
    if H * escaped > terminal:
        raise ValueError('terminal potential majorizes complete escape count')
    return dict(
        initial=initial,
        terminal=terminal,
        occupation=sum(occupation.values()),
        signed_defect=defect,
        positive_drift=positive,
        negative_drift=negative,
        net_drift_over_initial=str(Fraction(terminal - initial, initial))
        if initial
        else '0',
        positive_drift_over_initial=str(Fraction(positive, initial))
        if initial
        else '0',
    )


def run(A, q, c, selected):
    H = 2 * A
    K = 32 * (A.bit_length() - 1) + 7
    ann, _ = boundary_graph(A // 2, H, q, c)
    full, _ = boundary_graph(1, H, q, c)
    starts = [
        n
        for n in range(A + 1 if selected else A // 2 + 1, H, 2)
        if not selected or ((q * n + c) % 4 == 0 and q * n + c < 4 * A)
    ]
    support = {ann[n] for n in starts if 0 < ann[n] < A // 2}
    R0 = 1 << ((A.bit_length() - 1 + 1) // 2)
    Rs = sorted({min(A // 4, R0 * (1 << shift)) for shift in (0, 1, 2, 3)})
    rows = []
    for R in Rs:
        p = Counter()
        ages = Counter()
        outcomes = Counter()
        for b in support:
            what, u, j = trace(b, R, H, q, c, K)
            outcomes[what] += 1
            if what == 'low':
                if not (R // 2 <= u < R and j <= K):
                    raise ValueError('ordinary first-dip band and clock')
                p[u] += 1
                ages[u, j] += 1
                if full[b] != full[u]:
                    raise ValueError('same complete label before and after the dip')
        escaping = {u: n for u, n in p.items() if full[u] >= H}
        L = sum(escaping.values())
        initial = sum(u * n for u, n in p.items())
        ratio = Fraction(H * L, initial) if initial else Fraction()
        # Independent full-orbit-prefix indicator, stopped only after the
        # actual exit or internal cycle, verifies the packet count itself.
        direct = 0
        for b in support:
            if full[b] < H:
                continue
            n = b
            j = 0
            hit = False
            while n < H:
                if n < R and j <= K:
                    hit = True
                j += n % 2
                n = step(n, q, c)
            direct += hit
        if direct != L:
            raise ValueError('complete future escape and first-dip partition')
        if R >= 4 * K:
            packet_bound = len(support) * (
                1 + 3 * (2 * K + 1) * (1 + Fraction(2 * A * K, R))
            )
            if sum(n * n for n in p.values()) > packet_bound:
                raise ValueError('second moment of actual first-dip packets')
        balance = (
            stopped_balance(p, full, H, q, c)
            if 1 << ((5 * (A.bit_length() - 1) + 7) // 8) == R
            else None
        )
        rows.append(
            dict(
                R=R,
                total_dips=sum(p.values()),
                dip_roots=len(p),
                deep_escape_sources=L,
                escaping_dip_roots=len(escaping),
                killed_dip_sources=sum(p.values()) - L,
                clock_remainder=outcomes['beyond_clock'],
                internal_cycle=outcomes['cycle'],
                escaping_mass_square=sum(n * n for n in escaping.values()),
                all_mass_square=sum(n * n for n in p.values()),
                initial_potential=initial,
                gambler_constant=str(ratio),
                L_over_R=str(Fraction(L, R)),
                stopped_balance=balance,
                packets=[[u, n, full[u]] for u, n in sorted(escaping.items())],
            )
        )
    return dict(
        A=A,
        map=[q, c],
        selected=selected,
        K=K,
        support=len(support),
        total_escape_sources=sum(full[b] >= H for b in support),
        tests=rows,
    )
