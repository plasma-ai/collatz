"""Replay complete-divisor companions and marked-source constructions.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/marked_source_targets/evidence/main.py

Exact integers and Fractions; deterministic full replay, about ten minutes.
The default runs both sections. --section algebra and --section markers run
explicitly partial, disjoint sections; neither alone certifies the full owner.
Inputs: assets/marked_witnesses.json, the retained binary_targets.json in
integral_return_folding, and binary_pair_word.json in variable_height_carries.
Every derived intermediate is rebuilt in output/ before use. No cached PASS
or scratch input is read. Finite author evidence only; the uniform transport
and conductor implications require the accompanying proofs. Ordinary-source
selection is not established by this computation.
"""
import contextlib
import json
from fractions import Fraction
from pathlib import Path
import runpy
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
sys.path.insert(0, str(HERE / "util"))
from checks import require


def read(name):
    return json.loads((OUT / f"{name}.json").read_text())


def probe(name, *args):
    """Run a probe afresh; logs are disposable and never accepted as input."""
    started = time.monotonic()
    script = HERE / "util" / f"{name}.py"
    old = sys.argv
    try:
        sys.argv = [str(script), *args]
        with (OUT / f"{name}_{'_'.join(args)}.log").open("w") as log:
            with contextlib.redirect_stdout(log):
                runpy.run_path(str(script), run_name="__main__")
    finally:
        sys.argv = old
    print(f"Recomputed {name} {' '.join(args)} ({time.monotonic()-started:.1f}s)", flush=True)


def algebra(checker):
    probe("checks", "audit")
    result = read("audit")
    require(result["ratio_scan"]["count"] == 8122, "complete primitive binary domain")
    require(tuple(result["units"][key] for key in ("norm_checks", "beta_checks", "window_checks"))
            == (231, 2133, 12172), "norm, closing and window domains")
    checker.check("exact companion identities, finite domains and conditional entropy arithmetic", True)

    probe("checks", "allcell")
    result = read("allcell")
    require(result["counts"] == dict(classes=206, unique_rational_quotient=157,
            singular=27, no_quotient=22, S_integral=45, D_integral=133,
            D_unit=107, same_G=182, repeated_sources=38), "all 206 multiplier classifications")
    require(len({(r["K"], r["A"]) for r in result["rows"]}) == 77, "all retained cells")
    require(sum(not r["strict_primitive_rank"] for r in result["rows"]) == 11,
            "original primitive-rank exceptions")
    checker.check("all retained source classes, singular systems and whole divisor charges", True)

    probe("module_repair")
    result = read("module_repair")
    require((result[0]["all_admitted_strict"], result[0]["module_strict_count"]) == (39, 2),
            "complete first-failure target repair")
    probe("controls")
    require(len(read("controls")["native_controls"]) == 9, "all native controls")
    probe("extra_checks")
    require(read("extra_checks")["additive_separator"]["G"] == 5, "module separator")
    checker.check("first-failure repairs, module separator and native signed controls", True)

    probe("unit_languages", "16")
    rows = read("unit_languages")
    expected = [(3,5,1,1,1),(4,7,1,0,0),(5,8,2,2,1),(6,11,1,1,1),
                (7,12,3,2,1),(8,13,7,0,0),(9,16,4,2,2),(10,17,12,3,3),
                (11,18,30,4,2),(12,23,1,1,1),(13,21,99,7,5),
                (14,23,143,12,9),(15,26,91,15,13),(16,27,273,0,0)]
    require([(r["K"],r["A"],r["binary_necklaces"],r["levels"][-1]["sources_with_companion"],
              r["levels"][-1]["sources_with_strict"]) for r in rows] == expected,
            "complete bounded-generator table")
    probe("one_block_companions")
    result = read("one_block_companions")
    require(result["tested_binary_necklaces"] == 441 and len(result["hits"]) == 1
            and result["hits"][0]["sources"] == [[1,2,2]], "complete one-block association domain")
    checker.check("bounded unit language and unrestricted direct one-block association test", True)


def markers(checker):
    probe("phase_seeds")
    probe("first_failure")
    failure = read("first_failure")
    require(failure["checked"] == 6074 and failure["first_failure"]["positive_distinct_seeds"] == 2339,
            "specified first asymmetric failure and complete dictionary")
    probe("centered_repair")
    repair = read("centered_repair")["levels"]["3"]
    require((repair["positive_distinct_seeds"],repair["strict_classes"]) == (3978,2),
            "complete sign repair")
    probe("retained_classes")
    rows = read("retained_classes")
    require(len(rows) == 206 and all(r["hit"] is not None for r in rows), "all retained classes repaired")
    require(sum(len(r["source"]) > len(r["root"]) for r in rows) == 38, "all repeated presentations")
    require([sum(r["hit"]["radius"] == h for r in rows) for h in (1,2,3)] == [0,196,10],
            "retained radius counts")
    checker.check("source-paid first failures, sign repairs and all 206 primitive-rank charges", True)

    probe("long_word")
    result = read("long_word")
    require(result["hit"] is None and result["decoder_crosschecks"] == 8594, "complete long-word test")
    require([(r["tested_positive_certificates"],r["closed_certificates"],r["complete"],r["strict"])
             for r in result["levels"]] == [(306,306,True,0),(93942,0,True,0),(19195491,93636,True,0)],
            "all signed radius-three certificates, with multiplicity")
    probe("dyadic_three")
    result = read("dyadic_three")
    require(result["hit"] is None and [(r["positive_certificates"],r["closed_certificates"],r["complete"])
             for r in result["levels"]] == [(792,0,True),(153264,306,True),(24373099,179,True)],
            "every legal dyadic division of every signed radius-three contrast")
    checker.check("complete unscaled and dyadically divided sparse-seed counterexample", True)

    probe("dyadic_repair")
    rows = read("dyadic_repair")
    long = next(r for r in rows if r["name"] == "long_word")
    require(long["distinct_positive_seeds"] == 81011 and long["closed_seeds"] == 0,
            "complete pair-contrast division test")
    probe("rank_cells")
    result = read("rank_cells")["long_word"]
    require(result["positive_cells"] == 27450 and result["lcm_shared_conductor_parts"] == 929
            and not result["nonzero_radius3_contrasts_divisible_by_H"],
            "all rank-bounded other cells and all sparse residues")
    checker.check("rank-cell conductor filter and arbitrary-integral-division obstruction", True)

    probe("witness_checks")
    from witness_checks import verify
    fixtures = json.loads((HERE / "assets" / "marked_witnesses.json").read_text())
    require(len(fixtures) == 9, "nine retained literal witnesses")
    verified = {}
    for row in fixtures:
        coeff = {int(j): Fraction(v) for j,v in row["coefficients"].items()}
        verified[row["name"]] = verify(row["source"], row["target"], coeff, Fraction(row["constant"]))
    (OUT / "fixed_witnesses.json").write_text(json.dumps(verified, indent=2) + "\n")
    require(len(read("witness_checks")["witnesses"]) == 9, "discovered and fixed witness coverage")
    checker.check("fixed complete phase charts, height carries, repeats, rank and native controls", True)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--section", choices=("all", "algebra", "markers"), default="all")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    checker = Checker()
    try:
        if args.section in ("all", "algebra"):
            algebra(checker)
        if args.section in ("all", "markers"):
            markers(checker)
    except Exception as exc:
        checker.check("complete exact replay", False, repr(exc))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
