"""Exact audit of a proposed multiplication-automaton transfer.

The experiment evaluates the recurrence, not a numerical CA approximation.
"""

from fractions import Fraction
from .diagnostics import (
    affine,
    orbit,
    parity_word,
    realizer,
    schedule,
    valuation2,
    require,
)


def clock_defects(values, a=3, c=1):
    rows = []
    for k, (x, xn) in enumerate(zip(values, values[1:])):
        y, yn = ((a - 2) * x + c, (a - 2) * xn + c)
        defect = 2 * yn - a * y
        expected = 0 if x % 2 else c - (a - 1) * y
        require(defect == expected, "defect == expected")
        require((defect == 0) == (x % 2 == 1), "(defect == 0) == (x % 2 == 1)")
        if not x % 2:
            rows.append({"k": k, "x": str(x), "clock": str(y), "defect": str(defect)})
    return {
        "steps": len(values) - 1,
        "reset_count": len(rows),
        "first_reset": rows[0] if rows else None,
        "single_autonomous_multiplication_trace": not rows,
    }


def run():
    out = {}
    blocks = schedule(16)
    word = parity_word(blocks)
    seed = realizer(word)
    out["irregular_h1"] = clock_defects(orbit(seed, len(word)))
    out["actual_27"] = clock_defects(orbit(27, 70))
    out["controls"] = []
    for a, c, seed, count in [(3, -1, 5, 3), (5, 1, 1, 5), (5, 1, 7, 256)]:
        out["controls"].append(
            {
                "a": a,
                "c": c,
                "seed": seed,
                "clock_audit": clock_defects(orbit(seed, count, a, c), a, c),
            }
        )
    commutators = []
    for a, c in [(3, 1), (3, -1), (5, 1)]:
        for x in [Fraction(1), Fraction(27), Fraction(19, 7)]:
            even_after_odd = (a * x + c) / 4
            odd_after_even = (a * x + 2 * c) / 4
            difference = odd_after_even - even_after_odd
            require(
                difference == Fraction(c, 4) != 0, "difference == Fraction(c, 4) != 0"
            )
        commutators.append(
            {"a": a, "c": c, "f1_after_f0_minus_f0_after_f1": str(difference)}
        )
    out["global_multiplicative_conjugacy_test"] = commutators
    sensitivities = []
    for a, c in [(3, 1), (3, -1), (5, 1)]:
        N, m = (len(word), len(word) + 17)
        A, B, den = affine(word, a, c)
        seed = realizer(word, a, c)
        values = orbit(seed, N, a, c)
        shifted = orbit(seed + (1 << m), N, a, c)
        require(
            all((x % 2 == z % 2 for x, z in zip(values[:-1], shifted[:-1]))),
            "all((x % 2 == z % 2 for x, z in zip(values[:-1], shifted[:-1])))",
        )
        difference = shifted[-1] - values[-1]
        require(difference == A * (1 << m - N), "difference == A * (1 << m - N)")
        require(valuation2(difference) == m - N, "valuation2(difference) == m - N")
        sensitivities.append(
            {
                "a": a,
                "c": c,
                "N": N,
                "m": m,
                "output_difference_v2": valuation2(difference),
            }
        )
    out["one_sided_dyadic_cone_test"] = sensitivities
    limit_tests = []
    for r in [1, 2, 4, 8]:
        for h in [8, 16, 32]:
            i = 1 << 2 * max(h, r)
            d = 4 + (i + 1).bit_length() - 1 + i.bit_count() % 2
            dn = 4 + (i + 2).bit_length() - 1 + (i + 1).bit_count() % 2
            e = d // 2
            require(e >= r and dn >= h, "e >= r and dn >= h")
            observed = ([0] * e + [1] * dn)[e - r : e + h]
            require(observed == [0] * r + [1] * h, "observed == [0] * r + [1] * h")
            limit_tests.append(
                {
                    "r": r,
                    "lookahead": h,
                    "block_index": str(i),
                    "observed": "".join(map(str, observed)),
                }
            )
    out["infinitely_many_tail_limits_first_test"] = limit_tests
    return out
