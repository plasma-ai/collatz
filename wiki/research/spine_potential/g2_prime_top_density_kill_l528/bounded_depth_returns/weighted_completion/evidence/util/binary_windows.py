"""Exact checks of the corrected binary descent, valuation, and controls.

Finite evidence only. All mathematical checks use an explicit require,
including under python -O. No cached success is consumed.
"""

from fractions import Fraction as F
from itertools import combinations
import json
from math import comb, gcd
from pathlib import Path
import random

import flint

P, Q, D = 243, 128, 115
LAM = F(P, Q)
HERE = Path(__file__).resolve().parents[1]


DEP = (172, 136)


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1


def prefix_E(s):
    E = [0]
    for i, b in enumerate(s):
        E.append(243 * E[-1] + DEP[b] * 128**i)
    return E


def lll_candidates(s, m, Tmax):
    D = [[s[i + r] - s[i] for i in range(Tmax + 1)] for r in range(1, m)]
    shift = max(0, 7 * Tmax - 8)
    w = [max(1, (243**j * 128 ** (Tmax - j)) >> shift) for j in range(Tmax + 1)]
    W = 1 << ((93 * Tmax) // 100 + 60)
    rows = []
    for j in range(Tmax + 1):
        row = [0] * (Tmax + 1) + [W * D[r][j] for r in range(m - 1)]
        row[j] = w[j]
        rows.append(row)
    R = flint.fmpz_mat(rows).lll()
    vecs = []
    for k in range(R.nrows()):
        row = [int(R[k, j]) for j in range(R.ncols())]
        if any(row[Tmax + 1 :]):
            continue
        x = [row[j] // w[j] for j in range(Tmax + 1)]
        if any(x):
            vecs.append(x)
    out = list(vecs)
    for a in range(min(8, len(vecs))):
        for b in range(a + 1, min(8, len(vecs))):
            out.append([p + q for p, q in zip(vecs[a], vecs[b])])
            out.append([p - q for p, q in zip(vecs[a], vecs[b])])
    return out


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def val2(x):
    x = F(x)
    require(x != 0, 'finite valuation')
    return v2(x.numerator) - v2(x.denominator)


def norm(x):
    return sum(abs(a) * LAM**i for i, a in enumerate(x))


def multiply(x):
    out = [0] * (len(x) + 1)
    for i, a in enumerate(x):
        out[i] -= P * a
        out[i + 1] += Q * a
    return out


def divide(x):
    rem, beta = list(x), [0] * (len(x) - 1)
    for j in range(len(x) - 1, 0, -1):
        require(rem[j] % Q == 0, 'integral polynomial quotient')
        beta[j - 1] = rem[j] // Q
        rem[j - 1] += P * beta[j - 1]
    require(rem[0] == 0, 'zero polynomial remainder')
    return beta


def pair(s, gamma):
    T = max(i for i, a in enumerate(gamma) if a)
    gamma = gamma[: T + 1]
    target = sum(a * s[i] for i, a in enumerate(gamma))
    kappa = 172 * sum(gamma) - 36 * target
    E = prefix_E(s[:T])
    A = 115 * sum(a * P**i * Q ** (T - i) for i, a in enumerate(gamma))
    B = 115 * sum(a * E[i] * Q ** (T - i) for i, a in enumerate(gamma)) + kappa * Q**T
    return A, B, target, T


def window(s, gamma, m):
    target = sum(a * s[i] for i, a in enumerate(gamma))
    return all(
        sum(a * s[i + r] for i, a in enumerate(gamma)) == target for r in range(m)
    )


def finite_tail_seed(s):
    # Infinite zero tail, evaluated exactly as a rational number in Z_2.
    return -F(172, 115) + 36 * sum(
        F(bit * Q**i, P ** (i + 1)) for i, bit in enumerate(s)
    )


def cyclic_word(order):
    for mask in range(1, 1 << order, 2):
        state, seen, word = 1, set(), []
        while state not in seen:
            seen.add(state)
            word.append(state & 1)
            state = (state >> 1) | (((state & mask).bit_count() % 2) << (order - 1))
        if len(word) == (1 << order) - 1 and state == 1:
            return word
    raise AssertionError('primitive binary recurrence')


def run():
    rng = random.Random(4394)
    report = dict(
        window_checks=0,
        nonzero_surplus_checks=0,
        descent_checks=0,
        iterated_norm_checks=0,
    )
    # These rational inequalities give log2(P/Q)<.925 and the final constant<10.
    require(3**200 < 2**317, 'exact slope rounding')
    require(459 * 243 < 115 * 2**10, 'exact height constant')
    for m in range(2, 11):
        for trial in range(6):
            s = [rng.randrange(2) for _ in range(3 * m + 5)]
            z = finite_tail_seed(s)
            for gamma in lll_candidates(s, m, 2 * m):
                T = max(i for i, a in enumerate(gamma) if a)
                gamma = gamma[: T + 1]
                require(window(s, gamma, m), 'exact window equation')
                A, B, _, _ = pair(s, gamma)
                require(
                    abs(A) + abs(B) <= 459 * Q**T * norm(gamma),
                    'corrected complete height bound',
                )
                report['window_checks'] += 1
                if A * z + B:
                    require(val2(A * z + B) >= 7 * (T + m), 'same-index precision')
                    g = gcd(A, B)
                    # This exact inequality is the exponential of Proposition W.
                    valuation = val2((A * z + B) / g)
                    height = abs(A // g) + abs(B // g)
                    require(
                        F(2) ** valuation * 459 * norm(gamma) >= Q**m * height,
                        'primitive surplus bound',
                    )
                    report['nonzero_surplus_checks'] += 1
                if A == 0 and norm(gamma) < F(115, 2) * Q ** (m - 1):
                    beta = divide(gamma)
                    require(window(s, beta, m + 1), 'descent adds one column')
                    require(B == 0, 'descent kills complete pullback')
                    require(
                        norm(beta) <= F(T, P) * norm(gamma), 'one-step quotient norm'
                    )
                    report['descent_checks'] += 1
    # Force the source row to vanish independently, then test the quotient
    # window equations; unlike the norm tests below, the quotient is not an input.
    for m in range(3, 10):
        for _ in range(3):
            T = 2 * m
            s = [rng.randrange(2) for _ in range(3 * m + 2)]
            W = 2 ** (32 * m + 32)
            rows = []
            for i in range(T + 1):
                row = [0] * (T + 1) + [W * (s[i + r] - s[i]) for r in range(1, m)]
                row[i] = 1
                row.append(W * P**i * Q ** (T - i))
                rows.append(row)
            reduced = flint.fmpz_mat(rows).lll()
            for j in range(reduced.nrows()):
                values = [int(reduced[j, i]) for i in range(reduced.ncols())]
                if any(values[T + 1 :]):
                    continue
                gamma = values[: T + 1]
                while gamma and gamma[-1] == 0:
                    gamma.pop()
                if not gamma or norm(gamma) >= F(115, 2) * Q ** (m - 1):
                    continue
                A, B, _, degree = pair(s, gamma)
                require(
                    A == 0 and window(s, gamma, m),
                    'independently selected source-zero relation',
                )
                beta = divide(gamma)
                require(window(s, beta, m + 1) and B == 0, 'full descent conclusion')
                require(norm(beta) <= F(degree, P) * norm(gamma), 'descent norm bound')
                report['descent_checks'] += 1
    require(report['descent_checks'] > 0, 'descent branch exercised')
    for multiplicity in range(1, 9):
        for _ in range(20):
            beta = [rng.randrange(-9, 10) for _ in range(rng.randrange(1, 12))]
            if not any(beta):
                beta[0] = 1
            gamma = beta
            for _ in range(multiplicity):
                gamma = multiply(gamma)
            for j in range(1, multiplicity + 1):
                quotient = gamma
                for _ in range(j):
                    quotient = divide(quotient)
                require(
                    norm(quotient) <= F(comb(len(gamma) - 1, j), P**j) * norm(gamma),
                    'binomial repeated-quotient bound',
                )
                report['iterated_norm_checks'] += 1
    # The omitted two bits in the uncorrected formula are exercised by a single nonzero digit.
    m = 3
    s = [0] * m + [1] + [0] * 8
    z = finite_tail_seed(s)
    N = 115 * z + 172
    require(N == F(4140 * Q**m, P ** (m + 1)), 'exact defect series')
    require(val2(N) == 7 * m + 2, 'two-bit valuation correction')
    report['valuation_counterexample'] = dict(
        m=m, seed=str(z), N=str(N), valuation=val2(N)
    )
    # An identically zero initial pullback can have a later breaking defect.
    s = [0] * (m + 1) + [1] + [0] * 8
    gamma = [-P, Q]
    A, B, target, _ = pair(s, gamma)
    require((A, B, target) == (0, 0, 0), 'source-factor zero pullback')
    defects = [
        sum(a * s[i + r] for i, a in enumerate(gamma)) for r in range(len(s) - 1)
    ]
    first = next(i for i, a in enumerate(defects) if a)
    require(
        first == m and defects[first] == Q, 'nonpersistent zero line first breaks by128'
    )
    report['breaking_zero_line'] = dict(
        m=m, gamma=gamma, first=first, defect=defects[first]
    )
    # The retained sourceful legal zero line, in the actual z=x+1 coordinate.
    fixture = HERE / 'assets/zero_line.json'
    data = json.loads(fixture.read_text())
    # This fixture's owner labels 1 by deposit172, opposite to this module.
    bits = [1 - int(bit) for bit in data['binary_prefix']]
    z0 = 36 * data['v0'] - 4
    z = z0
    for bit in bits:
        require((P * z + DEP[bit]) % Q == 0, 'literal legal zero-line history')
        z = (P * z + DEP[bit]) // Q
    A, B, _, _ = pair(bits, data['gamma'])
    require(A != 0 and A * z0 + B == 0, 'sourceful zero evaluation survives deflation')
    g = gcd(A, B)
    require((A // g, B // g) == (1, -z0), 'full seed-zero primitive pair')
    report['retained_zero_line'] = dict(z0=z0, primitive=[A // g, B // g])
    # Signed and changed-multiplier positive cycles use their own legal alphabets.
    cycles = []
    for q, sign, x, bits in (
        (3, -1, 5, '110'),
        (3, -1, 17, '11110111000'),
        (5, 1, 1, '11000'),
        (3, 1, 1, '10'),
    ):
        z0 = (q - 2) * x + sign
        z = z0
        odd, deposit = 0, 0
        for i, bit in enumerate(bits):
            require((x % 2) == int(bit), 'literal control parity')
            if bit == '1':
                x = (q * x + sign) // 2
                z = q * z // 2
                odd += 1
                deposit *= q
            else:
                x //= 2
                z = (z + sign) // 2
                deposit += sign * 2**i
            require(z == (q - 2) * x + sign, 'control shifted lattice')
        require(
            z == z0 and (q**odd - 2 ** len(bits)) * z0 + deposit == 0,
            'cycle zero evaluation',
        )
        cycles.append(dict(q=q, sign=sign, z0=z0, word=bits))
    report['cycles'] = cycles
    require(3125**2 > 128**3, 'negative quinary T=2m slope')
    # Full-digit seed four and the source-annihilating filter.
    zs = [4]
    es = []
    for _ in range(20):
        e = (-P * zs[-1]) % Q
        es.append(e)
        zs.append((P * zs[-1] + e) // Q)
    filt = [P, -P - Q, Q]
    value = sum(a * z for a, z in zip(filt, zs))
    require(value == es[1] - es[0] and value != 0, 'source filter is a constant')
    raw_A = sum(a * P**i * Q ** (2 - i) for i, a in enumerate(filt))
    full_deposits = [0, es[0], P * es[0] + Q * es[1]]
    raw_B = sum(a * full_deposits[i] * Q ** (2 - i) for i, a in enumerate(filt))
    content = gcd(raw_A, raw_B)
    require(raw_A == 0 and raw_B == Q**2 * value, 'complete source-filter pullback')
    require(
        (raw_A // content, raw_B // content) == (0, 1)
        and val2(raw_B) - v2(content) == 0,
        'all filter precision lost to content',
    )
    report['full_digit_filter'] = dict(
        seed=4, gamma=filt, value=value, primitive=[0, 1], precision=0
    )
    # Correct the retained cyclic determinant/index distinction without editing its owner.
    period = [1, 0, 1, 0, 0, 0]
    rows = [[period[(i + j) % 6] for j in range(6)] for i in range(6)]
    det = abs(int(flint.fmpz_mat(rows).det()))
    augmented = rows + [[1] * 6]
    index = 0
    for chosen in combinations(augmented, 6):
        index = gcd(index, abs(int(flint.fmpz_mat(chosen).det())))
    require(det == 4 and index == 2, 'cyclic determinant four; augmented index two')
    report['index_two'] = dict(cyclic_determinant=det, augmented_index=index)
    period = list(map(int, '1000010010110011111000110111010'))
    s = (period * 6)[:144] + [0] * 12
    target = list(map(int, '111100011011101010000100101100111110011001110000'))
    require(s[108:144] == target[:36], 'rank31 fixture overlap')
    s[108:156] = target
    rows = [s[i : i + 48] for i in range(97)]
    require(flint.fmpz_mat(rows).rank() == 31, 'rank31')
    require(
        all(row[6] == row[37] for row in rows) and target[6] != target[37],
        'target outside rational span, even with the constant row',
    )
    report['rank31'] = True
    correlations = []
    for order in (3, 4, 5):
        period = cyclic_word(order)
        m = len(period)
        rows = [[period[(i + j) % m] for j in range(m)] for i in range(m)]
        q = (m + 1) // 4
        require(
            all(
                sum(a * b for a, b in zip(rows[i], rows[j])) == q * (1 + (i == j))
                for i in range(m)
                for j in range(m)
            ),
            'cyclic correlation',
        )
        coefficients = [-row[0] for row in rows]
        require(
            all(
                sum(a * row[j] for a, row in zip(coefficients, rows)) + q * (j == 0)
                == -q
                for j in range(m)
            ),
            'charged nonmonic cyclic lift',
        )
        correlations.append(dict(m=m, target_multiplier=q))
    report['cyclic_correlations'] = correlations
    return report
