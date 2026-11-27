"""Rebuild literal sparse sources and all declared partial selector certificates.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/sparse_sources/evidence/main.py

Default: L2307 fixed-window tests, L2308's complete declared support classes
on the retained 190537-state word, L2309 phase algebra, all phases/all thirds
at 87 specified anchors, smaller-source strict witnesses, and integer sign
and multiplier controls. The source and every result are rebuilt; output
files are working products of this invocation, never accepted caches.
Uses Python standard library, tools.Checker, and a C11 compiler supporting
unsigned __int128 on a little-endian host. Estimated runtime 10 minutes,
memory below 1 GiB, output below 300 MiB. All mathematical decisions use
integer/rational arithmetic; floating-point metadata are descriptive only.
This is finite author evidence, not a uniform supplier or a cycle proof.
"""

from pathlib import Path
import json
import pickle
import shutil
import sys

from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))
from shared_exact import ASSETS, OUTPUT, CHECKER, need, load, cycle  # noqa: E402
import source, pair_bounds, fixed_windows, small_sources  # noqa: E402
import bounded_low, triangle_low, degenerate, mixed_triangles, mixed_validation  # noqa: E402
import bounded_mixed, bounded_mixed_validation, projective, projective_validation  # noqa: E402
import phase_union, phase_general, phase_reduce, phase_aliases  # noqa: E402
import phase_validation, general_validation  # noqa: E402

HIGH_ANCHORS = [
    1000,
    10000,
    50000,
    100000,
    150000,
    68177,
    111503,
    162645,
    110593,
    85581,
    54644,
    32644,
    32029,
    155794,
    42636,
]


def save(name, result):
    (OUTPUT / (name + ".json")).write_text(json.dumps(result, indent=2) + "\n")
    print(name, json.dumps(result, sort_keys=True), flush=True)
    return result


def read(name):
    return json.loads((OUTPUT / (name + ".json")).read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    need(sys.byteorder == "little", "C binary replay uses little-endian words")
    need(shutil.which("cc") is not None, "C11 compiler is present")
    local = fixed_windows.local()
    for row in local["tests"]:
        need(
            row["window_forms"] == 675
            and row["strict_window_forms"] == 0
            and row["zeros"] == 2,
            "fixed-window finite example retains both exact zeros",
        )
        need(row["distant_pair_norm_below_one_millionth"], "strict pair outside window")
    save(
        "fixed_windows",
        dict(local=local, controls=fixed_windows.corrections_and_ranks()),
    )
    for name in ("W1", "W2", "F"):
        w = load(name)
        _, _, d, ns, _ = cycle(w)
        bounds = pair_bounds.backward_bounds(w, ns[0], d)
        actual = [max(fixed_windows.vp(x - y, 3) for y in ns if x != y) for x in ns]
        need(
            all(a <= b for a, b in zip(actual, bounds)),
            "backward cylinder bounds on " + name,
        )
    save("small_sources", small_sources.run())
    w = json.loads((ASSETS / "source190537.json").read_text())
    data = source.source(w)
    d, low, hs, _, _, info = data
    need(
        info["K"] == 190537
        and info["E"] == 301994
        and info["d_bits"] == 301971
        and info["gcd_bits"] == 1,
        "retained literal source totals and reduced denominator",
    )
    need(
        len(low) == 900 and sum(h < 60 for h in hs) == 102 and max(hs) == 80681,
        "literal height partition",
    )
    path = OUTPUT / "source190537_source.pkl"
    with path.open("wb") as stream:
        pickle.dump(data, stream, protocol=5)
    (OUTPUT / "source190537.json").write_text(json.dumps(w) + "\n")
    pairs = save("source190537_source_pairs", pair_bounds.check(data, w))
    need(
        pairs["pairs_covered"] == 18152078916 and not pairs["strict_pairs"],
        "all ordinary pairs are nonstrict",
    )
    bounded = save("bounded_low", bounded_low.run(data, 60))
    counts = bounded["counts"]
    need(
        counts["presentations"] == 16444960
        and not counts.get("strict", 0)
        and not counts.get("zeros", 0),
        "full low nondegenerate bounded family",
    )
    triangles = save("triangle_low", triangle_low.run(data, 60))
    need(
        triangles["presentations"] == 171700
        and triangles["distinct_norms"] == 130307
        and triangles["zeros"]
        == triangles["strict_presentations"]
        == triangles["gap_count"]
        == 0,
        "all low canonical triangles and their distinct norm gaps",
    )
    degenerate.run(path)
    deg = read("degenerate")["counts"]
    need(
        deg["presentations"] == 110894 and deg["strict"] == deg["zeros"] == 0,
        "degenerate low two-pair combinations",
    )
    mixed_triangles.run(path)
    mixed_validation.run()
    mixed = read("mixed_triangles")
    need(
        mixed["certified"] and mixed["modular_scan"]["presentations"] == 952546651,
        "all two-low/one-high triangles",
    )
    bounded_mixed.run(path)
    bounded_mixed_validation.run()
    mixed = read("bounded_mixed")
    need(
        mixed["prime_bounds_passed"] and mixed["presentations"] == 66245513936,
        "all stated gcd-dependent bounded corrections",
    )
    projective.run(path)
    projective_validation.run()
    proj = read("projective")
    need(
        proj["certified"]
        and proj["valuation3_bound"] == 48
        and proj["refinement"]["pairs"] == 8133,
        "all one-low/two-high triangles",
    )
    counts = {}
    for h in hs:
        if h >= 400:
            counts[h] = counts.get(h, 0) + 1
    equal = sum(n * (n - 1) // 2 for n in counts.values())
    high = sum(counts.values())
    need(
        102 * (high * (high - 1) // 2 - equal) == 1834045695912,
        "projective triangle coverage",
    )
    rows = phase_union.run(path, 0, 0)
    need(
        len(rows) == 72 and sum(r["entries"] for r in rows) == 21743352,
        "complete low-anchor phase unions",
    )
    for row in rows:
        need(
            not any(
                row[k]
                for k in (
                    "zero_entries",
                    "unresolved",
                    "strict_entries",
                    "gap_candidates",
                )
            ),
            "no omitted cancellation or close distinct norms at low anchor "
            + str(row["anchor"]),
        )
    rows2 = phase_general.run(path, [0] + HIGH_ANCHORS)
    for row in rows2:
        need(
            not row["unresolved"] and not row["possible_strict"],
            "all arbitrary-anchor phase values resolved",
        )
    phase_reduce.run(path)
    reduction = read("phase_reduction")
    need(
        not reduction["certificates"]
        and reduction["counts"]
        == {
            "candidates": 848753,
            "same_label_disjoint_phases": 29,
            "ruled_out_by_full_pair_bound": 848617,
            "equal_norms": 107,
        },
        "all phase-union candidates settled with the freshly proved pair premise",
    )
    phase_aliases.run()
    aliases = read("phase_aliases")
    need(
        aliases["replays"] == 107 and len(aliases["distinct_patterns"]) == 11,
        "every final equality has a symbolic local identity",
    )
    phase_validation.run(path)
    general_validation.run(path)
    need(len({r["anchor"] for r in rows + rows2}) == 87, "87 distinct complete pencils")
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
