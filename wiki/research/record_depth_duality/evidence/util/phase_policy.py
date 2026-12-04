"""Exact finite checks for phase policy; no asymptotic inference."""

from __future__ import annotations

from .native import require

'Exact five-state bad-shadow policy, finite lifts, and affine return check.'
from fractions import Fraction as F
from itertools import product

from .induced_returns import pair
from .ordered_returns import phase_words

RES = {'A': 10, 'B': 71, 'C': 27, 'D': 11, 'E': 9}
EDGE = {
    ('A', 1): ('C', 1),
    ('B', 1): ('C', -1),
    ('A', 2): ('E', 4),
    ('B', 2): ('E', -4),
    ('C', 2): ('D', 0),
    ('D', 1): ('A', 2),
    ('E', 1): ('B', 0),
}


def pq(k):
    return (8, 9) if k == 1 else (32, 27)


def shadows(z, k):
    y = pair(z, k)
    require(y is not None, 'phase_policy: y is not None')
    src = {(z - r) // 3 for r in range(-2, 3) if (z - r) % 3 == 0}
    dst = {(y - r) // 3 for r in range(-2, 3) if (y - r) % 3 == 0}
    return any((pair(x, k) in dst for x in src))


def trace(word, initial=None):
    s = initial or ('D' if word[0] == 1 else 'C')
    out = [s]
    for k in word:
        s, _ = EDGE[s, k]
        out.append(s)
    return out


def lift(word, initial=None):
    states = trace(word, initial)
    a, M, P, Q, C = (RES[states[0]], 81, 1, 1, 0)
    for i, k in enumerate(word):
        p, q = pq(k)
        nxt, eta = EDGE[states[i], k]
        P, C, Q = (p * P, p * C + eta * Q, q * Q)
        new_M = 81 * Q
        new_a = (RES[nxt] * Q - C) * pow(P, -1, new_M) % new_M
        require(new_a % M == a, 'phase_policy: new_a % M == a')
        a, M = (new_a, new_M)
    x = a + M
    xs = [x]
    for i, k in enumerate(word):
        require(x % 81 == RES[states[i]], 'phase_policy: x % 81 == RES[states[i]]')
        require(not shadows(x, k), 'phase_policy: not shadows(x, k)')
        y = pair(x, k)
        require(y is not None and y >= 3, 'phase_policy: y is not None and y >= 3')
        x = y
        xs.append(x)
    require(x % 81 == RES[states[-1]], 'phase_policy: x % 81 == RES[states[-1]]')
    return xs


def affine(word, state):
    slope, const = (F(1), F(0))
    for k in word:
        p, q = pq(k)
        state, eta = EDGE[state, k]
        slope, const = (p * slope / q, (p * const + eta) / q)
    return (state, slope, const)


def run():
    edges = []
    for (s, k), (t, eta) in EDGE.items():
        p, q = pq(k)
        z = RES[s]
        require(
            pair(z, k) == (p * z + eta) // q,
            'phase_policy: pair(z, k) == (p * z + eta) // q',
        )
        require((p * z + eta) % q == 0, 'phase_policy: (p * z + eta) % q == 0')
        require(
            (RES[t] - pair(z, k)) % (81 // q) == 0,
            'phase_policy: (RES[t] - pair(z, k)) % (81 // q) == 0',
        )
        require(not shadows(z, k), 'phase_policy: not shadows(z, k)')
        require(not shadows(z + 81, k), 'phase_policy: not shadows(z + 81, k)')
        edges.append([s, k, t, eta])
    totals = {}
    for n in range(1, 11):
        count = 0
        for w in product((1, 2), repeat=n):
            if any((w[i : i + 2] == (2, 2) for i in range(n - 1))) or any(
                (w[i : i + 3] == (1, 1, 1) for i in range(n - 2))
            ):
                continue
            lift(w)
            count += 1
        totals[n] = count
    history = {}
    for w in product((1, 2), repeat=8):
        if any((w[i : i + 2] == (2, 2) for i in range(7))) or any(
            (w[i : i + 3] == (1, 1, 1) for i in range(6))
        ):
            continue
        for initial in RES:
            try:
                states = trace(w, initial)
            except KeyError:
                continue
            for i in range(4, len(states)):
                h = w[i - 4 : i]
                require(
                    h not in history or history[h] == states[i],
                    'phase_policy: h not in history or history[h] == states[i]',
                )
                history[h] = states[i]
    shifts = {'A': F(0), 'B': F(1, 4)}
    formulas = {}
    for label, w in [('L', (1, 2, 1)), ('S', (2, 1))]:
        values = []
        for s in ('A', 'B'):
            t, lam, c = affine(w, s)
            d = lam * (shifts[s] + 3) + c - shifts[t] - 3
            values.append((lam, d))
        require(values[0] == values[1], 'phase_policy: values[0] == values[1]')
        require(values[0][1] > 0, 'phase_policy: values[0][1] > 0')
        formulas[label] = [str(v) for v in values[0]]
    require(
        formulas == {'L': ['2048/2187', '325/2187'], 'S': ['256/243', '41/972']},
        "phase_policy: formulas == {'L': ['2048/2187', '325/2187'], 'S': ['256/243', '41/972']}",
    )
    true_tests = []
    for n in (4, 8, 16, 32, 64):
        for w in phase_words(n):
            lift(w)
        true_tests.append([n, n + 1])
    out = {
        'edges': edges,
        'sft_words_lifted': totals,
        'true_phase_lifts': true_tests,
        'memory4': {''.join(map(str, k)): v for k, v in history.items()},
        'shifted_returns': formulas,
    }
    return out
