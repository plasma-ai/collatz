"""Full long source circuit by sparse incidence and exact continuants.

No dense matrix or enormous expanded product is needed: every full product
overlap is checked, then its verified cycle Gram gives both full norms.
"""

from collections import Counter
from fractions import Fraction as Q
import json
from pathlib import Path
import sys
import time

COMMON = (
    Path(__file__).resolve().parents[3]
    / 'L3721_timed_affine_source_grams/evidence/util'
)
sys.path.insert(0, str(COMMON))

from center_profiles import orbit, lifted, require, encode


def adjacency(F, vertices):
    auto = Counter()
    for v in F:
        for w in F:
            auto[tuple(a - b for a, b in zip(v, w))] += 1
    lookup = {v: i for i, v in enumerate(vertices)}
    require(len(lookup) == len(vertices), 'all circuit monomials distinct')
    out = {i: {} for i in range(len(vertices))}
    for i, v in enumerate(vertices):
        for shift, c in auto.items():
            if not any(shift):
                continue
            w = tuple(a + b for a, b in zip(v, shift))
            if w in lookup:
                out[i][lookup[w]] = c
    return out


def continuants(lam, targets):
    out = {-1: (0, 0), 0: (1, 0)}
    before, current, dbefore, dcurrent = 0, 1, 0, 0
    for k in range(1, max(targets) + 1):
        before, current, dbefore, dcurrent = (
            current,
            lam * current - before,
            dcurrent,
            current + lam * dcurrent - dbefore,
        )
        if k in targets:
            out[k] = (current, dcurrent)
    return out


def logarithmic_decade(x):
    require(x > 0, 'positive even closure gain')
    num, den = x.numerator, x.denominator
    k = len(str(num)) - len(str(den))
    if k >= 0:
        if num < den * 10**k:
            k -= 1
    elif num * 10 ** (-k) < den:
        k -= 1
    require(Q(10) ** k <= x < Q(10) ** (k + 1), 'exact decade enclosure')
    return k


def work():
    sys.set_int_max_str_digits(100000)
    start = time.monotonic()
    n, N = 65535, 23
    xs = orbit(n, N)
    labs = lifted(xs)
    indices = [2, 4, 6, 22]
    coeff = [7537, -10978, 2929, 512]
    require(
        sum(coeff)
        == sum(m * i for m, i in zip(coeff, indices))
        == sum(m * xs[i] for m, i in zip(coeff, indices))
        == 0,
        'primitive timed source relation',
    )
    pos, neg = [], []
    for i, m in zip(indices, coeff):
        (pos if m > 0 else neg).extend([i] * abs(m))
    steps = list(zip(pos, neg))
    steps.sort(key=lambda ji: (ji[0] - ji[1] < 0, ji[0] - ji[1]))
    vertices = [(0, 0, 0)]
    cur = (0, 0, 0)
    for k, (j, i) in enumerate(steps):
        cur = (
            cur[0] + j - i,
            cur[1] + labs[j][0] - labs[i][0],
            cur[2] + labs[j][1] - labs[i][1],
        )
        if k + 1 < len(steps):
            require(cur[0] > 0, 'strict positive time at every nonconstant vertex')
            vertices.append(cur)
    require(
        cur[0] == 0 and cur[1] * n + cur[2] == 0 and cur[1] != 0,
        'fixed-source affine closure',
    )
    L = len(vertices)
    p = (L - 1) // 2
    q = L - 1 - p
    unfolded = [
        v if k <= p else tuple(a - b for a, b in zip(v, cur))
        for k, v in enumerate(vertices)
    ]
    actual = [(t, A * n + B) for t, A, B in vertices]
    require(all(x >= 0 for t, x in actual), 'actual multiplier is a bidisk polynomial')
    fullF = [(t, (1 << (N - 1)) * x) for t, x in enumerate(xs)]
    affineF = [(t, *lab) for t, lab in enumerate(labs)]
    Gactual = adjacency(fullF, actual)
    Greference = adjacency(affineF, unfolded)
    for k in range(L):
        expected = {(k - 1) % L: 1, (k + 1) % L: 1}
        require(Gactual[k] == expected, 'complete actual Gram is exactly the cycle')
        expected.pop(p + 1 if k == p else p if k == p + 1 else -1, None)
        require(
            Greference[k] == expected, 'complete reference Gram is both unfolded arms'
        )
    lam = N + 1
    U = continuants(lam, {L - 1, L - 2, p, p - 1, q, q - 1})
    R, dR = U[L - 2]
    S, dS = U[L - 1]
    parity = (-1) ** L
    E = Q(lam) - 2 * Q(R + parity, S)
    multiplier_norm = Q(1) - 2 * Q(dR * S - (R + parity) * dS, S * S)
    reference = Q(lam)
    for length in [p, q]:
        reference -= Q(U[length - 1][0], U[length][0])
    gain = reference - E
    require(
        multiplier_norm >= 1 and E - multiplier_norm > 0, 'both complete positive norms'
    )
    out = {
        'n': n,
        'N': N,
        'indices': indices,
        'coefficients': coeff,
        'order': L,
        'source_equation': [cur[1], cur[2]],
        'source_realization': cur[1] * n + cur[2],
        'directions': L - 1,
        'lambda': lam,
        'arm_lengths': [p, q],
        'bidisk': True,
        'actual_energy': E,
        'reference_energy': reference,
        'paid_source_gain': gain,
        'gain_decade': logarithmic_decade(gain),
        'multiplier_norm': multiplier_norm,
        'product_norm': E - multiplier_norm,
        'last_h_time': max(t for t, x in actual),
        'last_product_time': max(t for t, x in actual) + N - 1,
        'multiplier_formula': 'h_j=(-1)^j*(U_(L-j-1)+(-1)^L*U_(j-1))/U_(L-1), U_-1=0,U_0=1,U_(k+1)=lambda*U_k-U_(k-1)',
        'seconds': time.monotonic() - start,
    }
    return out
