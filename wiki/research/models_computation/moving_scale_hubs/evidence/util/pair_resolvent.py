"""Complete source-pair potentials on the retained panels; exact future tails."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as F

from .exit_partitions import exits, require, step

MU = F(12, 5)
T = 1 / MU
SCALES = [256, 512, 1024, 2048, 4096]


def enc(x):
    if isinstance(x, F):
        return {'fraction': str(x), 'decimal': float(x)}
    raise TypeError(type(x))


def counts(ex, left, right):
    return Counter(ex[n] for n in range(left, right) if ex[n])


def energy(count):
    return sum(v * v for v in count.values())


def certified_tail_peaks(q, c):
    seeds = [27] if (q, c) == (3, 1) else [1, 5, 17] if q == 3 else [1]
    peaks = {}
    for seed in seeds:
        path, position, n = ([], {}, seed)
        for _ in range(1000):
            if n in position:
                break
            position[n] = len(path)
            path.append(n)
            n = step(n, q, c)
        else:
            raise AssertionError('seed has no completed cycle certificate')
        cycle_peak = max(path[position[n] :])
        m = cycle_peak
        for v in reversed(path):
            m = max(m, v)
            peaks[v] = m
    return peaks


def test(q, c):
    data = {B: exits(q, c, B) for B in SCALES}
    peaks = certified_tail_peaks(q, c)
    rows = []
    for i, A in enumerate(SCALES[:-1]):
        E = energy(counts(data[A][0], 1, A))
        qlo = F(0)
        oldrows = []
        for j, B in enumerate(SCALES[i:]):
            old = counts(data[B][0], 1, A)
            pair = energy(old)
            qlo += T**j * pair
            oldrows.append({'B': B, 'mass': sum(old.values()), 'pairs': pair})
        J = len(oldrows) - 1
        qtail = T ** (J + 1) / (1 - T) * oldrows[-1]['mass'] ** 2
        unknown_old = sum(
            (m for e, m in old.items() if e not in peaks or peaks[e] >= 2 * SCALES[-1])
        )
        qtail_refined = T ** (J + 1) / (1 - T) * unknown_old**2
        blo = F(0)
        births = []
        for j, B in enumerate(SCALES[i + 1 :]):
            ex = data[B][0]
            old = counts(ex, 1, A)
            new = counts(ex, A, 2 * A)
            value = 2 * sum((m * new[e] for e, m in old.items())) + energy(new)
            blo += T**j * value
            births.append(
                {
                    'B': B,
                    'old_mass': sum(old.values()),
                    'new_mass': sum(new.values()),
                    'pairs': value,
                }
            )
        last = births[-1]
        btail = (
            T ** len(births)
            / (1 - T)
            * (2 * last['old_mass'] * last['new_mass'] + last['new_mass'] ** 2)
        )
        unknown_old = sum(
            (m for e, m in old.items() if e not in peaks or peaks[e] >= 2 * SCALES[-1])
        )
        unknown_new = sum(
            (m for e, m in new.items() if e not in peaks or peaks[e] >= 2 * SCALES[-1])
        )
        btail_refined = (
            T ** len(births)
            / (1 - T)
            * (2 * unknown_old * unknown_new + unknown_new**2)
        )
        qnew = F(0)
        for j, B in enumerate(SCALES[i + 1 :]):
            qnew += T**j * energy(counts(data[B][0], 1, 2 * A))
        require(qnew == MU * (qlo - E) + blo, 'exact pair potential check')
        rows.append(
            {
                'A': A,
                'E': E,
                'old': oldrows,
                'births': births,
                'Q_lo': qlo,
                'Q_hi': qlo + qtail,
                'Q_ratio_lo': qlo / E,
                'Q_ratio_hi': (qlo + qtail) / E,
                'Q_ratio_hi_absorption': (qlo + qtail_refined) / E,
                'B_lo': blo,
                'B_hi': blo + btail,
                'B_hi_absorption': blo + btail_refined,
                'remaining_old': unknown_old,
                'remaining_new': unknown_new,
                'drift_lo': (blo - MU * E) / A,
                'drift_hi': (blo + btail - MU * E) / A,
                'drift_hi_absorption': (blo + btail_refined - MU * E) / A,
            }
        )
    return {'q': q, 'c': c, 'mu': MU, 'rows': rows}
