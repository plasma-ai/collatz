"""Exploratory actual-law head/tail coherence and exact line countermodel.

The phase DP sums every word with total height at most H (no per-letter
cutoff). Integer residues are exact before conversion to complex floats.
Floating output is diagnostic, not a rigorous phase certificate.
"""

import json
import math
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.signal import lfilter


def phase_table(n, xi, height):
    q = 3**n
    residues = []
    v = xi % q
    for _ in range(height + 1):
        residues.append(v)
        v = (v + (q if v & 1 else 0)) // 2
    table = []
    for _ in range(n):
        table.append(np.exp(-2j * np.pi * np.array([v % q / q for v in residues])))
        q //= 3
    return table


def coherence(n, xi, tau=0.0):
    H = 5 * n + 64
    phases = phase_table(n, xi, H)
    w = np.exp(1j * tau) / 2
    head = [np.eye(1, H + 1, dtype=complex)[0]]
    for ph in phases:
        head.append(ph * lfilter([0, w], [1, -w], head[-1]))
    tail = np.ones(H + 1, dtype=complex)
    numerator = abs(head[n].sum())
    rows = []
    worst = 0.0
    for k in range(n, -1, -1):
        terms = head[k] * tail
        worst = max(worst, abs(terms.sum() - head[n].sum()))
        if k in {0, n // 4, n // 2, 3 * n // 4, 9 * n // 10, n}:
            period = 2 * 3 ** (n - k - 1) if k < n else 1
            if period <= H:
                grouped = np.zeros(period, dtype=complex)
                np.add.at(grouped, np.arange(H + 1) % period, head[k])
                grouped_terms = grouped * tail[:period]
            else:
                grouped_terms = terms
            denominator = float(np.abs(grouped_terms).sum())
            rows.append(
                {
                    'k': k,
                    'phi': float(numerator),
                    'denominator': denominator,
                    'coherence': float(numerator / denominator)
                    if denominator
                    else None,
                    'ungrouped_denominator': float(np.abs(terms).sum()),
                    'grouping_error': float(abs(grouped_terms.sum() - head[n].sum())),
                    'head_l1': float(np.abs(head[k]).sum()),
                    'dominant_height': int(np.abs(terms).argmax()),
                }
            )
        if k:
            tail = lfilter([0, w], [1, -w], (phases[k - 1] * tail)[::-1])[::-1]
    tail_bound = float(Fraction(sum((math.comb(H, j) for j in range(n))), 2**H))
    if not worst < 2e-13:
        raise ArithmeticError(worst)
    return {
        'n': n,
        'xi': str(xi % 3**n),
        'tau': tau,
        'height': H,
        'height_tail': tail_bound,
        'composition_max_error': float(worst),
        'rows': rows[::-1],
    }


def exact_countermodel():
    """Check the negative-binomial convolution, without floating arithmetic."""
    count = 0
    for n in range(2, 14):
        for k in range(1, n):
            for height in range(n, 4 * n + 1):
                lhs = math.comb(height - 1, n - 1)
                rhs = sum(
                    (
                        math.comb(a - 1, k - 1) * math.comb(height - a - 1, n - k - 1)
                        for a in range(k, height - (n - k) + 1)
                    )
                )
                if not lhs == rhs:
                    raise ArithmeticError('Failed finite obligation: lhs == rhs')
                count += 1
    upper = Fraction(sum((math.comb(29, j) for j in range(10))), 2**29)
    if not upper < Fraction(1, 2):
        raise ArithmeticError('Failed finite obligation: upper < Fraction(1, 2)')
    return {
        'negative_binomial_convolutions': count,
        'plateau_counterexample': {
            'n': 20,
            'k': 10,
            'exponent': 60,
            'rhs_probability_upper': str(upper),
            'rhs_probability_float': float(upper),
        },
    }
