"""Exact evidence for clean rises, peak barriers and actual mixed selection.

Checks L11813-L11816 on their stated finite domains: small least roots and
signed families; complete smaller-source unions and full pd envelopes for
77671 and 94959; three fixed-target and five whole-source minimum peaks;
48 native unit-shadow domains, six paid unit-family members, 16 pre-descent
peak domains, and native cycle controls. Integer/Fraction arithmetic only.
The default and --quick have identical coverage, normally under one minute
and 1 GiB. Requires tools.Checker and local util/ and assets/ only.
Run from the repository root with uv run --no-sync python and this path.
Optional --outdir writes disposable JSON there. No success cache is read.
Every failed obligation exits nonzero, including under python -O. Infinite
conclusions rely on the accompanying proofs; no H2 acquisition is asserted.
"""

from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def load(name):
    key = "whole_source_" + name
    if key in sys.modules:
        return sys.modules[key]
    spec = spec_from_file_location(key, HERE / "util" / (name + ".py"))
    require(spec is not None and spec.loader is not None, "local helper unavailable")
    module = module_from_spec(spec)
    sys.modules[key] = module
    spec.loader.exec_module(module)
    return module


def fixtures():
    return json.loads((HERE / "assets/fixtures.json").read_text())


def roots():
    helper = load("roots")
    result = helper.root_checks()
    actual = [{k:r[k] for k in ["q", "c", "n", "target", "t", "depth", "D", "full_pd"]}
              for r in result["complete_small_roots"]]
    require(actual == fixtures()["small_roots"], "all named least-target roots and depth envelopes")
    result["affine_checks"] = helper.audit_lemmas()
    require(result["affine_checks"]["checked_source_clocks"] == 20480,
            "exact last-gap and height test domain")
    result["native_controls"] = helper.native_minimum_controls()
    return result


def checkpoints():
    result = load("roots").recurrence_fixtures()
    actual = [{k:r[k] for k in ["V", "ternary_digits", "proposed_budget",
                                "clean_full_pd_count", "pd_clocks", "source_exhaustion_clock"]}
              | {"n":r["root"]["n"], "target":r["root"]["target"], "t":r["root"]["t"]}
              for r in result]
    require(actual == fixtures()["recurrence"], "every named full-pd checkpoint")
    require([(r["root"]["first_smaller_join"], r["root"]["first_descent"]) for r in result]
            == [(105,105), (91,91)], "first smaller joins are exactly the specified descents")
    require(result[0]["clean_full_pd_count"] > result[0]["proposed_budget"],
            "strict checkpoint-budget counterexample")
    return result


def mixed():
    result = load("mixed").checks()
    actual = [{k:r["selection"]["certificate"][k] for k in
               ["n", "t", "r", "m", "L", "A", "extra", "word", "peak"]}
              for r in result["successful"]]
    require(actual == fixtures()["endpoint_minima"], "all three exact endpoint minimum peaks")
    actual = [{k:r["certificate"][k] for k in ["n", "t", "m", "L", "A", "word"]}
              | {"joint_peak":r["joint_peak"]} for r in result["whole_source"]]
    require(actual == fixtures()["whole_source_minima"], "all five exact whole-source minimum peaks")
    require([r["greedy_other_fork"]["values"][-1] for r in result["successful"][1:]]
            == [2468523,592335], "both repaired greedy paths reach nonpaid ternary leaves")
    return result


def peaks():
    load("mixed")
    result = load("peaks").checks()
    require(len(result["prefix_tests"]) == 48 and len(result["before_descent_tests"]) == 16,
            "complete specified peak test domains")
    require(sum(r["excludes_paid_paths_under_cap"] for r in result["prefix_tests"]) == 27,
            "all predicted native peak exclusions")
    sixth = result["paid_family"][-1]
    require((sixth["v"],sixth["B"],sixth["a"]) == (6,243,416), "sixth exact paid family member")
    require((sixth["full_depth_envelope"],sixth["full_depth_envelope_next"]) == (6,3),
            "full-future shallow pd at the sixth source and its next point")
    require(result["before_descent_tests"][-1]["excludes_all_paid_joins_at_t_less_than_4"],
            "sixth member excludes every pre-descent join under the relative peak three")
    return result


def negative_controls():
    helper = load("mixed")
    load("peaks")
    trials = [lambda: helper.certificate(10,0,3,1,[11]),
              lambda: helper.certificate(10,0,3,1,[10]),
              lambda: load("peaks").shadow_prefix_check(8,1,2)]
    for trial in trials:
        try:
            trial()
        except (AssertionError,RuntimeError):
            pass
        else:
            raise RuntimeError("invalid certificate accepted")
    return {"rejected_invalid_inputs":len(trials)}


JOBS = {"least_roots_and_guards":roots, "complete_checkpoint_fixtures":checkpoints,
        "mixed_minimum_peaks":mixed, "unit_shadow_peak_bounds":peaks,
        "negative_controls":negative_controls}


def run(outdir=None, parts=None):
    checker = Checker()
    for name in (JOBS if parts is None else parts):
        try:
            result = JOBS[name]()
            if outdir is not None:
                outdir.mkdir(parents=True,exist_ok=True)
                (outdir / (name + ".json")).write_text(json.dumps(result,indent=2) + "\n")
        except Exception as error:
            checker.check(name,False,str(error))
        else:
            checker.check(name,True)
    return checker.finish()


def main():
    parser = evidence_parser(__doc__ or "")
    parser.add_argument("--outdir",type=Path)
    args = parser.parse_args()
    return run(args.outdir)


if __name__ == "__main__":
    raise SystemExit(main())
