"""Author audit of the level-pigeonhole rank and of its finite diagnostics.

Exact finite arithmetic; no test here proves the all-input peak-capture
condition.  Required checks do not disappear under python -O.
"""

from __future__ import annotations

import importlib.util
import json
from fractions import Fraction
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(parents=True, exist_ok=True)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def step(n, a=3, b=1):
    return (a * n + b) // 2 if n & 1 else n // 2


def orbit(n, cap=100000):
    out = [n]
    seen = {n}
    while n > 1:
        n = step(n)
        require(n not in seen, 'unexpected nontrivial cycle')
        seen.add(n)
        out.append(n)
        require(len(out) <= cap, 'finite-test resource cap exhausted')
    return out


def macro(n):
    require(n > 1 and n & 1, 'core domain')
    x, w = n, 0
    while x & 1:
        x = step(x)
        w += 1
    while not x & 1:
        x //= 2
        w += 1
    return x, w


def ranks(xs, c=None):
    """c=None is N=4^(h^2), otherwise N=floor(c h^2)."""
    heights = [x.bit_length() for x in xs]
    L = [0] * len(xs)
    if c is None:
        peak = 0
        for j in range(len(xs) - 1, -1, -1):
            remaining = len(xs) - 1 - j
            # remaining <= 2^(2h^2), without allocating that huge integer.
            require(
                remaining == 0 or (remaining - 1).bit_length() <= 2 * heights[j] ** 2,
                'huge window binds: suffix shortcut inapplicable',
            )
            peak = max(peak, heights[j])
            L[j] = peak
    else:
        for j, h in enumerate(heights):
            N = int(c * h * h)
            L[j] = max(heights[j : j + N + 1])
    G = [0] * len(xs)
    S = [0] * len(xs)
    for j in range(len(xs) - 2, -1, -1):
        G[j] = G[j + 1] + 1 if xs[j + 1] > 1 and L[j + 1] == L[j] else 1
        require(G[j] <= (1 << L[j]) - 2, 'finite successful exit bound')
        S[j] = (1 << L[j]) + G[j]
        if xs[j + 1] == 1:
            require(S[j] >= 1, 'halt payment')
        elif L[j + 1] == L[j]:
            require(S[j] - S[j + 1] == 1, 'same-level identity')
        elif L[j + 1] < L[j]:
            require(S[j] - S[j + 1] >= 1, 'lower-level payment')
        else:
            require(S[j] - S[j + 1] < 0, 'higher-level failure')
    return L, G, S


def run():
    diagnostic = {}
    for c in (Fraction(1, 4), Fraction(1, 2), Fraction(1), Fraction(2)):
        false_positive, actual_bad, any_rise, score_bad = [], [], [], []
        unit_counts = {'odd_inputs': 0, 'ternary_units': 0}
        for m in range(5, 4096, 2):
            xs = orbit(m)
            L, G, S = ranks(xs, c)
            z, w = macro(m)
            require(xs[w] == z, 'literal macro')
            raised = any(xs[j + 1] > 1 and L[j + 1] > L[j] for j in range(w))
            margin = S[0] - S[w] - w
            unit_counts['odd_inputs'] += 1
            unit_counts['ternary_units'] += m % 3 != 0
            if raised:
                any_rise.append(m)
            if margin < 0:
                actual_bad.append(m)
            if raised and margin >= 0:
                false_positive.append(
                    {
                        'm': m,
                        'z': z,
                        'w': w,
                        'margin': margin,
                        'S': [S[0], S[w]],
                        'Lambda_prefix': L[: w + 1],
                        'path': xs[: w + 1],
                    }
                )
            sourceN = int(c * m.bit_length() ** 2)
            targetN = int(c * z.bit_length() ** 2)
            V = max(
                (x.bit_length() ** 2 if x > 1 else 0) + j
                for j, x in enumerate(xs[: sourceN + 1])
            )
            W = (
                max(
                    (x.bit_length() ** 2 if x > 1 else 0) + j
                    for j, x in enumerate(xs[w : w + targetN + 1])
                )
                if z > 1
                else 0
            )
            if V < w + W:
                score_bad.append(m)
        diagnostic[str(c)] = {
            'domain': unit_counts,
            'runs_with_internal_rise': len(any_rise),
            'actual_S_unit_failures': len(actual_bad),
            'score_failures': len(score_bad),
            'false_positive_count': len(false_positive),
            'first_false_positive': false_positive[:1],
            'first_actual_bad': actual_bad[:5],
        }

    spec = importlib.util.spec_from_file_location(
        'readout',
        ROOT
        / 'wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/evidence/util/readout.py',
    )
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)
    sources, packet = reader.expected_sources()
    fixtures = json.loads(
        (
            ROOT
            / 'wiki/research/models_computation/nonlinear_divisibility_reserves/finite_windows/evidence/assets/inputs.json'
        ).read_text()
    )
    named = [
        541,
        203,
        1082,
        82,
        62,
        190,
        728,
        95,
        91,
        41,
        31,
        121,
        514,
        257,
        560,
        280,
        517,
        776,
        523,
        785,
        16,
        8,
        14,
        26,
        178,
        134,
        7,
        13,
        89,
        67,
        2**128,
        2**128 - 1,
        12888,
        24467,
        46449,
        386520,
        733784,
        1393043,
        2644605,
        38288915,
        10939210859,
        12306612217,
        1986882188545807,
    ]
    named += [(7 << (k + 1)) - 2 for k in (95, 127)]
    named += [(1 << k) - 1 for k in range(3, 512, 2)]
    inputs = sorted(
        set(sources)
        | set(fixtures['core_sources'])
        | set(named)
        | set(fixtures['blind_sources'])
        | set(fixtures['reset_sources'])
        | set(fixtures['adjacent_sources'])
    )
    min_margin = None
    seen_edges = set()
    for x in inputs:
        xs = orbit(x)
        L, G, S = ranks(xs)
        for j in range(len(xs) - 1):
            require(S[j] >= S[j + 1] + 1, 'large-window finite payment')
            seen_edges.add(xs[j])
        a = (x & -x).bit_length() - 1
        m = x >> a
        if m > 1:
            z, w = macro(m)
            require(xs[a + w] == z, 'core on retained original')
            margin = S[a] - S[a + w] - w
            require(margin >= 0, 'retained macro payment')
            if min_margin is None or margin < min_margin[0]:
                min_margin = [margin, m, z, w]

    controls = []
    for a, b, n in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        xs = [n]
        x = step(n, a, b)
        while x != n:
            require(x > 1 and x not in xs, 'control guard/cycle')
            xs.append(x)
            x = step(x, a, b)
        L = max(x.bit_length() for x in xs)
        for x in xs:
            require(
                (len(xs) - 1).bit_length() <= 2 * x.bit_length() ** 2,
                'whole control period is inside window',
            )
        controls.append(
            {
                'a': a,
                'b': b,
                'cycle': xs,
                'Lambda': L,
                'S': 1 << (L + 1),
                'deficit_per_edge': 1,
            }
        )

    # The exact integer inequalities used for separate prefix consumers.
    require(243**10 > 2**9 * 128**10, 'GE logarithm lower bound')
    require(9**6 > 2 * 8**6, '9/8 logarithm lower bound')
    require(2187**11 > 2 * 2048**11, 'eleven logarithm lower bound')
    result = {
        'diagnostics': diagnostic,
        'retained': {
            'inputs': len(inputs),
            'packet_edges': len(packet),
            'distinct_T_edges': len(seen_edges),
            'min_core_margin': min_margin,
        },
        'controls': controls,
    }
    (OUT / 'lpr_audit.json').write_text(json.dumps(result, indent=2) + '\n')
    return result
