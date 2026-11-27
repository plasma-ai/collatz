"""Exact finite terminal-shadow evidence for L9147-L9153.

Run from the repository root with uv run --no-sync python and this path.
Full mode replays independent rational inverse guards, binary carry and
valuation identities, complete smaller-source banks, all 50599 initial and
27652 structured price pairs, and both exact 10000-smallest record searches.
Uses integer/Fraction arithmetic; record correlation and diagnostic stopping
ratios alone use floating point. Expected runtime: a few minutes, under 4 GiB.
--quick omits the large price banks and large record searches only.
No finite test supplies GP5, an infinite compactness premise, or L528.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from util import (
    bank,
    binary,
    obligations,
    price,
    prices,
    records,
    structured,
    terminal,
    valuation,
)
from util.obligations import require

from tools import Checker, evidence_parser


def terminal_checks():
    result = terminal.main()
    require(result["replayed_prefixes"] == 3540, "all independent inverse guards")
    require(result["ordinary_sources"] == 999, "complete initial ordinary pairs")
    require(result["max_required_power"]["height"] == 7948529, "ordinary price witness")
    for label, last in [
        ("negative_cycle", -50),
        ("minus_cycle", -50),
        ("five_cycle", 6),
    ]:
        row = result["controls"][label]
        require(row["last_K"] == last and row["zero_shadows"] == 0, label)
    return result


def exact_bank():
    result = bank.main()
    require(result["tested_sources"] == 446, "all smaller originals included")
    require(
        (result["bank_size"], result["bank_max"]) == (653, 6561), "complete bank union"
    )
    require(
        not result["endpoint_in_complete_bank"],
        "no smaller ancestor at any native time",
    )
    hit = result["first_bank_hit"]
    require(
        (hit["time"], hit["endpoint"], hit["smaller_source"], hit["smaller_word"])
        == (39, 693, 308, "11"),
        "first paid delayed merger",
    )
    require(result["first_descent"] == 40, "merger precedes descent")
    rows, source, output, _, _ = terminal.shadows(448, 22, replay=True)
    require(
        (source[22], output[21], rows[21][:2]) == (1535, 4617, (-1, Fraction(4))),
        "negative count at unpaid endpoint",
    )
    return result


def arithmetic_checks():
    result = prices.main()
    require(result["prefix_height_checks"] == 7670, "finite height coverage")
    require(
        result["finite_rational_lift_price_checks"] == 45150, "ordinary control lifts"
    )
    require(
        result["stopping_identity_checks"] == 5000, "cyclic stopping count identities"
    )
    pd = result["zero_lift_shallow_pd"]
    require(
        [(row["height"], row["source_D"], row["source_depth"]) for row in pd]
        == [(45, 9, 3), (135, 6, 2)],
        "full-future shallow pd credit failure",
    )
    require(
        result["negative_count_family_checks"] == 37, "negative count family replay"
    )
    return result


def binary_checks():
    result = binary.main()
    require(result["carry_shadow_checks"] == 22090, "binary carry-shadow coverage")
    require(
        result["selected_shadow_changes"] == 578, "binary change inequality coverage"
    )
    require(
        result["checked_output_one_run_suffixes"] == 3582, "actual carry run merger"
    )
    vals = valuation.main()
    require((vals["words"], vals["shadows"]) == (605, 8930), "valuation coverage")
    return dict(carry=result, valuations=vals)


def record_checks(quick):
    for n in range(2, 11):
        rows, base, generators = records.records(n, 30)
        modulus = 1 << (7 * n)
        brute = sorted(
            ((base + value) % modulus, mask)
            for value, mask in records.gray_sums(generators, modulus)
        )[:30]
        require(
            rows == brute, "exact row-heap record algorithm against full enumeration"
        )
    output = {}
    for n in (38, 44):
        fixtures = json.loads(
            (Path(__file__).parent / "assets" / f"records_{n}.json").read_text()
        )
        for r, mask, debt in fixtures:
            word = [(mask >> i) & 1 for i in range(n)]
            require(r == binary.binary_source(word), "retained record residue")
            require(debt == records.debt(n, r, mask), "retained actual record debt")
        if not quick:
            rows, _, _ = records.records(n, 10000)
            require(
                rows[:100] == [tuple(x[:2]) for x in fixtures],
                "exact first100 retained records",
            )
            values = [(r, mask, records.debt(n, r, mask)) for r, mask in rows]
            require(
                all(115 * 3 ** max(k - 2, 0) <= r for r, _, k in values),
                "stated sufficient denominator price on10000 exact records",
            )
            output[n] = records.stats(values)
    return output


def price_checks():
    initial = price.main()
    extra = structured.main()
    require(
        (initial["cases"], initial["completed"]) == (50599, 50599),
        "complete initial bank",
    )
    require(
        (extra["cases"], extra["completed"]) == (27652, 27652),
        "complete structured bank",
    )
    for result in (initial, extra):
        require(
            not result["fifth_power_failures"] and not result["unresolved"],
            "no price failure or unresolved finite input",
        )
    return dict(initial=initial, structured=extra)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    legs = [
        (
            "native guards, state recurrence, adjacent shadows, and controls",
            terminal_checks,
        ),
        ("finite original payment and rational/sign/pd controls", arithmetic_checks),
        ("binary carry, run merger, and ternary denominator", binary_checks),
        ("all native times in the complete smaller-source bank", exact_bank),
        ("exact small-source records", lambda: record_checks(args.quick)),
    ]
    if not args.quick:
        legs.append(("complete ordinary fifth-power price banks", price_checks))
    else:
        print("Quick scope: omits the 50599/27652 price banks and 10000-record searches.")
    for name, run in legs:
        try:
            result = run()
            if name == "exact small-source records" and not args.quick:
                print(json.dumps(result, sort_keys=True))
        except Exception as error:
            checker.check(name, False, f"{type(error).__name__}: {error}")
        else:
            checker.check(name, True)
    checker.check("all internal exact obligations", obligations.checks.passed)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
