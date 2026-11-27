"""Exact positive Padé certificates for a nonperiodic macro bank.

This is an elementary construction, not an imported Mahler theorem.
Original power exponents are never changed inside a certificate.
"""

from __future__ import annotations

import json
from fractions import Fraction
from math import gcd, log2, prod
from pathlib import Path

from .checking import require
from .filters import convolution, core, linear_solution
from .scalar import REPOSITORY, data, realise_word, val, zres


def thue(m):
    return tuple(j.bit_count() % 2 for j in range(m))


def pade_value(a, b, h):
    require(h > 0 and h & (h - 1) == 0, 'dyadic scale')
    factors = [a ** (2**j) - b ** (2**j) for j in range(h.bit_length() - 1)]
    D = prod(factors)
    R = (
        Fraction(a, a - b)
        - Fraction(D, a ** (h - 1)) * Fraction(a**h - 2 * b**h, a**h - b**h)
    ) / 2
    require(R > 0 and R.denominator % 2 == 1, 'positive dyadic-integral approximant')
    require(R.denominator <= (a - b) * a ** (h - 1) * (a**h - b**h), 'paid denominator')
    if h >= 2:
        require(
            R.denominator <= (a - b) * a ** (h - 1) * (a ** (h // 2) + b ** (h // 2)),
            'exact cancellation of the last product factor',
        )
    if 2 * b * b < a * a and h >= 2:
        require(R < Fraction(a, 2 * (a - b)), 'positive archimedean bound')
    return R


def exact_pade_order():
    rows = []
    for prime, u in ((3, '23'), (3, '223'), (3, '233'), (5, '23')):
        t, o, E = data(u, prime)
        a, b = prime**o, 2**t
        require(2 * b * b < a * a, 'range for positive approximant bound')
        for h in (2, 4, 8, 16, 32):
            m = 4 * h
            R = pade_value(a, b, h)
            P = sum(
                (Fraction(b, a) ** j for j, bit in enumerate(thue(m)) if bit),
                Fraction(0),
            )
            err = P - R
            require(
                err != 0 and val(err.numerator) - val(err.denominator) == 3 * t * h,
                'exact finite Padé valuation',
            )
            rows.append(
                dict(
                    prime=prime,
                    period=u,
                    t=t,
                    o=o,
                    h=h,
                    m=m,
                    exact_error_v2=3 * t * h,
                    numerator_bits=R.numerator.bit_length(),
                    denominator_bits=R.denominator.bit_length(),
                    source_margin_per_h=3 * t - 2 * o * log2(prime),
                    margin_after_exact_cancellation=3 * t - 1.5 * o * log2(prime),
                    denominator_bound=True,
                    positive_value=True,
                )
            )
    return rows


def actual_power_certificates():
    rows = []
    for u, v in (('23', '32'), ('223', '232'), ('233', '323')):
        t, o, Eu = data(u)
        tv, ov, Ev = data(v)
        require((t, o) == (tv, ov) and Eu > Ev, 'expanding common-slope alphabet')
        a, b = 3**o, 2**t
        Q, delta = a - b, Eu - Ev
        for h in (2, 4, 8):
            code = thue(4 * h)
            word = ''.join(u if bit else v for bit in code)
            N = realise_word(word)
            R = pade_value(a, b, h)
            Acoefficient = 7 * a * Q
            Aconstant = a * (22 * Ev - 7 * Q)
            M = 22 * Q * delta
            # c=a(Q*z0+Ev)/(Q*delta)=(Acoefficient*3^N+Aconstant)/M.
            # The positive integer numerator of c+R is retained symbolically.
            # It contains the ORIGINAL 3^N; only its valuation is evaluated.
            numerator_power_coefficient = Acoefficient * R.denominator
            numerator_constant = Aconstant * R.denominator + M * R.numerator
            bits = 3 * t * h + val(M) + 32
            mod = 2**bits
            residue = (
                numerator_power_coefficient * pow(3, N, mod) + numerator_constant
            ) % mod
            require(
                val(residue) == 3 * t * h + val(M),
                'actual source certificate valuation',
            )
            # Replay every real cut of this single root. No representative N
            # is selected again after the source has been constructed.
            precision = len(code) * t + 64
            z = zres(N, precision)
            for ch in word:
                d = int(ch)
                require(val(z) == d, 'Padé certificate literal departure')
                z = (3**d * z + 2**d) // 2 ** (d + 1)
                precision -= d + 1
                z %= 2**precision
                require(val(z) in (2, 3), 'Padé certificate literal endpoint')
            # A genuinely positive slope: exact integer comparison, no logs.
            require(2 ** (2 * t) > a, 'ternary Padé source-height margin')
            # The large realizers do NOT violate the finite-height bound.
            # Use a deliberately weak integer lower bound on its source side
            # instead of materializing 3^N.
            require(N > 3 * t * h, 'realizer comfortably pays its original source')
            joint = []
            if h == 8:
                for smaller in (2, 4, 8):
                    Rsmall = pade_value(a, b, smaller)
                    Csmall = Acoefficient * Rsmall.denominator
                    Bsmall = Aconstant * Rsmall.denominator + M * Rsmall.numerator
                    modulus = 2 ** (3 * t * smaller + val(M) + 32)
                    nsmall = (Csmall * pow(3, N, modulus) + Bsmall) % modulus
                    require(
                        val(nsmall) == 3 * t * smaller + val(M),
                        'several certificates at one unchanged original power',
                    )
                    joint.append(
                        dict(
                            h=smaller,
                            original_N=str(N),
                            exact_v2=val(nsmall),
                            actual_prefix_time=4 * smaller * t,
                        )
                    )
            rows.append(
                dict(
                    u=u,
                    v=v,
                    t=t,
                    o=o,
                    h=h,
                    m=len(code),
                    original_N=str(N),
                    time=len(code) * t,
                    source_coefficient=Acoefficient,
                    source_constant=Aconstant,
                    source_denominator=M,
                    numerator_power_coefficient=str(numerator_power_coefficient),
                    numerator_constant=str(numerator_constant),
                    exact_v2_positive_numerator=val(residue),
                    expected_v2=3 * t * h + val(M),
                    original_power_fixed=True,
                    every_cut_checked=True,
                    terminal_depth=val(z),
                    joint_scales=joint,
                )
            )
    return rows


def native_control_certificates():
    # Ordinary nonpowers pay their complete original positive source.
    folder = REPOSITORY / Path(
        'wiki/research/spine_potential/g2_prime_top_density_kill_l528/'
        'bounded_depth_returns/terminal_bank/evidence/assets'
    )
    rows = []
    a, Q, delta, Ev = 243, 115, 36, 136
    for name, code, R in (
        ('weak_fake', (0, 1), Fraction(128, 115)),
        ('strong_fake', (0,), Fraction(0)),
    ):
        obj = json.loads((folder / (name + '.json')).read_text())
        U = int(obj['U_hex'], 16)
        z, remainder = divmod(7 * (U - 1), 22)
        require(remainder == 0 and z > 0, 'nonpower ordinary source')
        actual = z
        for bit in code:
            for d in map(int, '23' if bit else '32'):
                require(val(actual) == d, 'nonpower certificate departure')
                actual = (3**d * actual + 2**d) // 2 ** (d + 1)
                require(val(actual) in (2, 3), 'nonpower certificate endpoint')
        A = a * (Q * z + Ev)
        M = Q * delta
        numerator = A * R.denominator + M * R.numerator
        require(numerator > 0, 'positive certificate numerator')
        q0 = 7 * len(code) - val(M)
        require(val(numerator) >= q0 + val(M), 'nonpower actual congruence')
        require(numerator >= 2 ** (q0 + val(M)), 'full-source integer-height payment')
        rows.append(
            dict(
                case=name,
                source_core_bits=core(U).bit_length(),
                actual_macro_code=list(code),
                approximant=str(R),
                numerator_bits=numerator.bit_length(),
                actual_numerator_v2=val(numerator),
                paid_original_root=True,
                thue_morse_length_7_certificate_available=False,
            )
        )
    # The two fixed power fixtures fail the longer Thue-Morse pattern
    # guard before the first scale h=2. They are not silently excluded.
    fixtures = [
        dict(
            N=122420,
            alphabet=['23', '32'],
            actual_macro_prefix='00',
            first_Thue_Morse_mismatch=1,
        ),
        dict(
            N=5334230,
            alphabet=['223', '232'],
            actual_macro_prefix='11',
            first_Thue_Morse_mismatch=0,
        ),
    ]
    # Literal quinary control, with the initial prefix transported rather
    # than replacing its root by a different source.
    z0 = 14743768
    Tp, Op, Ep = data('3322', 5)
    z = (5**Op * z0 + Ep) // 2**Tp
    t, o, Eu = data('23', 5)
    _, _, Ev5 = data('32', 5)
    a5, b5 = 5**o, 2**t
    Q5, delta5 = a5 - b5, Eu - Ev5
    c = Fraction(a5 * (Q5 * z + Ev5), Q5 * delta5)
    R = pade_value(a5, b5, 2)
    difference = c + R
    require(
        val(difference.numerator) - val(difference.denominator) == 0,
        'literal quinary code does not have Thue-Morse precision',
    )
    require((3**2 - 2**3) * 4 - 4 == 0, 'native signed cycle zero centre')
    return dict(
        nonpowers=rows,
        power_fixture_guards=fixtures,
        quinary=dict(
            original_root=z0,
            transported_prefix='3322',
            actual_next_macro='23',
            Thue_Morse_first_macro='32',
            obtained_v2=0,
            required_v2=42,
            improved_Thue_Morse_margin=3 * t - 1.5 * o * log2(5),
        ),
        signed=dict(z=4, word='2', centre_form=0, Thue_Morse_macro_guard=False),
    )


def positive_pade_search():
    # First test of the proposed generalization: short integer recurrences
    # with an anchored first coefficient and positive real evaluation.
    # Enumerate small coefficient vectors exactly; zero evaluation and
    # forced powers of X are reported separately, not given free precision.
    from itertools import product

    cases = (
        '01101001',
        '00110110',
        '0101101001101011',
        '1001011010110011',
        '1011001110100101',
        '000101100',
    )
    results = []
    a, b = 243, 128
    x = Fraction(b, a)
    for text in cases:
        f = list(map(int, text))
        for d in (4,) if text == '000101100' else (2, 3):
            k = 2 * d
            H = 4
            best = None
            short_count = positive_count = zero_count = 0
            for coefficients in product(range(-H, H + 1), repeat=d + 1):
                if not coefficients[0]:
                    continue
                if gcd(*coefficients) != 1 or coefficients[0] < 0:
                    continue
                conv = convolution(coefficients, f)
                if any(conv[j] for j in range(d + 1, k)):
                    continue
                B = sum((c * x**j for j, c in enumerate(coefficients)), Fraction(0))
                A = sum((conv[j] * x**j for j in range(d + 1)), Fraction(0))
                short_count += 1
                if not B:
                    zero_count += 1
                    continue
                R = A / B
                if R <= 0:
                    continue
                positive_count += 1
                # For an integer-coefficient B, the formal order k
                # loses v2(B(x)); it cannot just be counted as kt bits.
                q = k * 7 - (val(B.numerator) - val(B.denominator))
                height = max(abs(R.numerator), R.denominator)
                gain = q - log2(height)
                if best is None or gain > best['gain_bits']:
                    best = dict(
                        B=coefficients,
                        A=conv[: d + 1],
                        formal_order=k,
                        actual_lower_precision=q,
                        R=str(R),
                        height=height,
                        gain_bits=gain,
                    )
            results.append(
                dict(
                    code=text,
                    d=d,
                    k=k,
                    coefficient_bound=H,
                    short_solutions=short_count,
                    positive_solutions=positive_count,
                    zero_evaluations=zero_count,
                    best=best,
                )
            )
    return results


def selection_obstructions():
    from itertools import product

    x = Fraction(128, 243)
    rows = []
    for d in (2, 3, 4):
        k = 2 * d + 1
        found = None
        for code in product((0, 1), repeat=k):
            if not any(code):
                continue
            matrix = [[code[j - i] for i in range(1, d + 1)] for j in range(d + 1, k)]
            rhs = [-code[j] for j in range(d + 1, k)]
            solution = linear_solution(matrix, rhs, d)
            if solution is None:
                continue
            # Check uniqueness: the same square matrix must have a trivial
            # homogeneous kernel, using exact row rank by elimination.
            mat = [[Fraction(v) for v in row] for row in matrix]
            rank = 0
            for column in range(d):
                pivot = next((i for i in range(rank, d) if mat[i][column]), None)
                if pivot is None:
                    continue
                mat[rank], mat[pivot] = mat[pivot], mat[rank]
                c = mat[rank][column]
                mat[rank] = [v / c for v in mat[rank]]
                for i in range(rank + 1, d):
                    c = mat[i][column]
                    mat[i] = [v - c * w for v, w in zip(mat[i], mat[rank])]
                rank += 1
            if rank < d:
                continue
            B = [Fraction(1)] + solution
            coefficients = convolution(B, code)
            A = coefficients[: d + 1]
            Bx = sum((c * x**j for j, c in enumerate(B)), Fraction(0))
            Ax = sum((c * x**j for j, c in enumerate(A)), Fraction(0))
            if Bx and Ax / Bx < 0:
                found = dict(
                    code=''.join(map(str, code)),
                    d=d,
                    k=k,
                    A=[str(v) for v in A],
                    B=[str(v) for v in B],
                    value=str(Ax / Bx),
                    unique_anchored_pade=True,
                )
                word = ''.join('23' if bit else '32' for bit in code)
                found['ordinary_power_realizer_N'] = str(realise_word(word))
                break
        rows.append(dict(degree=d, first_negative_unique=found))
    # The exact anchored failure already found numerically: for 1001,
    # degree <=2 and order >=4 force B(0)=0, regardless of coefficient bound.
    extended = '1001011010110011'
    extended_word = ''.join('23' if bit == '1' else '32' for bit in extended)
    forced = dict(
        code='1001',
        degree=2,
        order=4,
        obstruction='coefficient of X^3 in B*F-A is B(0)',
        fails_for_every_coefficient_bound=True,
        ordinary_power_realizer_N=str(realise_word(extended_word)),
        actual_extended_code=extended,
        same_source_repair=dict(degree=3, order=6, A=[1, 0, -1, -3], B=[1, 0, -1, -4]),
    )
    # A general positive-cone lattice bound cannot be taken from ordinary
    # (signed) Dirichlet approximation. This is NOT a binary macro countermodel.
    cone = []
    for T in (8, 16, 32, 64):
        p, q = 2 ** (T - 1) - 1, 2 ** (T - 1) + 1
        require(q % 2 and (p + q) % (2**T) == 0, 'positive cone witness')
        require(gcd(p, q) == 1, 'primitive cone witness')
        cone.append(
            dict(
                T=T,
                residue=-1,
                minimum_positive_height=str(q),
                unrestricted_signed_height=1,
                binary_macro_history_claim=False,
            )
        )
    return dict(
        negative_unique=rows, anchored_failure=forced, positive_cone_counterexample=cone
    )
