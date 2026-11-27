"""Rational specialization checks; not verification of the published theorem."""

from fractions import Fraction
from itertools import product
from .core import need, affine, val, step
from .dense import lift_parameter, word_cylinder


def run_alpha(w, d):
    T, O, E = affine(w)
    c = 3**d - 2 ** (d + 1)
    h = 2**d
    alpha = 1 - Fraction(22 * (c * E + h * 2**T), 7 * c * 3**O)
    need(Fraction(-81, 7) <= alpha <= Fraction(-9, 7), "negative real interval")
    need(alpha.numerator % 2 and alpha.denominator % 2, "two-adic units")
    need(
        max(abs(alpha.numerator), alpha.denominator) <= 891 * 3**O,
        "height envelope before the next run",
    )
    return T, O, E, c, h, alpha


def independent(alpha):
    # A negative rational is dependent with 3 exactly when it is -3^j.
    p = abs(alpha.numerator)
    q = alpha.denominator
    while p % 3 == 0:
        p //= 3
    while q % 3 == 0:
        q //= 3
    return (p, q) != (1, 1)


def literal(a):
    k = 3 * a + 2
    z = 7 * (3**k - 1) // 22
    word = []
    rows = []
    while val(z, 2) in (2, 3):
        d = val(z, 2)
        T, O, E, c, h, alpha = run_alpha(word, d)
        need(
            Fraction(3**k) - alpha == Fraction(22 * 2**T * (c * z + h), 7 * c * 3**O),
            "exact two-log identity",
        )
        need(independent(alpha), "independence on an actual D anchor")
        nu = val((Fraction(3**k) - alpha).numerator, 2)
        need(nu == 1 + T + val(c * z + h, 2), "valuation identity")
        m = 0
        while val(z, 2) == d:
            y = step(z)
            if val(y, 2) not in (2, 3):
                rows.append(
                    {
                        "T": T,
                        "d": d,
                        "m": m,
                        "valuation": nu,
                        "height": max(abs(alpha.numerator), alpha.denominator),
                        "alpha": [alpha.numerator, alpha.denominator],
                    }
                )
                return rows
            z = y
            m += 1
            word.append(d)
        need(nu >= T + (d + 1) * m + 3, "terminal D precision of a whole run")
        rows.append(
            {
                "T": T,
                "d": d,
                "m": m,
                "valuation": nu,
                "height": max(abs(alpha.numerator), alpha.denominator),
                "alpha": [alpha.numerator, alpha.denominator],
            }
        )
    return rows


def run():
    algebra = 0
    modular = 0
    dependent_formal = []
    for length in range(9):
        for w in product((2, 3), repeat=length):
            T, O, E = affine(w)
            alpha2 = run_alpha(w, 2)[-1]
            alpha3 = run_alpha(w, 3)[-1]
            need(
                alpha2 - alpha3 == -Fraction(72 * 2**T, 7 * 3**O),
                "signed switch-target difference",
            )
            for d in (2, 3):
                T, O, E, c, h, alpha = run_alpha(w, d)
                need(
                    run_alpha(w + (d,), d)[-1] == alpha,
                    "the target is constant along one run",
                )
                algebra += 1
                if not independent(alpha):
                    dependent_formal.append({"w": w, "d": d, "alpha": str(alpha)})
                # Extend by a single block and an exact terminal-D depth.
                # The resulting parameter can be huge, so validate modularly.
                residue, M = word_cylinder(w + (d,), 2)
                a = lift_parameter(residue, M)
                k = 3 * a + 2
                need(independent(alpha), "cylinder-lift dependence exclusion")
                precision = T + d + 1 + 3
                mod = 1 << precision
                need(
                    (pow(3, k, mod) * alpha.denominator - alpha.numerator) % mod == 0,
                    "one complete run block has stated precision",
                )
                modular += 1
    literal_rows = []
    for a in (6, 156, 166, 796, 966, 1126, 3356, 40806, 42086, 85276):
        rows = literal(a)
        literal_rows.append({"a": a, "runs": rows})
    # Direct full-word target: the 3-denominator cannot cancel.
    direct = 0
    for length in range(1, 9):
        for w in product((2, 3), repeat=length):
            T, O, E = affine(w)
            alpha = 1 - Fraction(22 * E, 7 * 3**O)
            need(
                val(alpha.denominator, 3) == O, "full carry retains all ternary height"
            )
            need(alpha.denominator >= 3**O, "direct target height lower bound")
            need(
                max(abs(alpha.numerator), alpha.denominator) <= 81 * 3**O,
                "direct target height upper bound",
            )
            direct += 1
    # Exact rational certificates for the large-parameter three-run bridge.
    cutoff = 10**19
    need(3 * cutoff + 3 < 2**65, "logarithm scale at the cutoff")
    need(Fraction(7, 10) * 65 + 10 < 56, "log(2)<7/10 gives S<56")
    need(301 * 56**2 < 10**6, "B at the cutoff is below one million")
    need(8 * (10**6) ** 3 < 4 * cutoff, "three-run bound beats four times cutoff")

    # The required elementary log upper bounds follow from these finite
    # Taylor lower bounds for exp. log(2)>2/3 follows from the strict
    # midpoint lower bound on the integral of the convex function 1/x.
    def exp_lower(x, n):
        total = term = Fraction(1)
        for i in range(1, n + 1):
            term = term * x / i
            total += term
        return total

    need(exp_lower(Fraction(7, 10), 3) > 2, "log(2)<7/10")
    need(exp_lower(Fraction(10, 9), 5) > 3, "log(3)<10/9")
    need(
        Fraction(48) * Fraction(10, 9) / Fraction(2, 3) ** 4 < 300,
        "published two-log prefactor below 300",
    )
    need(Fraction(5, 2) ** 8 > 891, "log(891)<8 using exp(1)>5/2")
    # The minus-map constant-depth cycle makes the needed form vanish.
    need((3**2 - 2**3) * 4 - 2**2 == 0, "3x-1 nonvanishing control")
    result = {
        "algebra_inputs": algebra,
        "modular_lifts": modular,
        "direct_height_inputs": direct,
        "formal_dependent_inputs": dependent_formal,
        "literal_rows": literal_rows,
        "three_run_bridge_cutoff": cutoff,
        "rational_constant_certificates": True,
    }
    return result
