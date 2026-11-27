"""Fully paid recurrence filters at fixed original sources."""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import product
from math import gcd, lcm, log2, prod
from pathlib import Path

from .checking import require
from .scalar import REPOSITORY, data, realise_word, val

S = (2, 3, 5, 11, 23, 331)


def core(x, places=S):
    x = abs(x)
    require(x != 0, 'nonzero coefficient core')
    for p in places:
        while x % p == 0:
            x //= p
    return x


def convolution(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def linear_solution(matrix, rhs, variables):
    rows = [[Fraction(x) for x in row] + [Fraction(v)] for row, v in zip(matrix, rhs)]
    pivots = []
    r = 0
    for c in range(variables):
        pivot = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        q = rows[r][c]
        rows[r] = [x / q for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                q = rows[i][c]
                rows[i] = [x - q * y for x, y in zip(rows[i], rows[r])]
        pivots.append(c)
        r += 1
    if any(not any(row[:variables]) and row[-1] for row in rows):
        return None
    out = [Fraction(0)] * variables
    for i, c in enumerate(pivots):
        out[c] = rows[i][-1]
    return out


def recurrence_filter(code):
    """Least order d for annihilation at d <= j < m, choosing free vars 0."""
    m = len(code)
    for d in range(m + 1):
        matrix = [[code[j - i] for i in range(1, d + 1)] for j in range(d, m)]
        rhs = [-code[j] for j in range(d, m)]
        solution = linear_solution(matrix, rhs, d)
        if solution is not None:
            fs = [Fraction(1)] + solution
            denominator = lcm(*(x.denominator for x in fs))
            a = [int(x * denominator) for x in fs]
            divisor = gcd(*a)
            a = [x // divisor for x in a]
            ds = convolution(a, code)
            require(all(x == 0 for x in ds[d:m]), 'recurrence annihilation')
            return d, a
    raise RuntimeError('finite word recurrence exists')


def filter_data(code, coefficients, t=7, o=5, pulse=91080):
    m = len(code)
    d = len(coefficients) - 1
    a, b = 3**o, 2**t
    C = sum(x * b**i * a ** (d - i) for i, x in enumerate(coefficients))
    require(C != 0, 'filter must retain the original source')
    ds = convolution(coefficients, code)
    P = sum(x * b**j * a ** (m - 1 - j) for j, x in enumerate(code))
    expanded = sum(x * b**j * a ** (m + d - 1 - j) for j, x in enumerate(ds))
    require(C * P == expanded, 'exact polynomial multiplication')
    content = gcd(*ds) if any(ds) else 0
    common = gcd(abs(C), abs(pulse * content))
    interior = [x for x in ds[:m] if x]
    # For the standard binary macro equation, source and initial
    # coefficients both contain C. No charge for this is silently omitted.
    coefficients_paid = [805 * C // common, 2187 * C // common]
    coefficients_paid += [pulse * x // common for x in interior]
    price = prod(core(x) for x in coefficients_paid)
    a_norm = sum(abs(x) * Fraction(b, a) ** i for i, x in enumerate(coefficients))
    value = abs(Fraction(C, a**d))
    inflation = a_norm / value
    return dict(
        order=d,
        polynomial=coefficients,
        multiplier=C,
        multiplier_v2=val(C),
        multiplier_core=core(C),
        common_coefficient_refund=common,
        interior_coordinates=len(interior),
        interior_coefficients=ds[:m],
        coefficient_core_bits=log2(price),
        charged_12_price=12 * len(interior) + log2(price),
        archimedean_inflation=str(inflation),
        tail=[(j, x) for j, x in enumerate(ds) if j >= m and x],
    )


def finite_filter_tests():
    counts = {}
    witnesses = []
    for m in range(1, 10):
        distribution = {}
        worst = None
        for code in product((0, 1), repeat=m):
            d, a = recurrence_filter(code)
            row = filter_data(code, a)
            distribution[d] = distribution.get(d, 0) + 1
            if (
                worst is None
                or row['coefficient_core_bits'] > worst[1]['coefficient_core_bits']
            ):
                worst = (code, row)
        counts[m] = distribution
        if m in (6, 8, 9):
            witnesses.append(dict(code=''.join(map(str, worst[0])), **worst[1]))
    named = []
    for code in (
        '00110110',
        '01101001',
        '0101101001101011',
        '01101001100101101001011001101001',
        '01' * 16,
        '0' * 16,
    ):
        bits = tuple(map(int, code))
        d, a = recurrence_filter(bits)
        named.append(dict(code=code, m=len(code), **filter_data(bits, a)))
    return dict(
        all_binary_words_through_9=counts, worst_core_witnesses=witnesses, named=named
    )


def dyadic_filter_audit():
    rows = []
    for u, v in (('23', '32'), ('223', '232'), ('233', '323')):
        t, o, E = data(u)
        _, _, Ev = data(v)
        a, b = 3**o, 2**t
        Q = a - b
        original_source = 7 * Q
        initial = 22 * Ev - 7 * Q
        pulse = 22 * Q * (E - Ev)
        for r in (1, 2, 3, 4, 5, 6, 7, 8):
            m = 2**r
            factors = [a ** (2**j) - b ** (2**j) for j in range(r)]
            C = prod(factors)
            # This is the SOURCE multiplier charge alone, with all S
            # factors removed, before any initial or pulse coefficients.
            K = core(C)
            refund = gcd(original_source * C, initial * C, pulse)
            paid_source_core = core(original_source * C // refund)
            require(
                paid_source_core >= K, 'full original coefficient and actual refund'
            )
            rows.append(
                dict(
                    period=u,
                    t=t,
                    o=o,
                    r=r,
                    m=m,
                    multiplier_bits=C.bit_length(),
                    source_core_bits=log2(K),
                    time=t * m,
                    source_core_alone_exceeds_precision=K > 2 ** (t * m),
                    full_coefficient_refund=refund,
                    paid_source_core_bits=log2(paid_source_core),
                    all_prime_factors_charged_outside_S=True,
                )
            )
    return rows


def unit_multiplier_repair():
    rows = []
    # Unlike the dyadic product, (1-X)^r evaluates to 115^r, an
    # S-unit. The convolution coefficients and residual arity still count.
    for text in ('01101001', '0101101001101011', '01101001100101101001011001101001'):
        code = tuple(map(int, text))
        poly = [1]
        for r in range(1, 9):
            poly = convolution(poly, [1, -1])
            row = filter_data(code, poly)
            require(
                row['multiplier'] == 115**r and row['multiplier_core'] == 1,
                'unit multiplier repair',
            )
            rows.append(
                dict(
                    code=text,
                    r=r,
                    interior_coordinates=row['interior_coordinates'],
                    coefficient_core_bits=row['coefficient_core_bits'],
                    charged_12_price=row['charged_12_price'],
                )
            )
    return rows


def fixed_original_tests():
    # For each row U denotes one unchanged integer. A source is represented
    # as z0=(A0*U+B0)/D. A true 3-power is evaluated only modulo the
    # displayed modulus, without replacing its original exponent.
    cases = [
        dict(
            name='Z_122420',
            kind='power',
            exponent=122420,
            A0=7,
            B0=-7,
            D=22,
            prefix='',
            u='23',
            v='32',
            code=(0, 0),
        ),
        dict(
            name='Z_5334230',
            kind='power',
            exponent=5334230,
            A0=7,
            B0=-7,
            D=22,
            prefix='',
            u='223',
            v='232',
            code=(1, 1),
        ),
    ]
    # A fixed ordinary power realizes the genuinely mixed recurrence test.
    for text in ('00110110', '01101001'):
        w = ''.join('23' if x == '1' else '32' for x in text)
        N = realise_word(w)
        cases.append(
            dict(
                name='mixed_' + text,
                kind='power',
                exponent=N,
                A0=7,
                B0=-7,
                D=22,
                prefix='',
                u='23',
                v='32',
                code=tuple(map(int, text)),
            )
        )
    # All seven fixed periodic endpoints retain their own n,C. Only the
    # (223,149,352) endpoint has a complete macro of the selected alphabet.
    periodic = [
        ('23', 58, 68, ''),
        ('23', 59, 76, ''),
        ('223', 151, 268, '33'),
        ('223', 149, 352, '23'),
        ('223', 213, 940, '3'),
        ('233', 33, 2512, ''),
        ('233', 37, 2044, ''),
    ]
    guards = []
    for past, n, original_C, future in periodic:
        t, o, E = data(past)
        Q = 3**o - 2**t
        z, remainder = divmod(original_C * 3 ** (o * n) - E, Q)
        require(remainder == 0 and z > 0 and val(z) in (2, 3), 'periodic endpoint')
        x = z
        for ch in future:
            d = int(ch)
            require(val(x) == d, 'periodic departure')
            x = (3**d * x + 2**d) // 2 ** (d + 1)
            require(val(x) in (2, 3), 'periodic accepted cut')
        d = val(x)
        after = (3**d * x + 2**d) // 2 ** (d + 1)
        require(val(after) not in (2, 3), 'literal first-boundary guard')
        guards.append(
            dict(
                past=past,
                n=n,
                C=original_C,
                t=t,
                o=o,
                future=future,
                first_failing_departure=d,
                first_failure_depth=val(after),
            )
        )
        if future == '23':
            cases.append(
                dict(
                    name=f'{past}:{n}:{original_C}',
                    kind='power',
                    exponent=o * n,
                    A0=original_C,
                    B0=-E,
                    D=Q,
                    prefix='',
                    u='23',
                    v='32',
                    code=(1,),
                )
            )
    # Native nonpowers: use a complete alternating pair at its first
    # occurrence, retaining every preceding block in the coefficients.
    folder = REPOSITORY / Path(
        'wiki/research/spine_potential/g2_prime_top_density_kill_l528/'
        'bounded_depth_returns/terminal_bank/evidence/assets'
    )
    for name in ('weak_fake', 'strong_fake'):
        obj = json.loads((folder / (name + '.json')).read_text())
        U = int(obj['U_hex'], 16)
        word = ''.join(map(str, obj['word'][:128]))
        i = next(j for j in range(len(word) - 1) if word[j] != word[j + 1])
        code = []
        j = i
        while j + 1 < len(word) and word[j] != word[j + 1]:
            code.append(int(word[j : j + 2] == '23'))
            j += 2
        cases.append(
            dict(
                name=name,
                kind='nonpower',
                integer=U,
                A0=7,
                B0=-7,
                D=22,
                prefix=word[:i],
                u='23',
                v='32',
                code=tuple(code),
            )
        )
    results = []
    for case in cases:
        code = case['code']
        d, coeffs = recurrence_filter(code)
        if d == 0:
            coeffs = [1, -1]
            d = 1  # Also exercise an actual nontrivial filter for zeros.
        u, v = case['u'], case['v']
        t, o, Eu = data(u)
        tv, ov, Ev = data(v)
        require((t, o) == (tv, ov), 'equal slope alphabet')
        Q = 3**o - 2**t
        Tp, Op, Ep = data(case['prefix'])
        A0, B0, D = case['A0'], case['B0'], case['D']
        Dp = D * 2**Tp
        source = Q * 3**Op * A0
        initial = Q * (3**Op * B0 + D * Ep) + Dp * Ev
        pulse = Dp * Q * (Eu - Ev)
        a, b = 3**o, 2**t
        m = len(code)
        C = sum(c * b**i * a ** (d - i) for i, c in enumerate(coeffs))
        require(C != 0, 'retained fixed source')
        ds = convolution(coeffs, code)
        total_time = Tp + t * m
        precision = total_time + 256
        modulus = D * 2**precision
        Umod = (
            pow(3, case['exponent'], modulus)
            if case['kind'] == 'power'
            else case['integer'] % modulus
        )
        numerator = (A0 * Umod + B0) % modulus
        require(numerator % D == 0, 'ordinary root denominator')
        z = numerator // D
        remaining = precision
        word = case['prefix'] + ''.join(u if bit else v for bit in code)
        for ch in word:
            departure = int(ch)
            require(val(z) == departure, 'fixed-source literal departure')
            z = (3**departure * z + 2**departure) // 2 ** (departure + 1)
            remaining -= departure + 1
            z %= 2**remaining
            require(val(z) in (2, 3), 'fixed-source literal endpoint')
        mod = 2**192
        Umod = (
            pow(3, case['exponent'], mod)
            if case['kind'] == 'power'
            else case['integer'] % mod
        )
        P = sum(bit * b**j * a ** (m - 1 - j) for j, bit in enumerate(code))
        old_sum = (source * Umod * a**m + initial * a**m + pulse * P) % mod
        new_sum = (
            source * C * Umod * a**m
            + initial * C * a**m
            + pulse * sum(x * b**j * a ** (m + d - 1 - j) for j, x in enumerate(ds))
        ) % mod
        lhs = C * b**m * Dp * (Q * z + Ev) % mod
        require(new_sum == C * old_sum % mod == lhs, 'filtered cut identity')
        q_old, q_new = val(old_sum), val(new_sum)
        require(q_old is not None and q_new == q_old + val(C), 'paid dyadic valuation')
        require(q_new - val(source * C) == q_old - val(source), 'no second precision')
        row = dict(
            case=case['name'],
            original_kind=case['kind'],
            original_exponent=str(case.get('exponent', 'not a power')),
            prefix=case['prefix'],
            code=list(code),
            u=u,
            v=v,
            t=t,
            o=o,
            polynomial=coeffs,
            multiplier=C,
            source_coefficient=source * C,
            initial_coefficient=initial * C,
            pulse_coefficient=pulse,
            old_q=q_old,
            new_q=q_new,
            extra_useful_precision=0,
            terminal_depth=val(z),
            all_actual_guards=True,
        )
        if case['kind'] == 'nonpower':
            row['original_core_bits'] = core(case['integer']).bit_length()
        results.append(row)
    # Native signed control: positive cycle, exactly zero centre form.
    require((3**2 - 2**3) * 4 - 4 == 0, 'signed positive cycle has zero form')
    # Literal quinary prefix. Its final 23 is a real macro, with all
    # prefix coefficients retained. The basic multiplication identity
    # holds and supplies no sign-sensitive exclusion.
    z0 = 14743768
    prefix = '3322'
    Tp, Op, Ep = data(prefix, 5)
    t, o, Eu = data('23', 5)
    _, _, Ev = data('32', 5)
    Q = 5**o - 2**t
    Dp = 2**Tp
    source = Q * 5**Op
    initial = Q * Ep + Dp * Ev
    pulse = Dp * Q * (Eu - Ev)
    a, b = 5**o, 2**t
    C = a - b
    x = z0
    for ch in '332223':
        d = int(ch)
        require(val(x) == d and x % 3 == 1, 'quinary actual departure')
        x = (5**d * x + 2**d) // 2 ** (d + 1)
        require(val(x) in (2, 3) and x % 3 == 1, 'quinary actual endpoint')
    require(
        C * b * Dp * (Q * x + Ev) == C * (source * z0 * a + initial * a + pulse),
        'quinary filtered identity',
    )
    return dict(
        actual_filters=results,
        literal_periodic_boundaries=guards,
        signed_zero_centre=True,
        quinary=dict(
            endpoint=x,
            t=t,
            o=o,
            Q=Q,
            commutator=Eu - Ev,
            filter_source_core=core(C),
            nonpower_root=z0,
        ),
    )
