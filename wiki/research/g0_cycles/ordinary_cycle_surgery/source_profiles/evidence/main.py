"""Full finite evidence for source profiles, donor repairs and local rules.

Command, from the repository root:
    uv run --no-sync python -O \
      wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/evidence/main.py

The full run uses exact integers and fractions, the Python standard library,
and the repository Checker harness. It checks six retained rational sources,
four native controls, the complete three-source donor joins, all declared
small-word and K=17,A=27 censuses, the guarded 252- and 184756-choice donor
families, its 8953- and 92378-choice larger families, 318 support-induction
bases, and all rational local-rule kernels of widths 1--4. Native trajectory
searches have explicit finite caps; unresolved trajectories stay unresolved.

Expected runtime is about ten seconds on one processor; memory stays below 1 GiB.
All dependent computations use fresh in-memory results. No cached success
output, private path, network source, or optional numerical package is used.
Only disposable JSON products are written, under this evidence/output folder.
These are author finite checks, not independent review, a uniform selector,
or verification of the external minimum bounds used by the support theorem.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from time import perf_counter

sys.dont_write_bytecode = True

from util import (
    binary_shadow,
    core,
    donor_join,
    donor_repairs,
    donor_roots,
    donor_symmetry,
    enlarged_family,
    guarded_source,
    local_rules,
    rank_reflection,
    source_rigidity,
    uncrossing,
)

from tools import Checker, evidence_parser


def canonical(value):
    """Normalize tuples and integer dictionary keys to JSON's exact data model."""
    return json.loads(json.dumps(value))


def check_clauses(actual, expected, label):
    """Compare the stated numerical clauses after recomputing the full object."""
    if isinstance(expected, dict):
        core.require(isinstance(actual, dict), f"{label}: expected object")
        for key, value in expected.items():
            core.require(key in actual, f"{label}: missing {key}")
            check_clauses(actual[key], value, f"{label}.{key}")
    elif isinstance(expected, list):
        core.require(isinstance(actual, list), f"{label}: expected list")
        core.require(len(actual) == len(expected), f"{label}: list coverage")
        for index, (left, right) in enumerate(zip(actual, expected)):
            check_clauses(left, right, f"{label}[{index}]")
    else:
        core.require(
            type(actual) is type(expected) and actual == expected,
            f"{label}: {actual!r} != {expected!r}",
        )


def read_inputs(source_assets, local_assets):
    fixtures = json.loads((source_assets / "sources.json").read_text())
    controls = json.loads((source_assets / "helper_controls.json").read_text())[
        "native_sources"
    ]
    guard = json.loads((local_assets / "guarded_source.json").read_text())
    expected = json.loads((local_assets / "expected_clauses.json").read_text())
    targets = json.loads((local_assets / "target_witnesses.json").read_text())
    core.require(
        set(fixtures) == {"q59", "affine9", "module8", "S1", "S2", "V7"},
        "complete retained source domain",
    )
    core.require(
        all(
            isinstance(word, list)
            and word
            and all(type(letter) is int and letter >= 1 for letter in word)
            for word in fixtures.values()
        ),
        "positive source-letter domain",
    )
    core.require(
        [(row["name"], row["g"], row["c"]) for row in controls]
        == [
            ("minus3_5", 3, -1),
            ("minus3_17", 3, -1),
            ("plus5_13", 5, 1),
            ("plus5_17", 5, 1),
        ],
        "complete native control domain",
    )
    return fixtures, controls, guard, expected, targets


def numerical_clauses(name, result, expected, targets):
    """Assert the finite statements cited by the mathematical owner."""
    if name in ("uncrossing", "rank_reflection"):
        check_clauses(result["results"], expected[name], name)
    elif name in ("donor_join", "donor_roots", "local_rules"):
        check_clauses(result["rows"], expected[name], name)
        if name == "donor_join":
            check_clauses(
                result["small_check"], {"words": 170, "candidate_words": 1324}, name
            )
            witnesses = []
            for row in result["rows"]:
                first = row["minimal_loss_witness"]
                largest = max(row["witnesses"], key=lambda witness: witness["loss"])
                witnesses.append(
                    dict(
                        name=row["name"],
                        minimal=dict(word=first["target_word"], loss=first["loss"]),
                        maximal=dict(word=largest["target_word"], loss=largest["loss"]),
                    )
                )
            check_clauses(witnesses, targets["donor_join"], "retained join witnesses")
    elif name == "donor_symmetry":
        check_clauses(
            result["small"],
            {
                key: expected[name][key]
                for key in ("necklaces", "candidates", "singletons")
            },
            name,
        )
        check_clauses(result["named"], expected[name]["named"], name)
    elif name == "donor_repairs":
        repeat = result["repeated_source"]
        check_clauses(
            repeat,
            {
                "delta": 1337216809815415,
                "G": 18698410261,
                "forcing": 71515,
                "choices": 184756,
            },
            name,
        )
        core.require(
            len(repeat["zeros"]) == 1
            and repeat["zeros"][0]["target"] == repeat["source"],
            "complete repeated-source singleton",
        )
        check_clauses(
            result["group_test"],
            {
                "dihedral_distinct": 20,
                "dihedral_strict_admitted": 0,
                "first_moment_mod_G": 12,
                "complement": {"rho": 270286531, "residue": 39, "admitted": False},
            },
            name,
        )
        check_clauses(result["zero_loss_histogram"], {"0": 1}, name)
    elif name == "source_rigidity":
        check_clauses(
            result["support_examples"],
            [
                {"K_power_two": power, "necessary_support": support}
                for power, support in (
                    (12, 7),
                    (20, 18),
                    (40, 47),
                    (80, 104),
                    (160, 221),
                )
            ],
            name,
        )
        check_clauses(
            result["repair"]["families"],
            {
                "ternary": {"choices": 8953, "admitted": 109},
                "all_one_preserving": {
                    "choices": 92378,
                    "admitted": 1240,
                    "loss_histogram": {
                        "0": 1,
                        "2": 18,
                        "3": 116,
                        "4": 340,
                        "5": 441,
                        "6": 266,
                        "7": 58,
                    },
                },
            },
            name,
        )
        witnesses = {
            family: {
                loss: witness["word"] for loss, witness in row["witnesses"].items()
            }
            for family, row in result["repair"]["families"].items()
        }
        check_clauses(
            witnesses, targets["larger_families"], "retained larger-family witnesses"
        )
    elif name == "enlarged_family":
        check_clauses(
            result,
            {
                "K": 17,
                "A": 27,
                "delta": 5077565,
                "source_necklaces": 1144,
                "gcd_histogram": {"1": 914, "5": 208, "71": 20, "355": 2},
                "highest_G": 355,
                "guarded_sources": 1144,
                "nonunit_sources_examined": 230,
                "target_words_examined": 48986,
                "full_family_size": 92378,
                "singleton": None,
            },
            name,
        )
        core.require(
            len(result["tests"]) == 230 and all(row["hit"] for row in result["tests"]),
            "nonidentity target witnessed for every nonunit source",
        )
        witnesses = [
            dict(source=row["source"], gcd=row["G"], target=row["hit"]["target"])
            for row in result["tests"]
        ]
        check_clauses(
            witnesses, targets["cell_17_27"], "retained finite-cell witnesses"
        )


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument(
        "--quiet", action="store_true", help="print only the final verdict"
    )
    parser.add_argument(
        "--source-assets",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "evidence" / "assets",
        help="parent source-fixture directory, for an explicitly relocated package",
    )
    args = parser.parse_args()
    checker = Checker(quiet=args.quiet)
    base = Path(__file__).resolve().parent
    output = base / "output"
    output.mkdir(exist_ok=True)
    results = {}
    summaries = {}
    try:
        fixtures, controls, guard, expected, targets = read_inputs(
            args.source_assets, base / "assets"
        )
    except Exception as error:
        checker.check("exact inputs", False, f"{type(error).__name__}: {error}")
        return checker.finish()
    checker.check("exact input domains", True)
    stages = (
        ("uncrossing", lambda: uncrossing.run(fixtures, controls)),
        ("rank_reflection", lambda: rank_reflection.run(results["uncrossing"])),
        ("binary_shadow", lambda: binary_shadow.run(fixtures)),
        ("donor_join", lambda: donor_join.run(fixtures)),
        ("donor_symmetry", lambda: donor_symmetry.run(fixtures, controls)),
        ("guarded_source", lambda: guarded_source.run(guard)),
        (
            "donor_repairs",
            lambda: donor_repairs.run(results["guarded_source"]["singleton"]),
        ),
        (
            "donor_roots",
            lambda: donor_roots.run(results["guarded_source"]["singleton"], fixtures),
        ),
        (
            "source_rigidity",
            lambda: source_rigidity.run(results["guarded_source"]["singleton"]),
        ),
        ("enlarged_family", enlarged_family.run),
        ("local_rules", local_rules.run),
    )
    for name, execute in stages:
        before = core.CHECK_COUNT
        start = perf_counter()
        try:
            result = canonical(execute())
            numerical_clauses(name, result, expected, targets)
            core.require(
                core.CHECK_COUNT > before, f"{name}: nonempty arithmetic checks"
            )
            results[name] = result
            (output / f"{name}.json").write_text(json.dumps(result, indent=2) + "\n")
        except Exception as error:
            detail = f"{type(error).__name__}: {error}"
            checker.check(name, False, detail)
            summaries[name] = {"passed": False, "error": detail}
        else:
            count = core.CHECK_COUNT - before
            checker.check(f"{name}: {count:,} exact checks", True)
            summaries[name] = {"passed": True, "exact_checks": count}
        summaries[name]["seconds"] = round(perf_counter() - start, 6)
    summaries["scope"] = (
        "Complete declared finite tests and exact witnesses; author evidence only."
    )
    summaries["python_optimized"] = not __debug__
    summaries["verdict"] = checker.summary()
    (output / "summary.json").write_text(json.dumps(summaries, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
