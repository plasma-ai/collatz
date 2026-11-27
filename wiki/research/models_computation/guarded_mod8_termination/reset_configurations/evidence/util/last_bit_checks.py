"""Exact small countertests and the actual K6 / C3 two-bit bracket."""

from guards import require
from collections import Counter, deque
from fractions import Fraction
from itertools import product
from math import gcd, lcm
from pathlib import Path
import json
import sys
import numpy as np

ROOT = next(
    (
        p
        for p in Path(__file__).resolve().parents
        if (p / 'pyproject.toml').is_file() and (p / 'wiki').is_dir()
    )
)
UTIL = (
    ROOT
    / 'wiki/research/models_computation/guarded_mod8_termination/joint_configurations/evidence/util'
)
sys.path.insert(0, str(UTIL))
from reader_checks import make_tail
from group_words import compose, gen_group


def c3_bracket(K=6, modulus=3):
    period = {6: 545746, 8: 13485010}[K]
    word, pre = make_tail(K, period)
    gs, ix = gen_group([(1, 0, 2), (1, 2, 0)])
    mul = np.array([[ix[compose(x, y)] for y in gs] for x in gs], dtype=np.uint8)
    pref = np.array([ix[1, 0, 2], ix[1, 2, 0]], dtype=np.uint8)[word]
    shift = 1
    while shift < period:
        nxt = pref.copy()
        nxt[shift:] = mul[pref[:-shift], pref[shift:]]
        pref = nxt
        shift *= 2
    pi = int(pref[-1])
    order, g = (1, pi)
    while g:
        order += 1
        g = int(mul[g, pi])
    groups = np.empty_like(pref)
    groups[0], groups[1:] = (0, pref[:-1])
    previous = np.roll(word, 1)
    increment = previous * word
    phase_sums = np.cumsum(increment, dtype=np.int64) % modulus
    twist = int(phase_sums[-1])
    phases = np.empty_like(phase_sums)
    phases[0], phases[1:] = (0, phase_sums[:-1])
    cycles = lcm(order, modulus // gcd(modulus, twist))
    alphabet = 6 * modulus * 2 * 4
    counts = np.zeros(alphabet, dtype=np.int64)
    two = 2 * word + np.roll(word, -1)
    g, q = (0, 0)
    for _ in range(cycles):
        codes = (
            (mul[g, groups].astype(np.int64) * modulus + (q + phases) % modulus) * 2
            + previous
        ) * 4 + two
        counts += np.bincount(codes, minlength=alphabet)
        g, q = (int(mul[g, pi]), (q + twist) % modulus)
    require(g == q == 0, 'g == q == 0')
    total = period * cycles
    require(int(counts.sum()) == total, 'int(counts.sum()) == total')
    lo, hi, odd_count, m = (
        (Fraction(5151, 250), Fraction(5152, 250), 13, 20)
        if K == 6
        else (Fraction(26944, 1000), Fraction(26945, 1000), 17, 26)
    )
    require(
        3 ** (odd_count * lo.denominator) > 2**lo.numerator,
        '3 ** (odd_count * lo.denominator) > 2 ** lo.numerator',
    )
    require(
        3 ** (odd_count * hi.denominator) < 2**hi.numerator,
        '3 ** (odd_count * hi.denominator) < 2 ** hi.numerator',
    )
    worst = int(counts.argmax())
    w, code = (worst % 4, worst // 4)
    prev, code = (code % 2, code // 2)
    phase, group = (code % modulus, code // modulus)
    require(
        lo / alphabet - m * Fraction(int(counts.max()), total) > 0,
        'lo / alphabet - m * Fraction(int(counts.max()), total) > 0',
    )
    return dict(
        K=K,
        modulus=modulus,
        preperiod=pre,
        period=period,
        group_period_order=order,
        phase_twist=twist,
        joint_period=total,
        alphabet=alphabet,
        minimum=int(counts.min()),
        maximum=int(counts.max()),
        argmax=[list(gs[group]), phase, prev, [w // 2, w % 2]],
        bracket_lower=str(lo / alphabet - m * Fraction(int(counts.max()), total)),
        bracket_upper=str(hi / alphabet - m * Fraction(int(counts.max()), total)),
        counts=counts.tolist(),
    )


def first_reset():
    ident = (0, 1, 2)
    gens = ((1, 2, 0), (0, 0, 0))
    monoid, todo = ({ident}, deque([ident]))
    while todo:
        a = todo.popleft()
        for b in gens:
            c = compose(a, b)
            if c not in monoid:
                monoid.add(c)
                todo.append(c)
    minimal = sorted((a for a in monoid if len(set(a)) == 1))
    require(
        len(monoid) == 6 and len(minimal) == 3, 'len(monoid) == 6 and len(minimal) == 3'
    )
    require(
        all((compose(a, a) == a for a in minimal)),
        'all((compose(a, a) == a for a in minimal))',
    )
    accepted = []
    for n in range(1, 11):
        total = 0
        for bits in product((0, 1), repeat=n):
            q = 0
            for b in bits:
                q = gens[b][q]
            total += q == 0
        accepted.append([n, total, 2**n])
    return dict(
        monoid=sorted(monoid),
        minimal_ideal=minimal,
        group_order=1,
        fair_input_endpoint_counts=accepted,
        stationary=['4/7', '2/7', '1/7'],
    )


def window3():
    states = list(product((0, 1), repeat=2))
    H = np.zeros((4, 4), dtype=np.int64)
    for i, (a, b) in enumerate(states):
        for c in (0, 1):
            H[i, states.index((b, c))] = (-1) ** (a * b * c)
    H2 = H @ H
    gram = H2.T @ H2
    require(
        np.array_equal(
            gram, np.array([[4, 4, 2, 2], [4, 4, 2, 2], [2, 2, 4, 0], [2, 2, 0, 4]])
        ),
        'np.array_equal(gram, np.array([[4, 4, 2, 2], [4, 4, 2, 2], [2, 2, 4, 0], [2, 2, 0, 4]]))',
    )
    x = np.array([2, 2, 1, 1], dtype=np.int64)
    rayleigh = Fraction(int(x @ gram @ x), int(x @ x))
    return dict(
        matrix=H.tolist(),
        two_step_gram=gram.tolist(),
        rayleigh=str(rayleigh),
        singular_norm=float(np.linalg.norm(H2, 2)),
        proposed_norm=float(4 * np.cos(np.pi / 8)),
    )


def repaired_loops():
    gens = ((1, 0, 2), (1, 2, 0))

    def reading(word, start_last=0):
        g, q, last = ((0, 1, 2), 0, start_last)
        for b in word:
            g, q, last = (compose(g, gens[b]), (q + last * b) % 3, b)
        return (g, q, last)

    old = (0, 0, 1, 1, 1) * 2
    new = (0, 0, 1, 1, 1) * 3
    require(
        reading(old, 1) == ((0, 1, 2), 1, 1), 'reading(old, 1) == ((0, 1, 2), 1, 1)'
    )
    require(
        reading(new, 1) == ((0, 1, 2), 0, 1), 'reading(new, 1) == ((0, 1, 2), 0, 1)'
    )
    return dict(
        old_word=''.join(map(str, old)),
        old_phase=1,
        repaired_word=''.join(map(str, new)),
        repaired_phase=0,
    )


def nonlocal_c3():
    ident = tuple(range(9))
    gens = (
        tuple(((i + 1) % 9 for i in range(9))),
        tuple((3 * (i // 3) for i in range(9))),
    )
    monoid, todo = ({ident}, deque([ident]))
    while todo:
        a = todo.popleft()
        for b in gens:
            c = compose(a, b)
            if c not in monoid:
                monoid.add(c)
                todo.append(c)
    minrank = min((len(set(a)) for a in monoid))
    ideal = sorted((a for a in monoid if len(set(a)) == minrank))
    e = np.zeros((9, 9), dtype=np.int64)
    e[np.arange(9), gens[1]] = 1
    C, R = (e[:, [0, 3, 6]], e[[0, 3, 6], :])
    require(
        np.array_equal(R @ C, np.eye(3, dtype=np.int64)),
        'np.array_equal(R @ C, np.eye(3, dtype=np.int64))',
    )
    triples = set()
    for a in ideal:
        mat = np.zeros((9, 9), dtype=np.int64)
        mat[np.arange(9), a] = 1
        g = R @ mat @ C
        require(
            np.array_equal(g @ g.T, np.eye(3, dtype=np.int64)),
            'np.array_equal(g @ g.T, np.eye(3, dtype=np.int64))',
        )
        col, row = (mat @ C @ g.T, g.T @ R @ mat)
        require(
            np.array_equal(col @ g @ row, mat), 'np.array_equal(col @ g @ row, mat)'
        )
        require(
            np.array_equal(R @ col, np.eye(3, dtype=np.int64)),
            'np.array_equal(R @ col, np.eye(3, dtype=np.int64))',
        )
        require(
            np.array_equal(row @ C, np.eye(3, dtype=np.int64)),
            'np.array_equal(row @ C, np.eye(3, dtype=np.int64))',
        )
        triples.add((tuple(col.flat), tuple(g.flat), tuple(row.flat)))
    require(len(triples) == len(ideal), 'len(triples) == len(ideal)')
    return dict(
        monoid_order=len(monoid),
        minimal_rank=minrank,
        ideal_size=len(ideal),
        column_types=len({x[0] for x in triples}),
        group_order=len({x[1] for x in triples}),
        row_types=len({x[2] for x in triples}),
        generators=gens,
    )


def reset_tail():
    word, _ = make_tail(6, 545746)
    last_one = int(np.flatnonzero(word)[-1])
    q0 = (len(word) - 1 - last_one) % 3
    q = q0
    counts = [0] * 6
    for b in word:
        counts[2 * q + int(b)] += 1
        q = (q + 1) % 3 if b == 0 else 0
    require(q == q0, 'q == q0')
    pi = [Fraction(4, 7), Fraction(2, 7), Fraction(1, 7)]
    lower = Fraction(5151, 250)
    margins = [
        lower * pi[q] / 2 - 20 * Fraction(counts[2 * q + b], len(word))
        for q in range(3)
        for b in (0, 1)
    ]
    require(min(margins) > 0, 'min(margins) > 0')
    return dict(
        counts=counts,
        top_rates=[str(p / 2) for p in pi],
        margins=[str(m) for m in margins],
        minimum_margin=str(min(margins)),
    )


def nonlocal_tail(K=6):
    word, _ = make_tail(K, {6: 545746, 8: 13485010}[K])
    period = len(word)
    gs, ix = gen_group([(1, 0, 2), (1, 2, 0)])
    mul = np.array([[ix[compose(x, y)] for y in gs] for x in gs], dtype=np.uint8)
    pref = np.array([ix[1, 0, 2], ix[1, 2, 0]], dtype=np.uint8)[word]
    step = 1
    while step < period:
        nxt = pref.copy()
        nxt[step:] = mul[pref[:-step], pref[step:]]
        pref, step = (nxt, step * 2)
    pi_g = int(pref[-1])
    order, g = (1, pi_g)
    while g:
        order, g = (order + 1, int(mul[g, pi_g]))
    group = np.empty_like(pref)
    group[0], group[1:] = (0, pref[:-1])
    ones = np.flatnonzero(word)
    lam0 = (period - 1 - int(ones[-1])) % 3
    q, lam = (0, lam0)
    before_q = np.empty(period, dtype=np.uint8)
    before_lam = np.empty(period, dtype=np.uint8)
    for i, bit in enumerate(word):
        before_q[i], before_lam[i] = (q, lam)
        if bit:
            lam = 0
        else:
            q, lam = ((q + (lam == 2)) % 3, (lam + 1) % 3)
    require(lam == lam0, 'lam == lam0')
    twist = q
    nextone = np.r_[ones, ones[0] + period][
        np.searchsorted(ones, np.arange(period), side='right')
    ]
    runs = (nextone - np.arange(period) - 1) % 3
    counts = np.zeros(108, dtype=np.int64)
    macro = np.zeros(324, dtype=np.int64)
    cycles = lcm(order, 3 // gcd(3, twist))
    g, q = (0, 0)
    for _ in range(cycles):
        code = (
            (mul[g, group].astype(np.int64) * 3 + (before_q + q) % 3) * 3 + before_lam
        ) * 2 + word
        counts += np.bincount(code, minlength=108)
        macro += np.bincount(code * 3 + runs, minlength=324)
        g, q = (int(mul[g, pi_g]), (q + twist) % 3)
    total = cycles * period
    require(
        g == q == 0 and int(counts.sum()) == int(macro.sum()) == total,
        'g == q == 0 and int(counts.sum()) == int(macro.sum()) == total',
    )
    pi = [Fraction(4, 7), Fraction(2, 7), Fraction(1, 7)]
    rates = [Fraction(2, 7), Fraction(1, 7), Fraction(1, 14)]
    lo, hi, k, m = (
        (Fraction(5151, 250), Fraction(5152, 250), 13, 20)
        if K == 6
        else (Fraction(26944, 1000), Fraction(26945, 1000), 17, 26)
    )
    require(
        3 ** (k * lo.denominator) > 2**lo.numerator,
        '3 ** (k * lo.denominator) > 2 ** lo.numerator',
    )
    require(
        3 ** (k * hi.denominator) < 2**hi.numerator,
        '3 ** (k * hi.denominator) < 2 ** hi.numerator',
    )
    one_margins = [
        lo * pi[c // 2 % 3] / 36 - m * Fraction(int(n), total)
        for c, n in enumerate(counts)
    ]
    macro_margins = [
        lo * pi[c // 6 % 3] / 18 * rates[c % 3] - m * Fraction(int(n), total)
        for c, n in enumerate(macro)
    ]
    worst = min(range(324), key=macro_margins.__getitem__)
    top = pi[worst // 6 % 3] / 18 * rates[worst % 3]
    require(min(one_margins) > 0, 'min(one_margins) > 0')
    if K == 6:
        require(
            hi * top - m * Fraction(int(macro[worst]), total) < 0,
            'hi * top - m * Fraction(int(macro[worst]), total) < 0',
        )
    else:
        require(min(macro_margins) > 0, 'min(macro_margins) > 0')
    return dict(
        K=K,
        period=period,
        joint_period=total,
        phase_twist=twist,
        single_bit_minimum_margin=str(min(one_margins)),
        macro_minimum_margin=str(macro_margins[worst]),
        macro_worst_code=worst,
        macro_worst_count=int(macro[worst]),
        macro_worst_top=str(top),
        macro_worst_upper_margin=str(hi * top - m * Fraction(int(macro[worst]), total)),
        macro_worst_decoration=[
            list(gs[worst // 54]),
            worst // 18 % 3,
            worst // 6 % 3,
            worst // 3 % 2,
            worst % 3,
        ],
        counts=counts.tolist(),
        macro_counts=macro.tolist(),
    )


def nonlocal_identities():

    def perm(p):
        ans = np.zeros((len(p), len(p)), dtype=np.int64)
        ans[np.arange(len(p)), p] = 1
        return ans

    gs, _ = gen_group([(1, 0, 2), (1, 2, 0)])
    ordinary = [(1, 0, 2), (1, 2, 0)]
    reset = [
        tuple(((i + 1) % 9 for i in range(9))),
        tuple((3 * (i // 3) for i in range(9))),
    ]
    digits = [np.kron(perm(g), perm(a)) for g, a in zip(ordinary, reset)]
    reduced_cols = [9 * p + 3 * q for p in range(3) for q in range(3)]
    reset_maps = [
        (np.linalg.matrix_power(digits[0], r) @ digits[1])[:, reduced_cols]
        for r in range(12)
    ]
    comparisons = 0
    for g, q, lam, b in product(gs, range(3), range(3), range(2)):
        values = []
        for r in range(12):
            gg, qq = (g, 3 * q + lam)
            for bit in [b] + [0] * r + [1]:
                gg, qq = (compose(gg, ordinary[bit]), reset[bit][qq])
            require(qq % 3 == 0, 'qq % 3 == 0')
            end = np.kron(perm(gg), perm(tuple(((i + qq // 3) % 3 for i in range(3)))))
            values.append(reset_maps[r] @ end.T)
            if r >= 3:
                require(
                    np.array_equal(values[r], values[r - 3]),
                    'np.array_equal(values[r], values[r - 3])',
                )
                comparisons += 1
    pi = [Fraction(4, 7), Fraction(2, 7), Fraction(1, 7)]
    p = [pi[2], pi[0], pi[1]]
    Q = [
        [((p[i] if i == j else 0) - p[i] * p[j]) / 4 / pi[i] for j in range(3)]
        for i in range(3)
    ]
    trace = sum((Q[i][i] for i in range(3)))
    pairs = sum(
        (
            Q[i][i] * Q[j][j] - Q[i][j] * Q[j][i]
            for i in range(3)
            for j in range(i + 1, 3)
        )
    )
    require(
        trace == Fraction(5, 8) and pairs == Fraction(1, 16),
        'trace == Fraction(5, 8) and pairs == Fraction(1, 16)',
    )
    require(all((sum(row) == 0 for row in Q)), 'all((sum(row) == 0 for row in Q))')
    polynomial_at_bound = (
        Fraction(15, 16) ** 2 - Fraction(1091, 784) * Fraction(15, 16) + Fraction(7, 16)
    )
    require(
        polynomial_at_bound == Fraction(37, 3136),
        'polynomial_at_bound == Fraction(37, 3136)',
    )
    rng = np.random.default_rng(123)
    zeta = np.exp(2j * np.pi / 3)
    weights = np.repeat(np.sqrt(np.array([float(x) for x in pi])), 2)
    E = np.kron(
        np.outer(
            np.sqrt([4 / 7, 2 / 7, 1 / 7]) * np.array([1, zeta, zeta]),
            (np.sqrt([4 / 7, 2 / 7, 1 / 7]) * np.array([1, zeta, zeta])).conjugate(),
        ),
        np.eye(2),
    )
    F = np.kron(
        np.outer(np.sqrt([4 / 7, 2 / 7, 1 / 7]), np.sqrt([4 / 7, 2 / 7, 1 / 7])),
        np.eye(2),
    )
    worst = 0.0
    for _ in range(100):
        steps = []
        for _ in range(2):
            u, v = [
                np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))[0]
                for _ in range(2)
            ]
            zero = np.zeros((2, 2), dtype=complex)
            T = np.block([[v, u, zero], [v, zero, u], [v + zeta * u, zero, zero]])
            A = weights[:, None] * T / weights[None, :] / 2
            require(
                np.linalg.eigvalsh((7 * np.eye(6) + E) / 8 - A.conj().T @ A).min()
                > -1e-10,
                'np.linalg.eigvalsh((7 * np.eye(6) + E) / 8 - A.conj().T @ A).min() > -1e-10',
            )
            require(
                np.linalg.eigvalsh((np.eye(6) + F) / 2 - A @ A.conj().T).min() > -1e-10,
                'np.linalg.eigvalsh((np.eye(6) + F) / 2 - A @ A.conj().T).min() > -1e-10',
            )
            steps.append(A)
        bound = np.linalg.norm(steps[0] @ steps[1], 2)
        require(bound < np.sqrt(15) / 4 + 1e-10, 'bound < np.sqrt(15) / 4 + 1e-10')
        worst = max(worst, float(bound))
    return dict(
        exact_kernel_period_checks=comparisons,
        loss_nonzero_characteristic=['1', '-5/8', '1/16'],
        exact_polynomial_at_15_over_16=str(polynomial_at_bound),
        numerical_trials=100,
        largest_sample_two_step_norm=worst,
    )
