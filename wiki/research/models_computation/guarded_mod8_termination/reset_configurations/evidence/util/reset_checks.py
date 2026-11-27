"""Exact finite tests for the C3 lift with a multi-letter reset."""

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
from group_words import compose, gen_group
from reader_checks import make_tail

IDENT = tuple(range(9))
DIGITS = (
    tuple(((i + 1) % 9 for i in range(9))),
    tuple((3 * (i // 3) + (0, 1, 0)[i % 3] for i in range(9))),
)
PROFILES = ((0, 1, 0), (0, 2, 0), (0, 1, 2))
BASE = ((1, 2, 0), (0, 1, 0))
PI = (Fraction(2, 5), Fraction(2, 5), Fraction(1, 5))


def canonical(a):
    return tuple(((x - 3 * (a[0] // 3)) % 9 for x in a))


def profile(a):
    require(len(set(a)) == 3, 'len(set(a)) == 3')
    return tuple(((a[i] // 3 - a[0] // 3) % 3 for i in range(3)))


def word_map(word):
    a = IDENT
    for bit in word:
        a = compose(a, DIGITS[int(bit)])
    return a


def solve(matrix, rhs):
    a = [[Fraction(x) for x in row + values] for row, values in zip(matrix, rhs)]
    n = len(matrix)
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]))
        a[j], a[pivot] = (a[pivot], a[j])
        v = a[j][j]
        a[j] = [x / v for x in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                v = a[i][j]
                a[i] = [x - v * y for x, y in zip(a[i], a[j])]
    return [row[n:] for row in a]


def monoid():
    elems, todo = ({IDENT}, deque([IDENT]))
    while todo:
        a = todo.popleft()
        for b in DIGITS:
            c = compose(a, b)
            if c not in elems:
                elems.add(c)
                todo.append(c)
    elems = [IDENT] + sorted(elems - {IDENT})
    ix = {x: i for i, x in enumerate(elems)}
    mul = np.array([[ix[compose(x, y)] for y in elems] for x in elems], dtype=np.uint8)
    require(len(elems) == 90, 'len(elems) == 90')
    require(
        Counter((len(set(x)) for x in elems)) == {3: 27, 6: 54, 9: 9},
        'Counter((len(set(x)) for x in elems)) == {3: 27, 6: 54, 9: 9}',
    )
    require(
        {profile(a) for a in elems if len(set(a)) == 3} == set(PROFILES),
        '{profile(a) for a in elems if len(set(a)) == 3} == set(PROFILES)',
    )
    for b, s in product(range(2), PROFILES):
        t = [(DIGITS[b][i] // 3 + s[DIGITS[b][i] % 3]) % 3 for i in range(3)]
        t = tuple(((x - t[0]) % 3 for x in t))
        require(
            PROFILES.index(t) == BASE[b][PROFILES.index(s)],
            'PROFILES.index(t) == BASE[b][PROFILES.index(s)]',
        )
    quotient = sorted({canonical(a) for a in elems})
    transient = [a for a in quotient if len(set(a)) > 3]
    ti = {a: i for i, a in enumerate(transient)}
    n = len(transient)
    matrix = [[Fraction(i == j) for j in range(n)] for i in range(n)]
    rhs = [[Fraction(0), Fraction(0), Fraction(0), Fraction(1)] for _ in range(n)]
    for i, a in enumerate(transient):
        for b in DIGITS:
            c = canonical(compose(a, b))
            if len(set(c)) == 3:
                rhs[i][PROFILES.index(profile(c))] += Fraction(1, 2)
            else:
                matrix[i][ti[c]] -= Fraction(1, 2)
    solutions = solve(matrix, rhs)
    initial = solutions[ti[IDENT]]
    require(tuple(initial[:3]) == PI, 'tuple(initial[:3]) == PI')
    gs, gi = gen_group([(1, 0, 2), (1, 2, 0)])
    states = list(product(range(6), range(3)))
    transitions = {
        (g, l): [
            (gi[compose(gs[g], p)], BASE[b][l])
            for b, p in enumerate(((1, 0, 2), (1, 2, 0)))
        ]
        for g, l in states
    }
    for start in states:
        seen, q = ({start}, deque([start]))
        while q:
            x = q.popleft()
            for y in transitions[x]:
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        require(len(seen) == 18, 'len(seen) == 18')
    returns = []
    reachable = {(0, 0)}
    for length in range(1, 30):
        reachable = {y for x in reachable for y in transitions[x]}
        if (0, 0) in reachable:
            returns.append(length)
    require(gcd(*returns) == 1, 'gcd(*returns) == 1')
    return (
        elems,
        ix,
        mul,
        dict(
            order=90,
            rank_counts={
                str(k): v for k, v in Counter((len(set(x)) for x in elems)).items()
            },
            reset_1001=word_map('1001'),
            twist_words={w: word_map(w) for w in ('10010', '01001')},
            profiles=PROFILES,
            backward_actions=BASE,
            transient_quotient_states=n,
            absorption_probabilities=list(map(str, initial[:3])),
            expected_reset_length=str(initial[3]),
            group_base_chain_states=18,
            return_lengths=returns,
        ),
    )


def prefix_scan(labels, mul):
    pref = labels.copy()
    step = 1
    while step < len(pref):
        nxt = pref.copy()
        nxt[step:] = mul[pref[:-step], pref[step:]]
        pref, step = (nxt, 2 * step)
    return pref


def kernel_checks(elems):

    def matrix(p):
        out = np.zeros((len(p), len(p)), dtype=np.int64)
        out[np.arange(len(p)), p] = 1
        return out

    def shift(q):
        return matrix(tuple(((r + q) % 3 for r in range(3))))

    columns = []
    for s in PROFILES:
        c = np.zeros((9, 3), dtype=np.int64)
        for r in range(9):
            c[r, (r // 3 + s[r % 3]) % 3] = 1
        columns.append(c)
    checked = 0
    for a in elems:
        if len(set(a)) != 3:
            continue
        c = PROFILES.index(profile(a))
        end_l, common_q = (a[0] % 3, a[0] // 3)
        reduced = matrix(a)[:, [3 * q + end_l for q in range(3)]]
        require(
            np.array_equal(reduced, columns[c] @ shift(common_q)),
            'np.array_equal(reduced, columns[c] @ shift(common_q))',
        )
        for q, l, b in product(range(3), range(3), range(2)):
            after_b = DIGITS[b][3 * q + l]
            end_q = a[after_b] // 3
            delta = int(b == 0 and l == 2)
            expected = columns[c] @ shift(-q - delta - PROFILES[c][BASE[b][l]])
            require(
                np.array_equal(reduced @ shift(-end_q), expected),
                'np.array_equal(reduced @ shift(-end_q), expected)',
            )
            checked += 1
    loops = []
    for l in range(3):
        word = '0' * (3 - l) + '1001' + '0' * (6 + l)
        a = word_map(word)
        require(
            all((a[3 * q + l] == 3 * q + l for q in range(3))),
            'all((a[3 * q + l] == 3 * q + l for q in range(3)))',
        )
        loops.append(word)
    from wall_words import wall_constants

    final_base = {}
    for K in (6, 8):
        _, _, _, b, D = wall_constants(K)
        carry, bits = (-b, [])
        for _ in range(160):
            digit = carry & 1
            bits.append(str(digit))
            carry = (carry - digit * D) // 2
        a = word_map(''.join(reversed(bits)))
        require(len(set(a)) == 3, 'len(set(a)) == 3')
        final_base[K] = a[0] % 3
    phi, psi = ((0, 1, 0), (1, 0, 1))
    inner = [
        sum((PI[l] for l in range(3) if (psi[l] - phi[l]) % 3 == k)) for k in range(3)
    ]
    overlap_squared = sum((x * x for x in inner)) - sum(
        (inner[i] * inner[j] for i in range(3) for j in range(i + 1, 3))
    )
    require(overlap_squared == Fraction(7, 25), 'overlap_squared == Fraction(7, 25)')
    return dict(
        reduced_kernel_identities=checked,
        internal_return_words=loops,
        actual_endpoint_base=final_base,
        reset_profile_overlap_squared='7/25',
        five_step_norm_squared_upper='80/81',
    )


def tail(K, elems, ix, mul):
    period = {6: 545746, 8: 13485010}[K]
    word, pre = make_tail(K, period)
    pref = prefix_scan(np.array([ix[d] for d in DIGITS], dtype=np.uint8)[word], mul)
    whole = elems[int(pref[-1])]
    require(len(set(whole)) == 3, 'len(set(whole)) == 3')
    start_l = whole[0] % 3
    require(whole[start_l] % 3 == start_l, 'whole[start_l] % 3 == start_l')
    phase_twist = whole[start_l] // 3
    maps = np.array(elems, dtype=np.uint8)
    before = np.empty(period, dtype=np.uint8)
    before[0], before[1:] = (start_l, maps[pref[:-1], start_l])
    q, lam = (before // 3, before % 3)
    del pref, maps, before
    column = np.empty(period, dtype=np.uint8)
    state = start_c = PROFILES.index(profile(whole))
    for i in range(period - 1, -1, -1):
        column[i] = state
        state = BASE[int(word[i])][state]
    require(state == start_c, 'state == start_c')
    rng = np.random.default_rng(100 + K)
    sample_positions = list(rng.integers(0, period, size=256)) + [0, period - 1]
    max_sample_wait = 0
    for i in sample_positions:
        a = IDENT
        wait = 0
        while len(set(a)) > 3:
            wait += 1
            a = compose(a, DIGITS[int(word[(int(i) + wait) % period])])
            require(wait < 10000, 'wait < 10000')
        max_sample_wait = max(max_sample_wait, wait)
        require(
            PROFILES.index(profile(a)) == int(column[i]),
            'PROFILES.index(profile(a)) == int(column[i])',
        )
    gs, gi = gen_group([(1, 0, 2), (1, 2, 0)])
    gm = np.array([[gi[compose(x, y)] for y in gs] for x in gs], dtype=np.uint8)
    gp = prefix_scan(np.array([gi[1, 0, 2], gi[1, 2, 0]], dtype=np.uint8)[word], gm)
    total_g = int(gp[-1])
    order, state = (1, total_g)
    while state:
        order, state = (order + 1, int(gm[state, total_g]))
    before_g = np.empty(period, dtype=np.uint8)
    before_g[0], before_g[1:] = (0, gp[:-1])
    del gp
    counts = np.zeros(324, dtype=np.int64)
    cycles = lcm(order, 3 // gcd(3, phase_twist))
    g0, q0 = (0, 0)
    for _ in range(cycles):
        code = (
            ((gm[g0, before_g].astype(np.int64) * 3 + (q0 + q) % 3) * 3 + lam) * 2
            + word
        ) * 3 + column
        counts += np.bincount(code, minlength=324)
        g0, q0 = (int(gm[g0, total_g]), (q0 + phase_twist) % 3)
    require(
        g0 == q0 == 0 and int(counts.sum()) == period * cycles,
        'g0 == q0 == 0 and int(counts.sum()) == period * cycles',
    )
    total = period * cycles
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
    rates = [PI[c // 6 % 3] * PI[c % 3] / 36 for c in range(324)]
    require(sum(rates) == 1, 'sum(rates) == 1')
    margins = [lo * a - m * Fraction(int(n), total) for a, n in zip(rates, counts)]
    require(min(margins) > 0, 'min(margins) > 0')
    worst = min(range(324), key=margins.__getitem__)
    return dict(
        K=K,
        period=period,
        preperiod=pre,
        phase_twist=phase_twist,
        ordinary_period_order=order,
        joint_period=total,
        initial_base=start_l,
        initial_column=start_c,
        positive_brackets=sum((x > 0 for x in margins)),
        worst_code=worst,
        worst_decoration=[
            list(gs[worst // 54]),
            worst // 18 % 3,
            worst // 6 % 3,
            worst // 3 % 2,
            worst % 3,
        ],
        worst_count=int(counts[worst]),
        worst_rate=str(rates[worst]),
        worst_lower_margin=str(margins[worst]),
        worst_upper_margin=str(
            hi * rates[worst] - m * Fraction(int(counts[worst]), total)
        ),
        direct_lookahead_checks=len(sample_positions),
        largest_sample_wait=max_sample_wait,
        counts=counts.tolist(),
    )
