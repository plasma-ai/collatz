"""Replay the finite original-pair selection evidence for L10273--L10278.

Full command from the repository root:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/evidence/main.py

Python integers and Fraction arithmetic only. The retained local helpers and
the sibling terminal_phase_content evidence supply actual prefix arithmetic.
Default coverage: eight complete first-descent pair panels; joint CRT and
transport tests; 16 Mersenne sources with exact full-future depth labels;
four fixed-window lifts; four farther-pair panels; native controls; and all
odd originals 3..10001 in the stated clearing-price scan. Expected runtime
is roughly two minutes, with no assumption of eventual convergence in the
Mersenne full-depth certificates. Finite orbit limits otherwise fail closed.

--quick checks named original rows, joint-phase witnesses, Mersenne parameters
6,22,230 and the four quinary resets. It omits the large panels and is explicitly
reduced coverage. Neither mode proves the universal arguments or L528.
Disposable reports go to ignored output/. No cached result is an input.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser
from util import (
    clearing_price,
    controls,
    fixed_window,
    joint_content,
    mersenne,
    native_retuning,
    pairs,
    reselection,
)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def named_rows():
    witnesses = []
    for n, ni, nj, d, expected in (
        (2815, 19, 24, 5, (-11907, -36227, 25, F(16777216, 24067), 2187)),
        (1109431399, 5, 9, 5, (5, -3, 9, F(64), 81)),
        (
            4591,
            11,
            54,
            42,
            (
                9808108558137,
                6969883297993,
                53,
                F(4503599627370496, 8388995928065),
                3725,
            ),
        ),
        (
            27,
            21,
            53,
            24,
            (
                -1201370741631,
                -2747362064795,
                45,
                F(17592186044416, 1974366403213),
                124335,
            ),
        ),
    ):
        by = {z["N"]: z for z in pairs.prefixes(n)}
        u, v = by[ni], by[nj]
        row = pairs.data(u, v, d)
        require(row == expected, "named primitive original row")
        require(
            all(z["D"] == 3 * z["depth"] and z["depth"] <= 3 for z in (u, v)),
            "named shallow full-pd cuts",
        )
        if n == 2815:
            quiet = {
                z["t"]
                for z in by.values()
                if z["D"] == 3 * z["depth"] and z["depth"] <= 3
            }
            require(
                all(z["t"] not in quiet for z in pairs.core.rows(n)),
                "no positive-clearing row at an eligible shallow full-pd cut",
            )
        if n == 27:
            require(
                all(pairs.data(u, v, weight)[3] < 1 for weight in (34, 35, 36)),
                "three alignment weights miss the useful original row",
            )
        witnesses.append(dict(n=n, N=[ni, nj], d=d, row=row))
    return witnesses


def named_phases():
    out = joint_content.short_phase_witnesses()
    expected = (
        ((14, 36), [-4, 9]),
        ((1860, 5508), [-24, 90]),
        ((1463, 4374), [-18, 30]),
    )
    require(
        [(z["cls"], z["interval"]) for z in out] == list(expected),
        "named compatible classes miss their entire useful intervals",
    )
    by = {z["N"]: z for z in pairs.prefixes(4591)}
    cls, _ = joint_content.joint(by[11], by[54], 0, 3725)
    incompatible, _ = joint_content.joint(by[11], by[54], 1, 3725)
    require(
        cls == (42, 740) and incompatible is None,
        "3725 conductor is incompatible with even one ternary digit",
    )
    return out


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    reports = {}
    print(
        "Coverage: named finite witnesses only"
        if args.quick
        else "Coverage: complete declared finite panels"
    )

    def run(name, operation):
        try:
            reports[name] = operation()
        except (ArithmeticError, ValueError, KeyError, IndexError) as exc:
            checker.check(name, False, str(exc))
        else:
            checker.check(name, True)

    run("named original rows and full-pd alignment failure", named_rows)
    run("named joint-phase incompatibility and interval failures", named_phases)

    def family():
        parameters = (6, 22, 230) if args.quick else range(6, 247, 16)
        result = [mersenne.fixture(m) for m in parameters]
        by = {z["m"]: z for z in result}
        require(
            [(z["depth"], z["D"]) for z in by[22]["labels"]]
            == [(1, 3), (2, 6), (0, 0), (1, 3)],
            "m22 whole-future pd certificate",
        )
        require(
            [z["D"] for z in by[230]["labels"]] == [4, 12, 6, 14],
            "m230 refutes a uniform full-pd assertion",
        )
        require(
            by[22]["best_Q"] == "33554432/3484687249", "m22 exact all-weight optimum"
        )
        if not args.quick:
            require(
                sum(z["weights"] for z in result) == 4224,
                "complete 16-source finite weight coverage",
            )
        return result

    run("Mersenne optimum, original floor, and exact full-future certificates", family)

    def native():
        result = [native_retuning.native(m) for m in (6, 22, 38, 54)]
        require(
            all(not z["useful_weights"] for z in result),
            "no useful quinary weight in the complete threshold intervals",
        )
        require(sum(z["weights"] for z in result) == 296, "quinary threshold coverage")
        return result

    run("native quinary reset control without a divergence assumption", native)

    if not args.quick:

        def free_panel():
            result = [pairs.census(n) for n in list(pairs.core.SOURCES) + [4591, 6811]]
            totals = {
                key: sum(z["counts"][key] for z in result)
                for key in ("pairs", "weights", "beyond_checks", "free_only_pairs")
            }
            require(
                totals
                == dict(
                    pairs=1501, weights=120158, beyond_checks=9006, free_only_pairs=369
                ),
                "complete eight-source pair/weight/tail coverage",
            )
            require(
                [z["best"]["Q"] for z in result]
                == [
                    "8192/313",
                    "1125899906842624/42235291202585",
                    "268435456/5372161",
                    "16777216/24067",
                    "64",
                    "256/3",
                    "4503599627370496/8388995928065",
                    "2199023255552/411980477",
                ],
                "eight exact free-pair optima above threshold",
            )
            return result

        run("complete first-descent original-pair panels", free_panel)

        def clock_controls():
            collision = controls.collision_checks()
            native_result = controls.control_checks()
            require(
                (collision["budgets"], collision["collisions"]) == (33, 8008),
                "complete enlarged-palette coverage",
            )
            require(
                (native_result["nonzero_checks"], native_result["cycle_zero_rows"])
                == (6036, 144),
                "native nonzero and cycle-zero coverage",
            )
            return dict(collision=collision, native=native_result)

        run("generic collision price and signed/quinary controls", clock_controls)

        def content():
            phase = joint_content.phase_tests()
            transport = joint_content.transport_tests()
            advance = joint_content.simultaneous_advance()
            require(
                (phase["checks"], phase["conflict_count"], phase["miss_count"])
                == (1364152, 2647, 680),
                "complete joint phase coverage",
            )
            require(
                (transport["checks"], transport["native_checks"]) == (197467, 2932),
                "complete transport coverage",
            )
            require(
                (advance["checks"], advance["retune_checks"]) == (20552, 102760),
                "complete simultaneous advancement and retuning coverage",
            )
            return dict(phase=phase, transport=transport, advance=advance)

        run("joint CRT, content transport, and retuned endpoint advancement", content)

        def windows():
            result = []
            for h, m0, expected in (
                (5, 22, (10, 9, 47667200)),
                (8, 38, (12, 11, 3334180413440)),
            ):
                reference, v, k, constant = fixed_window.setup(h, m0)
                require(
                    (v, k, constant) == expected, "fixed-window constructed constants"
                )
                for m in (m0, m0 + 2**k):
                    result.append(
                        fixed_window.check_lift(h, m0, m, v, k, constant, reference)
                    )
            require(
                sum(z["weights"] for z in result) == 211917,
                "complete fresh-maximum threshold search",
            )
            require(
                all(z["old_weights"] == 4 for z in result),
                "old-row weights distinguished from fresh rows",
            )
            return result

        run("fixed-window base and lifted sources with raw valuation bounds", windows)

        def distant():
            result = [reselection.panel(m) for m in (6, 22, 38, 54)]
            require(
                sum(z["pairs"] for z in result) == 440
                and sum(z["weights"] for z in result) == 52604,
                "complete declared farther-pair panels",
            )
            require(
                result[0]["best_new"]["N"] == [17, 21]
                and result[0]["best_new"]["Q"] == "1048576/31621",
                "new n63 quality record after the failed local reset",
            )
            require(
                result[1]["best_new"]["N"] == [38, 45]
                and result[1]["best_new"]["Q"] == "2251799813685248/85738118894159",
                "useful distant n4194303 pair",
            )
            require(
                all(F(z["best_new"]["Q"]) < 1 for z in result[2:]),
                "two truncated panels have no useful fresh pair",
            )
            return result

        run("farther original-pair reselection and its finite limits", distant)

        def price():
            result = clearing_price.scan(10001)
            require(
                (result["cuts"], result["positives"]) == (325328, 110001),
                "all stated ordinary originals and paired prefixes",
            )
            require(
                not result["failures"] and result["largest"][0] == "8/9",
                "finite original-price observation",
            )
            return result

        run("finite original-price scan without a prefix-floor filter", price)

    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    (output / "report.json").write_text(
        json.dumps(dict(quick=args.quick, results=reports), default=str, indent=2)
        + "\n"
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
