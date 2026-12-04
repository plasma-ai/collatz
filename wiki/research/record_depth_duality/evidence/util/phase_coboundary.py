"""Exact finite checks for phase coboundary; no asymptotic inference."""

from __future__ import annotations

from .native import require

'Rational first tests of the finite-phase-memory drift decomposition.'
from fractions import Fraction as F
from itertools import product

from .phase_policy import EDGE, pair, phase_words, pq


def phase(t):
    return t * F(32, 27) if t < F(9, 8) else t * F(8, 9)


def phase_back(t):
    return t * F(9, 8) if t < F(32, 27) else t * F(27, 32)


def orbit_cuts(n=12):
    cuts = {0: F(1)}
    for j in range(1, n + 1):
        cuts[j] = phase(cuts[j - 1])
        cuts[-j] = phase_back(cuts[1 - j])
    return cuts


def at(cells, t):
    return next((c for a, b, c in cells if a <= t < b))


def decompose(cells):
    cuts = orbit_cuts()
    ids = {v: j for j, v in cuts.items()}
    cells = sorted(cells)
    require(
        cells[0][0] == 1 and cells[-1][1] == F(4, 3),
        'phase_coboundary: cells[0][0] == 1 and cells[-1][1] == F(4, 3)',
    )
    require(
        all((cells[i][1] == cells[i + 1][0] for i in range(len(cells) - 1))),
        'phase_coboundary: all((cells[i][1] == cells[i + 1][0] for i in range(len(cells) - 1)))',
    )
    J = {0: cells[0][2] - F(3, 4) * cells[-1][2]}
    for i in range(1, len(cells)):
        a, _, d = cells[i]
        J[ids[a]] = (d - cells[i - 1][2]) / a
    S = sum(J.values(), F(0))
    H = {}
    val = F(0)
    for j in range(min(J), max(J) + 1):
        H[j] = val
        val += J.get(j, 0) - (S if j == 0 else 0)
    require(val == 0, 'phase_coboundary: val == 0')
    K = 4 * H.get(0, 0) + 3 * sum((cuts[j] * h for j, h in H.items() if j != 0), F(0))
    hc = []
    old = F(1)
    for t, j in sorted(((cuts[j], j) for j, h in H.items() if j != 0 and h)):
        hc.append((old, t, K))
        K += t * H[j]
        old = t
    hc.append((old, F(4, 3), K))
    boundaries = {F(1), F(4, 3), F(9, 8)}
    boundaries.update((a for a, _, _ in cells))
    boundaries.update((a for a, _, _ in hc))
    boundaries.update((phase_back(a) for a, _, _ in hc))
    bs = sorted(boundaries)
    for a, b in zip(bs, bs[1:]):
        for t in (a, (a + b) / 2):
            nxt = phase(t)
            lam = nxt / t
            require(
                at(cells, t) == 4 * S + at(hc, nxt) / lam - at(hc, t),
                'phase_coboundary: at(cells, t) == 4 * S + at(hc, nxt) / lam - at(hc, t)',
            )
    return (S, hc, J)


def policy_cells():
    hist = {
        (1, 1, 2, 1): 'A',
        (1, 2, 1, 1): 'C',
        (2, 1, 1, 2): 'D',
        (1, 2, 1, 2): 'E',
        (2, 1, 2, 1): 'B',
    }
    cells = []
    for w, (lo, hi) in phase_words(5).items():
        lam = F(1)
        for k in w[:4]:
            p, q = pq(k)
            lam *= F(p, q)
        p, _ = pq(w[-1])
        _, eta = EDGE[hist[w[:4]], w[-1]]
        cells.append((lo * lam, hi * lam, F(eta, p)))
    return sorted(cells)


def lift_digits(word, digits):
    P, Q, C = (1, 1, 0)
    for k, eta in zip(word, digits):
        p, q = pq(k)
        P, C, Q = (p * P, p * C + eta * Q, q * Q)
    a = -C * pow(P, -1, Q) % Q
    x = a + Q
    initial = x
    for k, eta in zip(word, digits):
        p, q = pq(k)
        require((p * x + eta) % q == 0, 'phase_coboundary: (p * x + eta) % q == 0')
        y = (p * x + eta) // q
        require(
            pair(x, k) == y and y >= 3, 'phase_coboundary: pair(x, k) == y and y >= 3'
        )
        x = y
    return initial


def run():
    cases = {}
    for name, cells in [
        ('policy', policy_cells()),
        ('negative_policy', [(a, b, -d) for a, b, d in policy_cells()]),
        ('core1', [(F(1), F(9, 8), F(-5, 32)), (F(9, 8), F(4, 3), F(1, 8))]),
        ('zero', [(F(1), F(4, 3), F(0))]),
    ]:
        S, hc, J = decompose(cells)
        cases[name] = {
            'S': str(S),
            'J': {str(j): str(v) for j, v in J.items()},
            'K_cells': [[str(a), str(b), str(k)] for a, b, k in hc],
        }
        if name == 'policy':
            require(S > 0, 'phase_coboundary: S > 0')
        if name == 'negative_policy':
            require(S < 0, 'phase_coboundary: S < 0')
        if name in ('core1', 'zero'):
            require(S == 0, 'phase_coboundary: S == 0')
    require(cases['policy']['S'] == '2511/262144', 'exact policy drift coefficient')
    require(
        [row[2] for row in cases['policy']['K_cells']]
        == ['26865/8192', '29513/8192', '31561/8192', '7867/2048', '8955/2048'],
        'exact policy transfer coefficients',
    )
    future_cells = sorted(
        ((lo, hi, pq(w[0])[0]) for w, (lo, hi) in phase_words(4).items())
    )
    signs = {-1: 0, 0: 0, 1: 0}
    for etas in product((-1, 0, 1), repeat=len(future_cells)):
        cc = [(a, b, F(eta, p)) for (a, b, p), eta in zip(future_cells, etas)]
        S, _, _ = decompose(cc)
        signs[(S > 0) - (S < 0)] += 1
    witnesses = []
    for m in (1, 2, 4, 8, 16):
        t = F(32, 27)
        word = []
        for _ in range(3 * m + 6):
            k = 2 if t < F(9, 8) else 1
            word.append(k)
            t = phase(t)
        seen = {}
        chosen = None
        for i in range(m, len(word)):
            block = tuple(word[i - m : i + 1])
            if block in seen:
                chosen = (seen[block], i, block)
                break
            seen[block] = i
        require(chosen is not None, 'phase_coboundary: chosen is not None')
        i, j, block = chosen
        digits = [0] * len(word)
        digits[j] = 1
        x = lift_digits(word, digits)
        witnesses.append(
            {
                'm': m,
                'indices': [i, j],
                'block': list(block),
                'source': str(x),
                'length': len(word),
                'digits': digits,
            }
        )
    out = {
        'decompositions': cases,
        'all_future_four_letter_rules': signs,
        'finite_memory_counterexamples': witnesses,
    }
    return out
