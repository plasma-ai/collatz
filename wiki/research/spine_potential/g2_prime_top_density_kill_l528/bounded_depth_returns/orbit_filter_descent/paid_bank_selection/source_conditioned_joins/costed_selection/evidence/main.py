"""Exact source-conditioned inverse-cost evidence.

Checks first-passage banks and conditional masses; complete smaller-source
graphs for nine stated originals; all endpoint words and ternary guards;
five unit-source family members, their full tails and finite shadow bounds;
eight signed first-clock family members; the complete one-run selector;
and the specified finite mirror repairs. Arithmetic is integer/Fraction.
Default and --quick have identical coverage. Usually below one minute and
1 GiB. Run from the repository root with uv run --no-sync python followed
by this path. Requires tools.Checker, local util/ and assets/, and the
parent owner's retained inverse_bank.py. No private input or cached result
is read. Optional --outdir writes disposable exact reports to that directory.
The proofs of the infinite assertions are prose; these checks cover only
their explicitly named finite instances, not arbitrary-H2 acquisition.
"""
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CACHE = {}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def load(name):
    spec = spec_from_file_location("costed_" + name, HERE / "util" / (name + ".py"))
    require(spec is not None and spec.loader is not None, "retained helper unavailable")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def passage():
    result = load("first_passage").checks()
    expected = ["1", "359/729", "359/729", "359/729", "1078/2187",
                "32/81", "38/81", "316/625", "62/125"]
    require([r["conditional_union_mass"] for r in result["conditioned"]] == expected,
            "exact conditional measures on the stated nine cuts")
    require(len(result["banks"]) == 28, "finite literal and slope bank domain")
    return result


def mergers():
    if "mergers" in CACHE:
        return CACHE["mergers"]
    helper = load("first_merger")
    result = dict(plus=helper.plus_tests(), controls=helper.control_tests())
    expected = json.loads((HERE / "assets/first_mergers.json").read_text())
    require([r["n"] for r in expected] == [27, 67, 5923, 10459, 13395, 60507, 92583, 247131, 263259],
            "specified first-merger fixture domain")
    actual = []
    for row in result["plus"]:
        first = row["first_record"]
        require(row["graph_vertices"] == 418334, "complete graph size")
        actual.append(dict(n=row["n"], first_join=row["first_join"], first_descent=row["first_descent"],
                           endpoint=first["r"], source_word=first["source_word"], source_odds=first["O"],
                           minimum_odds=first["minimum_A"], minimum_runs=row["minimum_run_witness"]["minimum_runs"],
                           smaller_union_vertices=row["smaller_union_vertices"],
                           complete_paid_originals=[{k:r[k] for k in ["m", "L", "A", "runs", "word", "extra_word", "extra_runs"]}
                                                   for r in row["complete_first_endpoint_bank"]["all_paid_originals"]],
                           minimum_extra_change_points=row["minimum_extra_change_points"]))
    require(actual == expected, "every complete endpoint bank and cost fixture")
    special = next(r for r in result["plus"] if r["n"] == 247131)
    paid = special["complete_first_endpoint_bank"]["all_paid_originals"]
    require(min(r["extra_runs"] for r in paid) == 9, "minimum post-pivot odd-run cost")
    require(all(r["certificate"]["unit_pivot"]["alpha"] == "2"
                and r["certificate"]["unit_pivot"]["beta"] == "1" for r in paid),
            "common canonical pivot 2n+1")
    require(all(r["certificate"]["unit_pivot"]["inverse_clock"] == 5 for r in paid),
            "canonical pivot reached at inverse clock five")
    later = next(r for r in result["plus"] if r["n"] == 263259)
    require(later["complete_first_endpoint_bank"]["pareto_costs"] == [(13, 4), (15, 3)],
            "two incomparable odd/run costs at the later fixture")
    for row in later["complete_first_endpoint_bank"]["all_paid_originals"]:
        pivot = row["certificate"]["unit_pivot"]
        expected_pivot = ("32", "35", 13) if row["m"] == 219135 else ("16", "17", 12)
        require((pivot["alpha"], pivot["beta"], pivot["inverse_clock"]) == expected_pivot,
                "both canonical later-source pivots")
    for row in (special, later):
        require((row["first_record"]["depth"], row["first_record"]["complete_envelope"]) == (2, 6),
                "complete depth-two present-domination envelope")
    CACHE["mergers"] = result
    return result


def units():
    if "units" in CACHE:
        return CACHE["units"]
    helper = load("unit_reserve")
    families = [helper.family(v) for v in [1, 2, 3, 4, 5]]
    require([(r["a"], r["n"], r["m"]) for r in families[:3]] ==
            [(2, 67, 59), (6, 5923, 4159), (16, 661927411, 515964927)],
            "specified unit-family witnesses")
    require([len(r["trajectory"]) for r in families] == [20, 28, 216, 333, 1069],
            "complete cycle-tail vertex counts")
    require(all((r["pd_checks"][0]["depth"], r["pd_checks"][0]["D"],
                 r["pd_checks"][1]["depth"], r["pd_checks"][1]["D"]) == (2, 6, 1, 3)
                for r in families), "full-tail pd values for five unit examples")
    thresholds = helper.finite_shadow_thresholds()
    require([(r["J"], r["B"], r["tau"], r["cmin"], r["sufficient_v"]) for r in thresholds] ==
            [(0, 2, 0, "1", 2), (1, 3, 2, "1", 3), (2, 5, 2, "1", 5),
             (3, 7, 5, "1", 6), (4, 11, 6, "1", 8), (5, 17, 6, "1", 9),
             (6, 26, 7, "1", 10), (7, 39, 41, "1/4096", 42),
             (8, 59, 41, "1/4096", 42), (9, 89, 42, "1/4096", 44),
             (10, 134, 44, "1/4096", 45)], "specified finite-shadow sufficient thresholds")
    strengthened = []
    for row in families:
        for j in [0, 1, 2]:
            if row["v"] >= thresholds[j]["sufficient_v"]:
                strengthened.append(dict(v=row["v"], J=j,
                    check=helper.no_bounded_payment(row["n"], 3, 2 + row["v"] + j)))
    native = []
    for v in range(1, 5):
        n = 1 + 2 * 3**v
        m = (2*n + 1)//3
        require(0 < m < n and helper.step(m, 3, -1) == n, "minus-map unit reserve fails")
        native.append(dict(q=3, c=-1, v=v, n=n, m=m))
        n = 1 + 2 * 5**v
        native.append(dict(q=5, c=1, v=v, n=n,
                           reserve_check=helper.no_bounded_payment(n, 0, v, 5, 1)))
    result = dict(families=families, boundary=helper.boundary(),
                  finite_shadow_thresholds=thresholds, strengthened_checks=strengthened, native=native)
    CACHE["units"] = result
    return result


def first_clock():
    helper = load("first_clock")
    families = [helper.family(v, c) for c in [1, -1] for v in [1, 2, 3, 4]]
    require(all(r["future_status"] == "complete 1,2 tail" for r in families if r["c"] == 1),
            "complete tails for four positive first-clock examples")
    controls = []
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        for v in range(1, 5):
            for u in [1, 7, 11, 17]:
                if u % q:
                    n = q**v * u
                    controls.append(dict(q=q, c=c, n=n, nodes=helper.finite_reserve_check(n, q, c)))
    return dict(families=families, controls=controls)


def selector():
    helper = load("run_selector")
    banks = mergers()
    rows = [helper.actual_test(r["n"]) for r in banks["plus"]]
    require([r["first_one_run"] for r in rows] == [59, 0, 0, 8, 1, 30, 10, 10, 25],
            "exact first one-run or zero-length hits")
    for row, bank in zip(rows, banks["plus"]):
        t = bank["first_join"]
        require(bool(row["cuts"][t]["outputs"]) == (bank["minimum_run_witness"]["minimum_runs"] <= 1),
                "one-run selector agrees with independent complete graph")
    unit_tests = []
    for row in units()["families"]:
        outputs = helper.select(row["n"], row["n"])
        require(any(x["m"] == row["m"] and x["A"] == row["a"] for x in outputs),
                "unchanged-source selector acquires the displayed family ancestor")
        unit_tests.append(dict(v=row["v"], n=row["n"], outputs=outputs))
    controls = []
    for q, c, n, orbit in [(3, -1, 5, [5, 7, 10]),
                           (3, -1, 17, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
                           (5, 1, 5, [5, 13, 33, 83, 208, 104, 52, 26]),
                           (5, 1, 17, [17, 43, 108, 54, 27, 68, 34])]:
        for x in orbit:
            require(not helper.select(n, x, q, c), "native one-run banks have no payment")
        controls.append(dict(q=q, c=c, n=n, orbit=orbit, one_run_paid=False))
    return dict(actual=rows, units=unit_tests, controls=controls)


def mirrors():
    result = load("mirror_repairs").checks()
    require([r["first_hit"]["t"] if r["first_hit"] else None for r in result["one_extra"]] ==
            [22, 28, 35, None], "specified later-position repair outcomes")
    require(result["first_descent"] == 50 and len(result["large_source_trajectory"]) == 303,
            "complete large mirror-avoidance trajectory")
    require(all(trial.get("paid") is False for row in result["mixed_repair"] for trial in row["trials"]),
            "specified finite mixed-odd ceilings do not pay")
    return result


JOBS = {"passage": passage, "mergers": mergers, "units": units,
        "first_clock": first_clock, "selector": selector, "mirrors": mirrors}


def run(parts=None, outdir=None):
    checker = Checker()
    for name in (JOBS if parts is None else parts):
        try:
            result = JOBS[name]()
            if outdir is not None:
                outdir.mkdir(parents=True, exist_ok=True)
                (outdir / (name + ".json")).write_text(json.dumps(result, indent=2) + "\n")
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


def main():
    parser = evidence_parser(__doc__ or "")
    parser.add_argument("--outdir", type=Path)
    args = parser.parse_args()
    return run(outdir=args.outdir)


if __name__ == "__main__":
    raise SystemExit(main())
