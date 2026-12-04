"""Exact finite checks for phase repetition; no asymptotic inference."""

from __future__ import annotations

from .native import require

'Exact phase-factor first tests for the convergent comparison argument.'
from fractions import Fraction as F

from .phase_policy import EDGE, phase_words, pq, trace


def runs(bits):
    out = []
    a = 0
    for i, bit in enumerate((*bits, False)):
        if not bit:
            if i > a:
                out.append((a, i))
            a = i + 1
    return out


def run():
    out = []
    for q in (2, 5, 17, 22, 127):
        factors = phase_words(2 * q + 8)
        mismatch_max = 0
        min_agreement = q
        selected = []
        for w, (lo, hi) in factors.items():
            t = (lo + hi) / 2
            phases = [t]
            for k in w:
                p, d = pq(k)
                t = t * F(p, d)
                require(1 <= t < F(4, 3), 'phase_repetition: 1 <= t < F(4, 3)')
                phases.append(t)
            bad = [i for i in range(q) if w[i + 4] != w[i + q + 4]]
            require(len(bad) <= 2, 'phase_repetition: len(bad) <= 2')
            require(
                len(bad) < 2 or bad[1] == bad[0] + 1,
                'phase_repetition: len(bad) < 2 or bad[1] == bad[0] + 1',
            )
            mismatch_max = max(mismatch_max, len(bad))
            a, b = max(
                runs([w[i + 4] == w[i + q + 4] for i in range(q)]),
                key=lambda ab: ab[1] - ab[0],
                default=(0, 0),
            )
            min_agreement = min(min_agreement, b - a)
            require(b - a >= (q - 2) // 2, 'phase_repetition: b - a >= (q - 2) // 2')
            if q < 32:
                continue
            states = trace(w)
            a += 8
            b += 4
            while w[a - 2 : a] != (2, 1):
                a += 1
            require(a <= b, 'phase_repetition: a <= b')
            require(
                states[a] in ('A', 'B') and states[a] == states[a + q],
                "phase_repetition: states[a] in ('A', 'B') and states[a] == states[a + q]",
            )
            require(
                phases[a + q] > phases[a], 'phase_repetition: phases[a + q] > phases[a]'
            )
            require(
                b - a >= (q - 2) // 2 - 6, 'phase_repetition: b - a >= (q - 2) // 2 - 6'
            )
            for j in range(a, b):
                require(w[j] == w[j + q], 'phase_repetition: w[j] == w[j + q]')
                require(
                    EDGE[states[j], w[j]] == EDGE[states[j + q], w[j + q]],
                    'phase_repetition: EDGE[states[j], w[j]] == EDGE[states[j + q], w[j + q]]',
                )
            selected.append([a, b - a])
        out.append(
            {
                'q': q,
                'factors': len(factors),
                'max_mismatches': mismatch_max,
                'min_agreement': min_agreement,
                'min_identical_corrections': min(
                    (n for _, n in selected), default=None
                ),
            }
        )
    return out
