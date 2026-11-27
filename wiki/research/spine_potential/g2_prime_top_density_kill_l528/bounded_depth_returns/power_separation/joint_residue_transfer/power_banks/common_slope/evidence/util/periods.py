"""Common-slope exceptional relations and charged period differences.

Author checks only. Formal code
vectors are labelled separately from actual ordinary-power orbit prefixes.
No large original power is materialized: literal tests keep its exponent
fixed and use enough modular precision for every departure and endpoint.
"""

from __future__ import annotations

import json
import math
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from pathlib import Path

from .bank_checks import ROOT, core, data, replay, v, zres
from .checking import need

OUT = {}
S = (2, 3, 5, 11, 23, 331)


def depth_word(code):
    return sum(((2, 3) if bit else (3, 2) for bit in code), ())


def prefix_suffix(u, w):
    left = 0
    while u[left] == w[left]:
        left += 1
    right = 0
    while u[-right - 1] == w[-right - 1]:
        right += 1
    return data(u[:left])[0], sum(u[len(u) - right :]) if right else 0


def fixed_alphabet():
    rows = []
    alphabets = [
        (f'code_{ell}', sorted({depth_word(c) for c in product((0, 1), repeat=ell)}))
        for ell in range(1, 5)
    ]
    alphabets += [
        (f'counts_{a}_{b}', sorted(set(permutations((2,) * a + (3,) * b))))
        for a, b in ((2, 1), (1, 2), (2, 2), (3, 2))
    ]
    for name, words in alphabets:
        t, o, _ = data(words[0])
        Q = 3**o - 2**t
        cs = {}
        for w in words:
            tt, oo, E = data(w)
            need(((tt, oo) == (t, o)), 'periods: (tt, oo) == (t, o)')
            c = 22 * E - 7 * Q
            need((9 * Q <= c <= 81 * Q), 'periods: 9 * Q <= c <= 81 * Q')
            need(
                (v(c) == 0 and 2 <= v(c, 3) <= o + 4),
                'periods: v(c) == 0 and 2 <= v(c, 3) <= o + 4',
            )
            cs[w] = c
        pairs = []
        for u, w in combinations(words, 2):
            delta = cs[u] - cs[w]
            p, s = prefix_suffix(u, w)
            need((v(delta) == p + 3), 'periods: v(delta) == p + 3')
            need((v(delta, 3) == s + 2), 'periods: v(delta, 3) == s + 2')
            need((3 <= v(delta) <= t - 4), 'periods: 3 <= v(delta) <= t - 4')
            need((2 <= v(delta, 3) <= o - 3), 'periods: 2 <= v(delta, 3) <= o - 3')
            pairs.append((v(delta), v(delta, 3)))
        rows.append(
            dict(
                alphabet=name,
                words=len(words),
                t=t,
                o=o,
                Q=Q,
                pairs_checked=len(pairs),
                max_centre_v3=max(v(x, 3) for x in cs.values()),
                max_difference_core=max(
                    core(cs[u] - cs[w]) for u, w in combinations(words, 2)
                ),
            )
        )
    OUT['equal_count_alphabets'] = rows


def interval_form_gain():
    # r=128/243 has order 10 modulo 11 and exact first lifting exponent 1.
    need(
        (pow(128, 10, 11) == pow(243, 10, 11)),
        'periods: pow(128, 10, 11) == pow(243, 10, 11)',
    )
    need((v(243**10 - 128**10, 11) == 1), 'periods: v(243 ** 10 - 128 ** 10, 11) == 1')
    need(
        (all(pow(128, j, 11) != pow(243, j, 11) for j in range(1, 10))),
        'periods: all((pow(128, j, 11) != pow(243, j, 11) for j in range(1, 10)))',
    )
    N = 20
    root_v = v(805 * 3**N + 2187, 11)
    need(root_v == 1, 'formal initial eleven-valuation is exactly one')
    rows = []
    for k in (4, 8, 16, 32, 64, 128):
        m = 2 * k
        # Formal alternating code, not asserted to be the future of Z_20.
        pulses = [91080 * 128 ** (2 * i) * 243 ** (m - 1 - 2 * i) for i in range(k)]
        source = 805 * 3 ** (N + 5 * m)
        initial = 2187 * 3 ** (5 * m)
        need(
            math.gcd(source, initial, *pulses) == 3**7,
            'formal primitive common divisor is exactly 3^7',
        )
        partial = [source + initial]
        for x in pulses:
            partial.append(partial[-1] + x)
        need(
            (all(v(x, 11) == 1 for x in pulses)),
            'periods: all((v(x, 11) == 1 for x in pulses))',
        )
        weights = []
        parents = []
        for j in range(1, k + 1):
            step = 1
            if j >= 5:
                step = 5
                while step * 11 <= j:
                    step *= 11
            parent = j - step
            gain = v(partial[j] - partial[parent], 11)
            expected = 1 if step == 1 else 2 + v(step // 5, 11)
            need((gain == expected), 'periods: gain == expected')
            parents.append(parent)
            weights.append(gain)
        extra = v(partial[0], 11) + sum(weights) - k
        formula = root_v
        period = 5
        while period <= k:
            formula += k + 1 - period
            period *= 11
        need((formula == extra), 'periods: formula == extra')
        # In the partial-sum basis each edge row has diagonal 1 and its
        # only other nonzero entry lies earlier; determinant is exactly 1.
        need(
            (all(parent < j for j, parent in enumerate(parents, 1))),
            'periods: all((parent < j for j, parent in enumerate(parents, 1)))',
        )
        rows.append(
            dict(
                k=k,
                m=m,
                formal_source_N=N,
                v11_original_coordinates=k,
                v11_new_forms=k + extra,
                extra_v11=extra,
                extra_bits=extra * math.log2(11),
                q2_of_formal_sum=v(partial[-1]),
                largest_form_coeff=1,
                determinant_abs=1,
                literal_future_claim=False,
            )
        )
    # Large k uses the proved valuation formula, not giant vectors or logs
    # of materialized 3^(N+10k). Integer comparison gives a rigorous witness.
    large = []
    for k in (1000, 10000, 100000, 1000000):
        J = root_v
        p = 5
        while p <= k:
            J += k + 1 - p
            p *= 11
        height_upper_bits = 10 + 2 * (N + 10 * k)  # 805<2^10 and 3<2^2
        # J log2(11)>3J; compare to .05 log2(H)+12k, without floats.
        strict_margin_twentieths = 60 * J - height_upper_bits - 240 * k
        large.append(
            dict(
                k=k,
                extra_v11=J,
                certified_margin_over_12k_plus_height_over_20=strict_margin_twentieths
                / 20,
                formula_only=True,
                literal_future_claim=False,
            )
        )
    need(strict_margin_twentieths > 0, 'integer lower bound for counterfamily margin')
    OUT['extra_place_interval_basis'] = rows
    OUT['linear_price_counterfamily_for_enlarged_form_class'] = large
    OUT['source_relation_height'] = dict(
        inequality='max_abs_relation_coefficient >= (805/3771)*3^N if source coefficient is nonzero',
        proof_scope='all formal MB code banks; no legality used',
        formal_N=N,
        verified_dominance=805 * 3**N > 3771,
    )


def period_filter(code, ell):
    m = len(code)
    p = sum(x * 128**j * 243 ** (m - 1 - j) for j, x in enumerate(code))
    Q = 243**ell - 128**ell
    defects = [j for j in range(ell, m) if code[j] != code[j - ell]]
    ds = [
        (code[j] if j < m else 0) - (code[j - ell] if ell <= j < m + ell else 0)
        for j in range(m + ell)
    ]
    rhs = sum(x * 128**j * 243 ** (m + ell - 1 - j) for j, x in enumerate(ds))
    need((Q * p == rhs), 'periods: Q * p == rhs')
    need((Q % 115 == 0), 'periods: Q % 115 == 0')
    # Multiplication followed by coefficientwise expansion has a genuine
    # common factor 115. Refund it once, including on the endpoint side.
    need((805 * Q // 115 == 7 * Q), 'periods: 805 * Q // 115 == 7 * Q')
    need((91080 // 115 == 792), 'periods: 91080 // 115 == 792')
    need(
        (sum(x != 0 for x in ds[:m]) <= ell + len(defects)),
        'periods: sum((x != 0 for x in ds[:m])) <= ell + len(defects)',
    )
    tail = sum(
        x * 128**j * 243 ** (m + ell - 1 - j) for j, x in enumerate(ds) if j >= m
    )
    need(
        ((792 * tail) % 2 ** (7 * m + 3) == 0),
        'periods: 792 * tail % 2 ** (7 * m + 3) == 0',
    )
    full = [tuple(code[i : i + ell]) for i in range(0, m - ell + 1, ell)]
    changes = sum(a != b for a, b in zip(full, full[1:]))
    need((changes <= len(defects)), 'periods: changes <= len(defects)')
    return dict(
        m=m,
        ell=ell,
        lag_defects=len(defects),
        full_macro_runs=1 + changes if full else 0,
        nonzero_filter_terms=sum(x != 0 for x in ds[:m]),
        Q=Q,
        guaranteed_common_factor_refund=115,
        source_coefficient_after_refund=7 * Q,
        source_core_fixed_S=core(7 * Q, S),
        source_core_old_S=core(7 * Q),
        tail_modulus_bits=7 * m + 3,
    )


def realize(code, ell):
    w = depth_word(code)
    guarded = w + (2,)
    t, o, E = data(guarded)
    xi = -E * pow(3**o, -1, 2**t) % 2**t
    target = (22 * xi + 7) * pow(7, -1, 2 ** (t + 1)) % 2 ** (t + 1)
    need((target % 8 == 1), 'periods: target % 8 == 1')
    j = 0
    for bit in range(t - 2):
        mod = 2 ** (bit + 4)
        if pow(9, j, mod) != target % mod:
            j += 2**bit
        need(
            (pow(9, j, mod) == target % mod), 'periods: pow(9, j, mod) == target % mod'
        )
    N0 = 2 * j
    period = 2 ** (t - 1)
    N = N0 + period * ((5 - N0) * pow(period, -1, 15) % 15)
    need(
        (N >= 20 and N % 30 == 20 and v(N) in (1, 2)),
        'periods: N >= 20 and N % 30 == 20 and (v(N) in (1, 2))',
    )
    precision = max(512, t + 32)
    start_precision = precision
    z = zres(N, precision)
    for d in w:
        need((v(z) == d), 'periods: v(z) == d')
        z = ((3**d * z + 2**d) >> (d + 1)) % 2 ** (precision - d - 1)
        precision -= d + 1
    need((v(z) in (2, 3)), 'periods: v(z) in (2, 3)')
    need((len(code) % ell == 0), 'periods: len(code) % ell == 0')
    blocks = [tuple(code[i : i + ell]) for i in range(0, len(code), ell)]
    macro_t, macro_o = 7 * ell, 5 * ell
    Q = 3**macro_o - 2**macro_t
    centres = [22 * data(depth_word(b))[2] - 7 * Q for b in blocks]
    totalT, totalO, totalE = data(w)
    bank = centres[0] * 3**totalO
    coefficients = [7 * Q, centres[0]]
    boundaries = []
    for i in range(1, len(blocks)):
        if centres[i] != centres[i - 1]:
            delta = centres[i] - centres[i - 1]
            bank += delta * 2 ** (macro_t * i) * 3 ** (totalO - macro_o * i)
            coefficients.append(delta)
            boundaries.append(i)
    need(
        (bank == Q * (22 * totalE - 7 * 3**totalO) + (7 * Q + centres[-1]) * 2**totalT),
        'periods: bank == Q * (22 * totalE - 7 * 3 ** totalO) + (7 * Q + centres[-1]) * 2 ** totalT',
    )
    mod = 2**start_precision
    bank_sum = (7 * Q * pow(3, N + totalO, mod) + bank) % mod
    lhs = 2**totalT * (Q * (22 * z + 7) + centres[-1]) % mod
    need((bank_sum == lhs), 'periods: bank_sum == lhs')
    # Check the digit filter directly at this same original exponent,
    # separately from the common-centre regrouping above.
    m = len(code)
    digits = [
        (code[j] if j < m else 0) - (code[j - ell] if ell <= j < m + ell else 0)
        for j in range(m + ell)
    ]
    pulse_polynomial = sum(
        bit * 128**j * 243 ** (m - 1 - j) for j, bit in enumerate(code)
    )
    mb_sum = (
        805 * pow(3, N + 5 * m, mod) + 2187 * 3 ** (5 * m) + 91080 * pulse_polynomial
    ) % mod
    endpoint = 115 * (22 * z + 7) + 2187
    need(mb_sum == 128**m * endpoint % mod, 'literal zero-baseline bank')
    filtered_sum = (
        7 * Q * pow(3, N + 5 * m, mod)
        + (2187 * Q // 115) * 3 ** (5 * m)
        + 792 * sum(d * 128**j * 243 ** (m + ell - 1 - j) for j, d in enumerate(digits))
    ) % mod
    need(
        filtered_sum == (Q // 115) * 128**m * endpoint % mod,
        'literal paid period-difference identity',
    )
    need(v(filtered_sum) == v(mb_sum), 'odd filter keeps complete dyadic precision')
    tail = 792 * sum(
        d * 128**j * 243 ** (m + ell - 1 - j) for j, d in enumerate(digits) if j >= m
    )
    need(
        tail % 2 ** (7 * m + 3) == 0,
        'refunded terminal filter terms have the claimed divisor',
    )
    need(
        (filtered_sum - tail) % 2 ** (7 * m) == 0,
        'moving the tail preserves the guaranteed precision',
    )
    row = period_filter(code, ell)
    row.update(
        code=''.join(map(str, code)),
        original_N=str(N),
        original_N_bits=N.bit_length(),
        T=totalT,
        source_coefficient=7 * Q,
        bank_coefficients=coefficients,
        total_coefficient_core_product=math.prod(core(c) for c in coefficients),
        q2=v(bank_sum),
        filtered_q2=v(filtered_sum),
        baseline_q2=v(mb_sum),
        terminal_depth=v(z),
        literal_guards=True,
        number_macro_switches=len(boundaries),
    )
    macro_runs = []
    for b in blocks:
        u = depth_word(b)
        if macro_runs and macro_runs[-1][0] == u:
            macro_runs[-1] = (u, macro_runs[-1][1] + 1)
        else:
            macro_runs.append((u, 1))
    row['two_log_targets'] = macro_targets(N, macro_runs)
    return row


def alpha_at(w, u):
    T, O, E = data(w)
    t, o, Eu = data(u)
    Q = 3**o - 2**t
    alpha = Fraction(7 * Q * 3**O - 22 * (Q * E + Eu * 2**T), 7 * Q * 3**O)
    need(
        (Fraction(-81, 7) <= alpha <= Fraction(-9, 7)),
        'periods: Fraction(-81, 7) <= alpha <= Fraction(-9, 7)',
    )
    need(
        (alpha.numerator % 2 and alpha.denominator % 2),
        'periods: alpha.numerator % 2 and alpha.denominator % 2',
    )
    H = max(abs(alpha.numerator), alpha.denominator)
    need((H <= 81 * Q * 3**O), 'periods: H <= 81 * Q * 3 ** O')
    need((Q < 3**o), 'periods: Q < 3 ** o')
    return alpha, H


def macro_targets(N, runs):
    w = ()
    rows = []
    total_time = sum(data(u)[0] * n for u, n in runs)
    precision = max(512, total_time + 48)
    for u, n in runs:
        T, O, E = data(w)
        t, o, Eu = data(u)
        alpha, H = alpha_at(w, u)
        need(
            (alpha_at(w + u * n, u)[0] == alpha),
            'periods: alpha_at(w + u * n, u)[0] == alpha',
        )
        mod = 2**precision
        difference = (
            pow(3, N, mod) - alpha.numerator * pow(alpha.denominator, -1, mod)
        ) % mod
        need((difference != 0), 'periods: difference != 0')
        q = v(difference)
        need((q >= T + t * n + 3), 'periods: q >= T + t * n + 3')
        # Exact multiplicative dependence is tested after rational reduction.
        ncore = core(abs(alpha.numerator), (3,))
        dcore = core(alpha.denominator, (3,))
        need(((ncore, dcore) != (1, 1)), 'periods: (ncore, dcore) != (1, 1)')
        # This conservative integer envelope is only a finite sanity check;
        # the theorem's analytic bound uses log(N+1), not N.bit_length().
        Bupper = 301 * (N.bit_length() + 10) ** 2
        need(
            (T + t * n + t + 5 <= Bupper * (T + t + 5)),
            'periods: T + t * n + t + 5 <= Bupper * (T + t + 5)',
        )
        rows.append(
            dict(
                period=''.join(map(str, u)),
                repetitions=n,
                prefix_time=T,
                period_time=t,
                target=str(alpha),
                reduced_height_bits=H.bit_length(),
                analytic_height_allowance=T + t + 5,
                exact_q2=q,
                required_q2=T + t * n + 3,
                source_N_unchanged=True,
            )
        )
        w += u * n
    return rows


def shortest_factorization(w, max_letters):
    """Exact dynamic programming, no claim that a chosen word is a future."""
    best = [None] * (len(w) + 1)
    best[0] = []
    for i in range(len(w)):
        if best[i] is None:
            continue
        for ell in range(1, min(max_letters, len(w) - i) + 1):
            u = tuple(w[i : i + ell])
            n = 1
            while (
                i + n * ell <= len(w) and tuple(w[i + (n - 1) * ell : i + n * ell]) == u
            ):
                j = i + n * ell
                candidate = best[i] + [(u, n)]
                if best[j] is None or len(candidate) < len(best[j]):
                    best[j] = candidate
                n += 1
    return best[-1]


def original_fixtures():
    fixtures = [(122420, '3232'), (5334230, '2232232'), (1215047510, '2223322223222')]
    out = []
    for N, ws in fixtures:
        w = tuple(map(int, ws))
        # Independently replay all guards at this original parameter.
        precision = 512
        z = zres(N, precision)
        for d in w:
            need((v(z) == d), 'periods: v(z) == d')
            z = ((3**d * z + 2**d) >> (d + 1)) % 2 ** (precision - d - 1)
            precision -= d + 1
        need((v(z) in (2, 3)), 'periods: v(z) in (2, 3)')
        factors = shortest_factorization(w, 3)
        out.append(
            dict(
                N=N,
                word=ws,
                max_period_letters=3,
                factorization=[(''.join(map(str, u)), n) for u, n in factors],
                targets=macro_targets(N, factors),
            )
        )
    OUT['original_power_macro_targets'] = out


def periodic_transport():
    # The only nonempty fixture in (23|32)* is the literal one-macro
    # continuation at this fixed past. The other futures are not recoded.
    u, n, C = (2, 2, 3), 149, 352
    t, o, E = data(u)
    Qp = 3**o - 2**t
    root, rem = divmod(C * 2 ** (n * t) - E, Qp)
    need((rem == 0), 'periods: rem == 0')
    endpoint, rem = divmod(C * 3 ** (n * o) - E, Qp)
    need(
        (rem == 0 and replay(root, u * n)[-1] == endpoint),
        'periods: rem == 0 and replay(root, u * n)[-1] == endpoint',
    )
    zend = replay(endpoint, (2, 3))[-1]
    need((v(zend) in (2, 3)), 'periods: v(zend) in (2, 3)')
    Bp = 7 * Qp - 22 * E
    source = 115 * 22 * C
    initial = 115 * Bp + 2187 * Qp
    pulse = 91080 * Qp
    lhs = Qp * 128 * (115 * (22 * zend + 7) + 2187)
    rhs = source * 3 ** (n * o + 5) + initial * 3**5 + pulse
    need((lhs == rhs), 'periods: lhs == rhs')
    # Expand the period difference, then divide its genuine common 115.
    # At lag one the source coefficient returns to its original value.
    filtered = (
        source * 3 ** (n * o + 5) + initial * 3**5 + 792 * Qp * 243 - 792 * Qp * 128
    )
    need((lhs == filtered), 'periods: lhs == filtered')
    OUT['periodic_lag_transport'] = dict(
        u='223',
        n=n,
        C=C,
        Qp=Qp,
        accepted_future='23',
        source_coefficient=source,
        initial_coefficient=initial,
        pulse_coefficient=pulse,
        filter_multiplier=115,
        guaranteed_common_factor_refund=115,
        new_source_core=core(source),
        filtered_pulse_coefficient=792 * Qp,
        fixed_parameters=True,
        scope='The other six retained fixtures are not promoted into this macro language.',
    )


def nonpower_controls():
    base = ROOT / Path(
        'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/terminal_bank/evidence/assets'
    )
    rows = []
    for name in ('weak_fake', 'strong_fake'):
        obj = json.loads((base / (name + '.json')).read_text())
        U = int(obj['U_hex'], 16)
        need((U > 1 and U != 3 ** v(U, 3)), 'periods: U > 1 and U != 3 ** v(U, 3)')
        z, rem = divmod(7 * (U - 1), 22)
        need((rem == 0), 'periods: rem == 0')
        w = tuple(map(int, obj['word'][:128]))
        cuts = replay(z, w)
        need((v(cuts[-1]) in (2, 3)), 'periods: v(cuts[-1]) in (2, 3)')
        runs = shortest_factorization(w, 3)
        prefix = ()
        qs = []
        for u, n in runs:
            T, O, E = data(prefix)
            t, o, Eu = data(u)
            Q = 3**o - 2**t
            alpha, H = alpha_at(prefix, u)
            y = cuts[len(prefix)]
            need(
                (U - alpha == Fraction(22 * 2**T * (Q * y + Eu), 7 * Q * 3**O)),
                'periods: U - alpha == Fraction(22 * 2 ** T * (Q * y + Eu), 7 * Q * 3 ** O)',
            )
            q = v(U * alpha.denominator - alpha.numerator)
            need((q >= T + t * n + 3), 'periods: q >= T + t * n + 3')
            qs.append(q)
            prefix += u * n
        rows.append(
            dict(
                control=name,
                literal_blocks=128,
                source_U_bits=U.bit_length(),
                source_v3=v(U, 3),
                source_core_bits=core(7 * U).bit_length(),
                macro_runs=len(runs),
                maximum_exact_q2=max(qs),
                fixed_original_source=True,
                power_specialization=False,
                missing_if_reused='log A_1 must charge h(U); b_1=1, not log A_1=log(3) with invented N',
            )
        )
    OUT['retained_nonpower_controls'] = rows


def lag_counts_and_fixtures():
    counts = []
    for m in range(3, 11):
        for ell in range(1, min(4, m)):
            observed = Counter()
            for code in product((0, 1), repeat=m):
                D = sum(code[j] != code[j - ell] for j in range(ell, m))
                observed[D] += 1
            for d, count in observed.items():
                need(
                    (count == 2**ell * math.comb(m - ell, d)),
                    'periods: count == 2 ** ell * math.comb(m - ell, d)',
                )
            counts.append(dict(m=m, ell=ell, total=sum(observed.values())))
    OUT['lag_defect_count_checks'] = counts
    codes = [
        ((0, 1) * 8, 2),
        ((0, 1) * 4 + (1, 1) * 4, 2),
        (tuple(i.bit_count() % 2 for i in range(16)), 4),
        (tuple(i.bit_count() % 2 for i in range(32)), 8),
    ]
    OUT['literal_power_lag_tests'] = [realize(c, ell) for c, ell in codes]
    rows = []
    for m in (32, 64, 128, 256):
        c = tuple(i.bit_count() % 2 for i in range(m))
        choices = [
            (sum(c[j] != c[j - ell] for j in range(ell, m)), ell)
            for ell in range(1, 17)
        ]
        D, ell = min(choices)
        rows.append(
            dict(
                length=m,
                min_defects_over_lags_1_to_16=D,
                attaining_lag=ell,
                formal_only=True,
            )
        )
    OUT['nonperiodic_coverage_test'] = rows


def controls():
    # Sign and multiplier affect centre values, not the cancellation algebra.
    need(
        (replay(4, (2,) * 24, sign=-1)[-1] == 4),
        'periods: replay(4, (2,) * 24, sign=-1)[-1] == 4',
    )
    qw = tuple(map(int, '332223'))
    need(
        (replay(14743768, qw, base=5)[-1] == 214550063188),
        'periods: replay(14743768, qw, base=5)[-1] == 214550063188',
    )
    # Transport the adjacent-permutation calculation to each control.
    rows = []
    for base, sign in ((3, 1), (3, -1), (5, 1)):
        e23 = data((2, 3), base, sign)[2]
        e32 = data((3, 2), base, sign)[2]
        need(
            (e23 - e32 == sign * 4 * base**2 * (base - 2)),
            'periods: e23 - e32 == sign * 4 * base ** 2 * (base - 2)',
        )
        rows.append(
            dict(
                base=base,
                sign=sign,
                commutator=e23 - e32,
                balanced_macro_Q=base**5 - 128,
            )
        )
    OUT['controls'] = rows
