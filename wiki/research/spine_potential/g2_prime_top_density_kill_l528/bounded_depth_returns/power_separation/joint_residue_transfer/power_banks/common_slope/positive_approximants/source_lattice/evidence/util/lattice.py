"""Exact norms, simultaneous lattices and positive primitive approximants. Large powers retain their original exponents."""

from fractions import Fraction as F
from itertools import product
from math import gcd

from .arithmetic import (
    data,
    fixtures_and_controls,
    least_source,
    replay,
    source_residue,
    vp,
)


def check(condition, message):
    if not condition:
        raise AssertionError(message)


ALPHABETS = (((2, 3), (3, 2)), ((2, 2, 3), (2, 3, 2)), ((2, 3, 3), (3, 2, 3)))


def constants(u, v):
    t, o, Eu = data(u)
    tv, ov, Ev = data(v)
    check((t, o) == (tv, ov), "same counts")
    a, b = (3**o, 2**t)
    Q, Delta = (a - b, Eu - Ev)
    delta, h = (vp(Delta), vp(Delta, 3))
    K = 22 * Ev - 7 * Q
    check(Delta == 2**delta * 3**h, "smooth alphabet difference")
    check(gcd(Q, 6 * Ev) == 1, "primitive negative direction")
    check(a * K % 3**h == 0, "constant is integral")
    return dict(
        t=t,
        o=o,
        Eu=Eu,
        Ev=Ev,
        a=a,
        b=b,
        Q=Q,
        Delta=Delta,
        delta=delta,
        h=h,
        K=K,
        Fden=22 * 2**delta,
        Kprime=a * K // 3**h,
    )


def scaled_A_mod(N, c, modulus):
    Fden, Q, Kprime = (c["Fden"], c["Q"], c["Kprime"])
    L = N + c["o"] - c["h"]
    numerator = 7 * Q * pow(3, L, Fden * modulus) + Kprime
    check(numerator % Fden == 0, "A integral at this original source")
    return numerator // Fden % modulus


def positive_pair(N, c, s):
    """Construct two positive primitive vectors, retaining U=3^(N+o-h).

    A and p are linear polynomials in that SAME U, with rational coefficients;
    integrality, positivity, lattice membership and determinant are checked
    exactly. Extra precision sigma is an auxiliary condition on -A/Q only;
    it is never reported as an extra actual future cut.
    """
    Q, Fden, Kprime = (c["Q"], c["Fden"], c["Kprime"])
    L = N + c["o"] - c["h"]
    sigma = s
    while Fden * 2**sigma <= 7 * Q * (14 * Q + 1):
        sigma += 1
    lower_exponent = min(L, sigma + 40)
    U_lower = 3**lower_exponent
    qtop = Fden * 2**sigma * U_lower // (7 * Q * U_lower + Kprime)
    if lower_exponent < L:
        check(
            Fden * 2**sigma < 7 * Q * (qtop + 2), "qtop within two of actual quotient"
        )
    qbase = 2**sigma * pow(3, L, Q) * pow(scaled_A_mod(N, c, Q), -1, Q) % Q
    q = qbase + Q * ((qtop - qbase) // Q)
    retreat = 0
    while gcd(q, 6) != 1:
        q -= Q
        retreat += 1
    check(retreat <= 3, "unit residues modulo six")
    check(q > 6 * Q, "both denominators positive")
    lead = Fden * 2**sigma - 7 * Q * q
    check(lead > 0, "positive leading coefficient")
    check(lead * U_lower > Kprime * q, "positive p for original U")
    top_lead = Fden * 2**sigma - 7 * Q * qtop
    check(top_lead * U_lower >= Kprime * qtop, "qtop below actual quotient")
    check(qtop - q < 4 * Q, "bounded backward adjustment")
    A = (F(7 * Q, Fden), F(Kprime, Fden))
    p = (F(lead, Fden * Q), F(-Kprime * q, Fden * Q))
    p2 = (p[0] + 6 * A[0], p[1] + 6 * A[1])
    q2 = q - 6 * Q
    for pv, qv in ((p, q), (p2, q2)):
        check(A[0] * qv + Q * pv[0] == 2**sigma, "power coefficient identity")
        check(A[1] * qv + Q * pv[1] == 0, "constant coefficient identity")
        check(gcd(qv, 6) == 1, "primitive pair has unit denominator")
        den = pv[0].denominator * pv[1].denominator
        num = int(pv[0] * den) * pow(3, L, den) + int(pv[1] * den)
        check(num % den == 0, "p integral at original U")
    det = (q * p2[0] - q2 * p[0], q * p2[1] - q2 * p[1])
    check(det == (6 * 2**sigma, 0), "determinant exactly 6*2^sigma U")
    check(-A[0] * q - Q * p[0] == -(2**sigma), "full lattice index")
    check(-A[1] * q - Q * p[1] == 0, "index constant vanishes")

    def p_mod(modulus, pv):
        den = pv[0].denominator * pv[1].denominator
        num = (int(pv[0] * den) * pow(3, L, den * modulus) + int(pv[1] * den)) % (
            den * modulus
        )
        check(num % den == 0, "modular p division")
        return num // den

    for pv, qv in ((p, q), (p2, q2)):
        check(
            (scaled_A_mod(N, c, 2**s) * qv + Q * p_mod(2**s, pv)) % 2**s == 0,
            "original dyadic condition",
        )
    R = 2 ** (sigma + c["delta"])
    for qv in (q, q2):
        check(
            vp(R * R + qv * qv) == vp(R * R - 17 * qv * qv) == 0,
            "norm precision fails on actual-source approximants too",
        )
    return dict(
        s=s,
        auxiliary_sigma=sigma,
        original_power_exponent=L,
        q=q,
        q2=q2,
        positive=True,
        primitive=True,
        determinant_factor_over_auxiliary_index=6,
        normalized_I_is_power_of_two=sigma + c["delta"],
        positive_and_indefinite_norm_v2=0,
        p_linear_in_original_U=p,
        p2_linear_in_original_U=p2,
    )


def original_source_tests():
    fixtures = ((122420, (0, 0)), (5334230, (1, 1)), (121428230, (1, 0)))
    rows = []
    for (u, v), (N, code) in zip(ALPHABETS, fixtures):
        c = constants(u, v)
        w = sum((u if digit else v for digit in code), ())
        precision = data(w)[0] + 40
        replay(source_residue(N, precision), w)
        cuts = []
        for m in range(1, len(code) + 1):
            s = c["t"] * m - c["delta"]
            modulus = 2**s
            x = c["b"] * pow(c["a"], -1, modulus) % modulus
            r = sum((code[j] * pow(x, j, modulus) for j in range(m))) % modulus
            check(
                (scaled_A_mod(N, c, modulus) + c["Q"] * r) % modulus == 0,
                "literal actual word retains source",
            )
            pair = positive_pair(N, c, s)
            cuts.append(pair)
        rows.append(
            dict(
                u="".join(map(str, u)),
                v="".join(map(str, v)),
                N=N,
                code="".join(map(str, code)),
                word="".join(map(str, w)),
                constants=c,
                actual_cuts=cuts,
            )
        )
    return rows


def small_exact_lattice_tests():
    cases, saturation = (0, [])
    for u, v in ALPHABETS:
        c = constants(u, v)
        N = least_source(u)
        U = 3 ** (N + c["o"] - c["h"])
        A, rem = divmod(7 * c["Q"] * U + c["Kprime"], c["Fden"])
        check(rem == 0 and gcd(A, c["Q"]) == 1, "primitive full integer source")
        for s in (
            c["t"] - c["delta"],
            U.bit_length() - 1,
            U.bit_length(),
            U.bit_length() + 1,
        ):
            pair = positive_pair(N, c, s)
            sigma = pair["auxiliary_sigma"]
            p = sum(
                (
                    F(coef) * power
                    for coef, power in zip(pair["p_linear_in_original_U"], (U, 1))
                )
            )
            p2 = sum(
                (
                    F(coef) * power
                    for coef, power in zip(pair["p2_linear_in_original_U"], (U, 1))
                )
            )
            check(p.denominator == p2.denominator == 1, "full p integrality")
            p, p2 = (int(p), int(p2))
            q, q2 = (pair["q"], pair["q2"])
            check(p >= 0 and p2 >= 0 and (q > 0) and (q2 > 0), "positive cone")
            check(gcd(p, q) == gcd(p2, q2) == 1, "primitive approximants")
            check(p < 7 * A and p2 < 13 * A, "explicit source-height bounds")
            D = 2**sigma * U
            check(
                A * q + c["Q"] * p == A * q2 + c["Q"] * p2 == D,
                "exact simultaneous equation",
            )
            check(q * p2 - q2 * p == 6 * D, "exact determinant")
            check(6 * D <= 2 * max(p, q) * max(p2, q2), "determinant height charge")
            cases += 1
            if s == U.bit_length():
                saturation.append(
                    dict(
                        u="".join(map(str, u)),
                        N=N,
                        source_U_bits=U.bit_length(),
                        s=s,
                        H1_bits=max(p, q).bit_length(),
                        H2_bits=max(p2, q2).bit_length(),
                        is_actual_cut=False,
                        interpretation="arithmetic saturation only; no long code supplied",
                    )
                )
    return dict(exact_integer_cases=cases, critical_height_checks=saturation)


def norm_and_polynomial_tests():
    fixed_norm, coupled_norm, polynomial = (0, 0, 0)
    for s, q, k, d in product(
        range(3, 18), range(1, 18, 2), (1, 3, 5), (1, 2, 3, 5, 8, 17)
    ):
        R = 2**s * k
        if vp(d) < 2 * s:
            check(vp(R * R + d * q * q) == vp(d), "fixed positive norm precision cap")
            check(vp(R * R - d * q * q) == vp(d), "fixed indefinite norm precision cap")
            fixed_norm += 2
        for j in (1, 2, 5):
            R2 = 2 ** (s + j) * 3
            check(vp(R * R + R2 * R2) == 2 * s, "coupled cuts lose deeper precision")
            check(
                vp(2 ** (2 * j) * R * R + R2 * R2) == 2 * (s + j) + 1,
                "balanced norm includes the coefficient price",
            )
            coupled_norm += 2
        for coeff in ((1, 2, 3), (2, 5, 7), (8, 1, 4), (16, 1, 2, 3), (3, 0, 1, 4, 1)):
            if s <= vp(coeff[0]):
                continue
            degree = len(coeff) - 1
            value = sum((a * R**i * q ** (degree - i) for i, a in enumerate(coeff)))
            check(
                vp(value) == vp(coeff[0]), "fixed homogeneous polynomial precision cap"
            )
            polynomial += 1
    return dict(
        fixed_norm_checks=fixed_norm,
        coupled_norm_checks=coupled_norm,
        fixed_polynomial_checks=polynomial,
        simple_counterexample=dict(
            R=8, q=1, positive_norm=65, indefinite_norm=47, input_v2=3, output_v2=0
        ),
        moving_coefficient_example=dict(
            s=12, R=4096, q=1, D=2**24, norm=2**25, norm_v2=25, coefficient_bits=25
        ),
    )


def periodic_normalization_tests():
    fixtures = fixtures_and_controls()
    rows = []
    for rec in fixtures["periodic"]:
        u = tuple(map(int, rec["period"]))
        n, C = (rec["n"], rec["C"])
        tp, op, Ep = data(u)
        Qp = 3**op - 2**tp
        endpoint = (C * 3 ** (op * n) - Ep) // Qp
        for fu, fv in ALPHABETS:
            c = constants(fu, fv)
            A0 = c["a"] * (c["Q"] * endpoint + c["Ev"])
            M = c["Q"] * c["Delta"]
            Kp = Qp * c["Ev"] - c["Q"] * Ep
            G = 3 ** (op * n + c["o"])
            for p, q in ((0, 1), (1, 1), (7, 3)):
                I = A0 * q + M * p
                J = c["a"] * Kp * q + Qp * M * p
                check(
                    Qp * I == c["Q"] * C * G * q + J, "periodic original power identity"
                )
                check((J % G == 0) == (I % G == 0), "periodic 3-power condition")
            if vp(A0) >= c["delta"]:
                Abar, Mbar = (A0 // 2 ** c["delta"], M // 2 ** c["delta"])
                L = op * n + c["o"]
                h = min(vp(Abar, 3), vp(Mbar, 3), L)
                for s in (1, 8, 16):
                    modulus = 2**s * 3**L
                    divisor = gcd(gcd(Abar, Mbar), modulus)
                    check(divisor == 3**h, "periodic index cancellation is charged")
                rows.append(
                    dict(
                        past=rec["period"],
                        n=n,
                        C=C,
                        future_alphabet="".join(map(str, fu))
                        + "/"
                        + "".join(map(str, fv)),
                        Kp=Kp,
                        h=h,
                        lattice_index="2^s*3^" + str(L - h),
                        actual_future=rec["future"],
                    )
                )
    return dict(periodic_lattices=rows, controls=fixtures)


def boundary_count_first_test():
    scale_count = 100
    roots = {0}
    incidences = [(0, b) for b in range(3, 3 + scale_count)]
    check(
        len(roots) == 1 and len(incidences) == scale_count,
        "unweighted count loses lifetimes",
    )
    check(9**5 < 2 * 8**5 and 9**6 > 2 * 8**6, "six-anchor band bound")
    return dict(
        is_ordinary_orbit_counterexample=False,
        boundary_labels=1,
        counted_scales=scale_count,
        incidences=len(incidences),
        interpretation="abstract count-only implication fails; actual lifetime input remains open",
        maximum_P5_anchors_per_dyadic_band=6,
    )
