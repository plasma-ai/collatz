"""Exact evidence for harmonic marking, its counterexamples and exchange phases.

Run from the repository root:
  uv run --no-sync python -O wiki/research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/evidence/main.py

Default: full declared coverage, including all 2^27 and 2^28 terminal words
and the independent positive-loss sums at depths 24 and 25. Expected runtime
is several minutes, depending on hardware. --quick omits those four deep sums
and DOES NOT certify their counterexamples or the two variation budgets.

All certificate arithmetic is integer or Fraction, with explicit int64 bounds
where NumPy streams bounded chunks. The small phase report also prints floating
descriptions, but none is used in a check. Dependencies: standard library,
NumPy and the repository tools harness. There are no external or cached inputs.
Every mathematical failure remains a nonzero exit under python -O.
No finite test proves an arbitrary-depth variation bound or L529.
"""

import json
from fractions import Fraction as F
from math import comb
from pathlib import Path
import sys
import time

from tools import Checker, evidence_parser
from util import exchange, loss, marking, phase, projected, variation


OUTPUT = Path(__file__).resolve().parent / "output"
checker = Checker(quiet=True)


def need(ok, label):
    if not checker.check(label, bool(ok)):
        raise ValueError(label)


def algebra_checks():
    """Check identities on a rational terminal function independent of L."""
    count = 0
    for n in range(1, 9):
        values = []
        for word in range(2**n):
            r, q = 2, 3
            for i in range(n):
                r, q = (exchange.O if (word >> i) & 1 else exchange.E)(r, q)
            values.append(F(q, r) - F(word.bit_count() + 1, 3))
        A = [
            sum(
                (
                    comb(w.bit_count(), k) * values[w]
                    for w in range(2**n)
                    if w.bit_count() >= k
                ),
                F(0),
            )
            for k in range(n + 1)
        ]
        M = [A[k] / (comb(n, k) * 2 ** (n - k)) for k in range(n + 1)]
        for k in range(n):
            summed = F(0)
            for i in range(n):
                d = F(0)
                for w in range(2**n):
                    o = w.bit_count() - ((w >> i) & 1)
                    if o >= k:
                        d += (1 if (w >> i) & 1 else -1) * comb(o, k) * values[w]
                summed += d / (comb(n - 1, k) * 2 ** (n - 1 - k))
            need(
                summed / (2 * n) == M[k + 1] - M[k],
                f"positional double counting n={n}, k={k}",
            )
            count += 1
        c = F(5, 4)
        z = (c - 1) / (c + 1)
        H = (
            sum((c ** w.bit_count() * values[w] for w in range(2**n)), F(0))
            / (1 + c) ** n
        )
        mixed = sum(
            (comb(n, k) * z**k * (1 - z) ** (n - k) * M[k] for k in range(n + 1)), F(0)
        )
        telescoped = M[0]
        for k in range(n):
            tail = sum(
                (comb(n, j) * z**j * (1 - z) ** (n - j) for j in range(k + 1, n + 1)),
                F(0),
            )
            telescoped += tail * (M[k + 1] - M[k])
        need(H == mixed == telescoped, f"mark mixture and summation by parts n={n}")
    return count


def run(quick):
    output = {"coverage": "reduced" if quick else "full"}
    output["algebra_comparisons"] = algebra_checks()
    print(
        "Checking the small exact coefficient, loss and same-source domains.",
        flush=True,
    )
    output["projected"] = projected.main()
    need(
        len(output["projected"]["coefficient_rows"]) == 17,
        "complete projected and marking checks at depths zero through sixteen",
    )
    need(
        F(output["projected"]["height_tail_counterexample"]["lower_value"]) > 1629,
        "actual odd-count tail refutation",
    )

    def loss_bound(r, q):
        y = r if r % 2 else r + q
        return F(2 * q, y * (3 * y + 1)) + F(1, 3 * y)

    local_loss = loss_bound(8, 9) + (loss_bound(4, 9) + loss_bound(26, 27)) / 2
    need(
        local_loss
        == F(33053, 432480)
        < F(1, 8)
        < 2 * projected.log_interval(F(4, 3))[0],
        "pointwise two-time loss counterexample",
    )
    output["exchange"] = exchange.main()
    need(
        output["exchange"]["pair_tests"] == 3937
        and output["exchange"]["wraps"] == 2379,
        "entire declared exchange domain and retained wraps",
    )
    need(
        output["exchange"]["first_unit_discrepancy_failure"]
        == {"t": 7, "v": 2, "a": 8, "multiplicities": [0, 0, 0, 1, 2, 0, 0, 0, 1]},
        "joint fiber unit-discrepancy counterexample",
    )
    need(
        output["exchange"]["fiber_rows"][12]["complete_cycle_words"] == 72
        and output["exchange"]["fiber_rows"][16]["complete_cycle_words"] == 7281,
        "complete coarse cycles with every residual word retained",
    )
    need(
        F(output["exchange"]["positional_counterexample"]["lower"])
        == F(243748036270189512920842841099, 1267650600228229401496703205376),
        "exact positive positional mean at n=5, i=3",
    )
    output["phase"] = phase.main()
    rows = {row["n"]: row for row in output["phase"]["singleton_phases"]}
    need(
        F(rows[15]["initial"]) == -F(31331404261, 34828517376)
        and F(rows[15]["terminal"])
        == F(131809605330429951638023, 147382613147155571933184),
        "singleton source phases still cancel",
    )
    need(
        F(rows[6]["mass"]) == F(804269, 3779136) < F(rows[6]["bulk"]),
        "a negative total phase correction",
    )
    need(
        F(output["phase"]["minus_localization_control"]["own_term"]) > F(1, 2),
        "ordinary 3x-1 cycle defeats the positive half budget",
    )
    need(
        F(18, 7) > projected.LOG3[1] and F(15, 8) > projected.log_interval(F(5))[1],
        "signed-map one-step marking controls",
    )
    if not quick:
        output["deep_marking"] = []
        output["variation"] = []
        for n in (27, 28):
            print(
                f"Recomputing all {2**n} words at depth {n} with exact intervals.",
                flush=True,
            )
            row = marking.certify(n)
            output["deep_marking"].append(row)
            output["variation"].append(variation.budget(row))
            need(
                row["count"] == 2**n and max(row["coefficient_upper"]) < 0,
                f"all projected coefficients strictly negative at depth {n}",
            )
            if n == 27:
                lower = F(row["normalized_marking"][5]["lower"])
                need(
                    lower == F(3872849508218893, 61024956925870080) > F(63, 1000),
                    "symmetric-marking counterexample",
                )
            else:
                k = 8
                lower = F(
                    row["coefficient_lower"][k],
                    row["scale"] * comb(n, k) * 2 ** (n - k),
                )
                lower -= F(row["coefficient_upper"][0], row["scale"] * 2**n)
                need(
                    lower == F(4295950450511546153, 54678361405579591680) > 0,
                    "base-envelope counterexample",
                )
                row["base_envelope_gap_lower"] = str(lower)
            print(
                f"Depth {n}: sign, counterexample and V_n<1/8 checks passed.",
                flush=True,
            )
        print(
            "Recomputing the independent positive-loss sums at depths 24 and 25.",
            flush=True,
        )
        intervals = [loss.loss(n) for n in (24, 25)]
        delta = projected.log_interval(F(4, 3))
        low = 2 * delta[0] - intervals[0][1] - intervals[1][1]
        high = 2 * delta[1] - intervals[0][0] - intervals[1][0]
        need(
            low > F(39, 10000), "two-time loss counterexample including infinite tails"
        )
        output["deep_loss"] = {
            "depths": [24, 25],
            "intervals": [[str(a), str(b)] for a, b in intervals],
            "deficit_lower": str(low),
            "deficit_upper": str(high),
        }
    OUTPUT.mkdir(parents=True, exist_ok=True)
    (OUTPUT / ("quick.json" if quick else "full.json")).write_text(
        json.dumps(output, indent=2) + "\n"
    )
    print(
        "Declared finite obligations passed; the all-depth variation bound remains open.",
        flush=True,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    started = time.monotonic()
    print(
        "REDUCED COVERAGE: deep witnesses omitted"
        if args.quick
        else "FULL DECLARED COVERAGE; no all-depth conclusion",
        flush=True,
    )
    try:
        run(args.quick)
    except Exception as error:
        checker.check("completed declared evidence", False, str(error))
        print(f"Evidence failed: {error}", flush=True)
    print(f"Elapsed seconds: {time.monotonic() - started:.2f}", flush=True)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
