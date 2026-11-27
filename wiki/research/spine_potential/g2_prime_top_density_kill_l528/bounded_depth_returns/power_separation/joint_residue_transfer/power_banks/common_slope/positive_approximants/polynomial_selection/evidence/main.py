"""Finite exact checks for paid polynomial selection and persistent boundaries.

Run from the repository root with uv run --no-sync python at this path.
Full deterministic mode, normally under one minute; no quick subset.
Uses integer/Fraction arithmetic and python-flint. Retained coefficient rows
are inputs, not trusted success summaries. The general implications have
written proofs; no coefficient-height theorem or language/H2 cover is tested.
"""

import json
from pathlib import Path

from util import auxiliaries, boundary, controls, module, pairs

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
require = boundary.require


def polynomial_row(row, code, d, a, b):
    require(len(row) == 2 * (d + 1), "coefficient row dimension")
    require(all(isinstance(c, int) for c in row), "integer coefficients")
    A, B = row[: d + 1], row[d + 1 :]
    for k in range(len(code)):
        coefficient = sum(
            B[j] * code[k - j] for j in range(d + 1) if 0 <= k - j < len(code)
        )
        require(coefficient == (A[k] if k <= d else 0), "formal matched order")
    p, q = boundary.evaluated(row, d, a, b)
    if q < 0:
        p, q = -p, -q
    return p, q, sum(map(abs, B)), max(sum(map(abs, A)), sum(map(abs, B)))


def retained_positive_witnesses():
    fixture = json.loads((HERE / "assets/positive_pairs.json").read_text())
    sources = fixture["fixed_sources"]
    expected_codes = {
        "negative_repair_repeat": tuple(map(int, ("000101100" * 15)[:128])),
        "Thue_Morse": tuple(i.bit_count() % 2 for i in range(128)),
    }
    expected_codes.update(
        {f"lcg_{s}": pairs.code_lcg(s, 128) for s in (1, 17, 2026, 314159)}
    )
    alphabets = {((2, 3), (3, 2)), ((2, 2, 3), (2, 3, 2)), ((2, 3, 3), (3, 2, 3))}
    require(len(sources) == 18, "exact source coverage")
    seen = set()
    rank_cache = {}
    positive_cuts = passing_pairs = one_direction = 0
    for source in sources:
        alphabet = tuple(tuple(w) for w in source["alphabet"])
        name = source["name"]
        require(
            alphabet in alphabets and name in expected_codes, "declared source domain"
        )
        key = (alphabet, name)
        require(key not in seen, "source uniqueness")
        seen.add(key)
        code = tuple(map(int, source["code"]))
        require(code == expected_codes[name], "exact full binary source word")
        u, v = alphabet
        word = sum((u if bit else v for bit in code), ())
        N = source["fixed_N"]
        require(
            N >= 20 and N % 30 == 20 and boundary.vp(N) in (1, 2),
            "ordinary source progression",
        )
        require(source["literal_blocks"] == len(word), "literal block coverage")
        pairs.certify_source(N, word)
        t, o, Eu = boundary.data(u)
        _, _, Ev = boundary.data(v)
        a, b = 3**o, 2**t
        Q, Delta = a - b, Eu - Ev
        M, delta = Q * Delta, boundary.vp(Delta)
        require(
            [r["m"] for r in source["rows"]] == [16, 32, 64, 96, 128],
            "exact cut coverage",
        )
        for rec in source["rows"]:
            m, d = rec["m"], rec["d"]
            require(d == (27 * m + 49) // 50, "retained degree")
            prefix = code[:m]
            if prefix not in rank_cache:
                _, degrees, _, _ = module.build(prefix)
                rank_cache[prefix] = sum(e <= d for e in degrees)
            rank = rank_cache[prefix]
            require(rec["image_rank_at_least_two"] == (rank == 2), "evaluated rank")
            one_direction += rank == 1
            witnesses = rec["witness_rows"]
            actual = []
            positive = 0
            for witness in witnesses:
                p, q, L, C = polynomial_row(witness["row"], prefix, d, a, b)
                require(
                    (p, q) == (witness["p"], witness["q"]),
                    "retained evaluated integers",
                )
                require(
                    (L, C) == (witness["B_l1"], witness["C_l1"]),
                    "retained coefficient norms",
                )
                good = p >= 0 and q > 0
                require(good == witness["positive"], "retained sign")
                actual.append((p, q, L))
                if good:
                    precision = t * m + min(boundary.vp(q), delta)
                    zmod = boundary.source_mod(N, 0, 0, 0, 2**precision)
                    integer_modulus = (a * (Q * zmod + Ev) * q + M * p) % 2**precision
                    require(integer_modulus == 0, "same original source certificate")
                    require(t * m < N, "finite gain below unchanged source price")
                    positive += 1
            require(positive > 0, "positive witness at every retained cut")
            require(
                positive == rec["original_source_certificate_checks"],
                "positive certificate coverage",
            )
            positive_cuts += 1
            Fnum = sum(prefix[j] * b**j * a ** (m - 1 - j) for j in range(m))
            if rank == 2:
                require(len(actual) == 2, "two retained directions")
                p, q, L = actual[0]
                r, s, K = actual[1]
                determinant = p * s - r * q
                require(
                    determinant != 0 and determinant % b**m == 0,
                    "independent determinant precision",
                )
                left = L * K * b**m * a ** (2 * d + 1 - m)
                right = (a - b) ** 2 * Fnum
                require(
                    left == rec["best_pair"]["left"]
                    and right == rec["best_pair"]["right"],
                    "exact sign threshold",
                )
                passed = left < right
                require(
                    passed == rec["pair_criterion"], "retained sufficient criterion"
                )
                passing_pairs += passed
            else:
                require(
                    not rec["pair_criterion"], "one direction is not a pair criterion"
                )
    require(
        (positive_cuts, passing_pairs, one_direction) == (90, 25, 15),
        "finite witness counts",
    )
    return {
        "fixed_sources": len(seen),
        "positive_cuts": positive_cuts,
        "passing_pairs": passing_pairs,
        "one_direction": one_direction,
    }


def retained_negative_witnesses():
    rec = json.loads((HERE / "assets/negative_pairs.json").read_text())
    code = tuple(map(int, rec["code"]))
    require(code == tuple(i.bit_count() % 2 for i in range(64)), "adverse prefix")
    m, d, a, b = rec["m"], rec["d"], 243, 128
    require((m, d) == (64, 35), "adverse matched order and degree")
    vals = []
    for witness in rec["negative_pairs"]:
        p, q, L, _ = polynomial_row(witness["polynomial_row"], code, d, a, b)
        require((p, q) == (witness["p"], witness["q"]), "adverse evaluation")
        require(p < 0 and q == 1, "adverse signs")
        require(L == witness["B_l1"], "adverse coefficient norm")
        require(
            max(map(abs, witness["polynomial_row"])) == witness["coeff_height"],
            "adverse height",
        )
        vals.append((p, q, L))
    require(
        len(vals) == 2 and vals[0][0] != vals[1][0], "adverse independent directions"
    )
    Fnum = sum(code[j] * b**j * a ** (m - 1 - j) for j in range(m))
    free = b**m * a ** (2 * d + 1 - m)
    left = vals[0][2] * vals[1][2] * free
    right = (a - b) ** 2 * Fnum
    require(
        (left, right) == (rec["paid_lhs"], rec["paid_rhs"]), "adverse exact threshold"
    )
    require(
        left >= right and free < right, "omitting coefficient costs gives a false sign"
    )
    bits = [r["coeff_height"].bit_length() for r in rec["negative_pairs"]]
    require(bits == [1717, 1718], "adverse coefficient sizes")
    return {"coefficient_height_bits": bits}


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    results = {}
    legs = (
        ("persistent_boundaries_and_quotients", boundary.main),
        ("retained_positive_pairs", retained_positive_witnesses),
        ("retained_adverse_pairs", retained_negative_witnesses),
        ("native_controls_and_zero_evaluations", controls.main),
        ("polynomial_module_generators", module.main),
        ("balanced_orders_and_paid_auxiliaries", auxiliaries.main),
    )
    for name, function in legs:
        try:
            results[name] = function()
            checker.check(name, True)
        except (Exception, SystemExit) as error:
            checker.check(name, False, f"{type(error).__name__}: {error}")
            return checker.finish()
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    (output / "results.json").write_text(
        json.dumps(results, indent=2, default=str) + "\n"
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
