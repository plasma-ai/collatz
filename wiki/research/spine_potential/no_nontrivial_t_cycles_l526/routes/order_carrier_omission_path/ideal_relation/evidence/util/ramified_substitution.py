"""Exact five-word controls for ramified substitution and two-cut repair.

Arithmetic is rational polynomial reduction and full multiplication matrices
in Q[T]/(T**K-2**A), retaining all K components. Both p=2 and p=3 are
checked. No large-word search or real-root numerical approximation is used.
The general tail, nonvanishing and height arguments are on the owner page.
"""

from __future__ import annotations

from math import gcd, lcm

from sympy import QQ, Matrix, Poly, Rational, symbols

from tools import Checker

T = symbols('T')


def _word_polynomial(word: tuple[int, ...]) -> Poly:
    """Use literal ordered prefixes, independently of the closed cofactor."""
    prefix = 0
    expression = 0
    for j, exponent in enumerate(word):
        expression += 2**prefix * T ** (len(word) - 1 - j)
        prefix += exponent
    return Poly(expression, T, domain=QQ)


def _integral(polynomial: Poly) -> bool:
    return all(coefficient.q == 1 for coefficient in polynomial.all_coeffs())


def _norm(polynomial: Poly, defining: Poly) -> Rational:
    """Determinant of multiplication on every power-basis coordinate."""
    K = defining.degree()
    columns = [(polynomial * Poly(T**j, T, domain=QQ)).rem(defining) for j in range(K)]
    return Matrix(K, K, lambda i, j: columns[j].nth(i)).det()


def _operation(polynomial: Poly, defining: Poly, p: int) -> Poly:
    """Reduce before substitution: the operation uses a canonical representative."""
    representative = polynomial.rem(defining)
    substitute = Poly(3 - (3 - T) ** p, T, domain=QQ)
    return (
        (representative**p).rem(defining)
        - representative.compose(substitute).rem(defining)
    ).mul_ground(QQ(1, p))


def check_ramified_substitution(checker: Checker) -> None:
    """Check original moduli, reduction errors, exact repairs and their costs."""
    cases = (
        ('noncoprime', (1, 1, 1, 2, 1, 4), (295, 745, 5, 59)),
        ('near trivial', (1,) + (2,) * 7, (26207, 30581, 1, 26207)),
        ('minus', (1, 1, 1, 2, 1, 1, 4), (-139, 2363, 139, 1)),
        ('trivial', (2,), (1, 1, 1, 1)),
        ('repetition', (2,) * 5, (781, 781, 781, 1)),
    )
    full_norm = cofactor = cut_equations = denominators = True
    integrality = transfer = error_identity = error_residue = True
    layer_criterion = correction_norm = pair_identity = pair_norm = True
    endomorphism_condition = coefficient_bounds = True
    residues: dict[tuple[str, int], int] = {}
    paired_norms: dict[tuple[str, int], Rational] = {}
    residual_norms: dict[tuple[str, int], Rational] = {}
    pair_zero: dict[tuple[str, int], bool] = {}
    count = 0
    for label, word, expected in cases:
        K, A = len(word), sum(word)
        Delta = 2**A - 3**K
        D = abs(Delta)
        S = Poly(T**K - 2**A, T, domain=QQ)
        h = Poly(3 - T, T, domain=QQ)
        H = (S - Poly(S.eval(3), T, domain=QQ)).exquo(-h)
        inverse_h = H.mul_ground(QQ(-1, Delta)).rem(S)
        beta = [_word_polynomial(word), _word_polynomial(word[1:] + word[:1])]
        rho = int(beta[0].eval(3))
        g, q = gcd(Delta, rho), D // gcd(Delta, rho)
        aa = [Rational(polynomial.eval(3), Delta) for polynomial in beta]
        gamma = [
            -(S.mul_ground(a) + polynomial).exquo(-h)
            for a, polynomial in zip(aa, beta, strict=True)
        ]
        checker.check(
            label + ': substitution retains original signed data',
            (Delta, rho, g, q) == expected,
        )
        full_norm &= _norm(h, S) == -Delta
        denominators &= all(
            lcm(*(int(c.q) for c in polynomial.all_coeffs())) == q
            for polynomial in gamma
        )
        cofactor &= all(
            polynomial == h * witness - S.mul_ground(a)
            for a, polynomial, witness in zip(aa, beta, gamma, strict=True)
        )
        cut_equations &= (
            beta[1].mul_ground(2 ** word[0]) == Poly(T, T, domain=QQ) * beta[0] - S
            and 2 ** word[0] * aa[1] == 3 * aa[0] + 1
            and gamma[1].mul_ground(2 ** word[0])
            == Poly(T, T, domain=QQ) * gamma[0] + S.mul_ground(aa[0])
        )
        conductor_quotient = inverse_h.mul_ground(Delta).rem(S)
        endomorphism_condition &= (
            _integral(conductor_quotient)
            and int(conductor_quotient.eval(3)) % D == (-K * 3 ** (K - 1)) % D
        )
        # Test h**2 membership by its actual rational preimage, not its residue alone.
        endomorphism_condition &= _integral(
            (conductor_quotient * inverse_h).rem(S)
        ) == (K % D == 0)
        for p in (2, 3):
            F = Poly(3 - (3 - T) ** p, T, domain=QQ)
            Cp = S.compose(F).rem(S).mul_ground(QQ(1, p))
            C_over_h = (Cp * inverse_h).rem(S)
            db = [_operation(polynomial, S, p) for polynomial in beta]
            dg = [_operation(polynomial, S, p) for polynomial in gamma]
            integrality &= _integral(Cp) and _integral(C_over_h)
            integrality &= all(_integral(polynomial) for polynomial in db)
            transfer &= int(db[0].eval(3)) % g == ((rho**p - rho) // p) % g == 0
            error_residue &= (
                int(C_over_h.eval(3)) % D == (K * 3 ** (K - 1) * pow(p, -1, D)) % D
            )
            error_identity &= all(
                (left - h**p * right - Cp.mul_ground(a)).rem(S).is_zero
                for a, left, right in zip(aa, db, dg, strict=True)
            )
            X = db[0].mul_ground(aa[1]) - db[1].mul_ground(aa[0])
            Z = dg[0].mul_ground(aa[1]) - dg[1].mul_ground(aa[0])
            pair_identity &= (X - h**p * Z).rem(S).is_zero
            norm_x, norm_z = _norm(X, S), _norm(Z, S)
            paired_norms[label, p] = norm_x
            residual_norms[label, p] = norm_z
            pair_zero[label, p] = Z.is_zero
            pair_norm &= norm_x == (-Delta) ** p * norm_z
            if q == 1:
                quotient = (db[0] * inverse_h).rem(S)
                residue = int(quotient.eval(3)) % g
                residues[label, p] = residue
                integrality &= all(
                    _integral(polynomial)
                    for polynomial in (*gamma, *dg, quotient, X, Z)
                )
                layer_criterion &= _integral((quotient * inverse_h).rem(S)) == (
                    int(aa[0]) * K % g == 0
                )
                layer_criterion &= (
                    residue == (int(aa[0]) * K * 3 ** (K - 1) * pow(p, -1, g)) % g
                )
                corrected = db[0] - Cp.mul_ground(aa[0])
                correction_norm &= _norm(corrected, S) == (-Delta) ** p * _norm(
                    dg[0], S
                )
            Lp = sum(abs(int(c)) for c in F.all_coeffs())
            coefficient_bounds &= Lp == {2: 13, 3: 61}[p]
            for polynomial in (*beta, *gamma):
                bound = 2 ** ((p - 1) * A) * Lp ** (K - 1)
                coefficient_bounds &= sum(
                    abs(c) for c in polynomial.compose(F).rem(S).all_coeffs()
                ) <= bound * sum(abs(c) for c in polynomial.all_coeffs())
            count += 1

    checker.check('all five words and both substitution degrees checked', count == 10)
    checker.check(
        'power-basis norms retain the complete carrier determinant', full_norm
    )
    checker.check(
        'signed cofactor identities and exact original denominators',
        cofactor and denominators,
    )
    checker.check('both ordered cut equations retain unit forcing', cut_equations)
    checker.check(
        'divided substitutions and repaired lifts are integral at q=1', integrality
    )
    checker.check('substitution transfer uses only the original gcd', transfer)
    checker.check(
        'defining-relation error identity and its first-layer residue',
        error_identity and error_residue,
    )
    checker.check(
        'second-layer test agrees with literal inverse multiplication', layer_criterion
    )
    checker.check(
        'endomorphism necessary condition agrees with h-square membership',
        endomorphism_condition,
    )
    checker.check(
        'single-cut correction has its exact full norm factor', correction_norm
    )
    checker.check(
        'two-cut cancellation identity and full norm factor',
        pair_identity and pair_norm,
    )
    checker.check(
        'explicit degree-dependent substitution coefficient bounds', coefficient_bounds
    )
    checker.check(
        'named quadratic and cubic residues guard the forcing sign',
        residues['minus', 2] == 62
        and residues['minus', 3] == 134
        and residues['repetition', 2] == 593
        and residues['repetition', 3] == 135,
    )
    checker.check(
        'paired integral minus control is nonzero with the retained exact norm',
        residual_norms['minus', 2]
        == 228003037867579304566917645682484286244625271415111680
        and paired_norms['minus', 2].q == 1
        and int(paired_norms['minus', 2]).bit_length() == 192
        and residual_norms['minus', 3] != 0,
    )
    checker.check(
        'two rational controls do not become integer norm certificates',
        all(
            paired_norms['noncoprime', p].q == 59**6
            and paired_norms['near trivial', p].q == 26207**8
            for p in (2, 3)
        ),
    )
    checker.check(
        'identical trivial cuts give zero paired elements, not just zero norms',
        all(pair_zero[label, p] for label in ('trivial', 'repetition') for p in (2, 3)),
    )
