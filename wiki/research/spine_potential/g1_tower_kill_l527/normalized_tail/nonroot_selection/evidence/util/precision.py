"""Check L3350's full prefix precision in the word-first Pade family.

The source coefficients carry J_(n-1) bits beyond the conservative 2n
contact-only congruence. This is an interface test, not an all-order
size estimate. All numerical logarithms are diagnostics only.
"""

from support import check
import contextlib
import io
import json
import math
from fractions import Fraction as F

import sources as H
from scope_tests import Q


def word(blocks, count):
    result = []
    for d, g in blocks:
        result.extend([1] * d + [0] * g)
        if len(result) >= count:
            break
    return result[:count]


def run(name, w, a, eta, Y, orders):
    terms = Q.source_terms(w)
    for n in orders:
        with contextlib.redirect_stdout(io.StringIO()):
            r = Q.run_case(
                name,
                w,
                n,
                0,
                N=2 * n,
                a=a,
                eta=eta,
                Y=Y,
                reconstruct=False,
                full_degree=True,
                specialized=True,
                lam=F(0),
            )
        row = {
            "name": name,
            "n": n,
            "a": a,
            "eta": eta,
            "image_rank": r.get("image_rank"),
        }
        if r.get("image_rank") != 2:
            print(json.dumps(row), flush=True)
            continue
        J = sum(s < n for j, s in terms)
        E = 2 * n + J
        u, v = r["chosen_image"]
        precision = E + 128
        beta = Q.bank_residue(w, precision, a, eta)
        remainder = (u * beta + v) % (1 << precision)
        check(remainder % (1 << E) == 0, "remainder % (1 << E) == 0")
        exact = None if not remainder else H.v2(remainder)
        if Y is not None:
            check(beta == Y % (1 << precision), "beta == Y % (1 << precision)")
            value = u * Y + v
            check(value and value % (1 << E) == 0, "value and value % (1 << E) == 0")
            check(exact == H.v2(abs(value)), "exact == H.v2(abs(value))")
            check(
                1 << exact <= max(Y, 1) * (abs(u) + abs(v)),
                "1 << exact <= max(Y, 1) * (abs(u) + abs(v))",
            )
        row.update(
            J=J,
            E=E,
            exact_chosen_valuation=exact,
            old_margin=r["priced_margin"],
            full_margin=r["priced_margin"] + J,
            extra_exact=exact - E if exact is not None else None,
            normalized_mu_bits=r["normalized_mu_bits"],
            normalized_full_mu_bits=r["normalized_mu_bits"] - J,
            covolume_bits=r["metric_covolume_bits"],
            first_minimum_bits=r["first_minimum_bits"],
            first_image=r["first_image"],
            chosen_image=[u, v],
        )
        if Y is not None:
            row["full_margin_minus_logY"] = row["full_margin"] - math.log2(Y)
        print(json.dumps(row), flush=True)


def run_all():
    for a in (3, 5):
        run(
            "logdepth_random",
            word(H.random_blocks(7, 300, a), 2500),
            a,
            1,
            None,
            [16, 24, 32, 48],
        )
    run("balanced", word(H.balanced_blocks(3, 300), 2500), 3, 1, None, [16, 24, 32, 48])
    run("curve", Q.curve(2500), 3, 1, None, [16, 24, 32, 48])
    run("actual27", Q.word_integer(27, 1000), 3, 1, 28, [16, 24, 32])
    run("actual6171", Q.word_integer(6171, 1000), 3, 1, 6172, [16, 24, 32])
    run("actual5_7", Q.word_integer(7, 1000, 5, 1), 5, 1, 22, [16, 24, 32])
    run("signed17", Q.word_integer(17, 1000, 3, -1), 3, -1, 16, [16, 24, 32])
