"""Exact finite evidence for affine returns and half-output depth limits.

Checks terminal-power source families, complete finite affine palettes and
return dictionaries, eight fixed ordinary recoding fixtures, full envelopes,
two clean density fixtures, and native cycles. Integer/Fraction arithmetic.
Family domains are center five with j=2..6 and center seventeen with j=1,2.
Return dictionaries use centers 1,5,17 and lengths 1..16; the two-map
palette uses every pair of words with both lengths 1..5. Exact ordinary
recoding inputs are retained in assets/fixtures.json.
Default and --quick have identical coverage, typically within one minute
and 1 GiB. Requires tools.Checker, local util/ and retained assets/ only.
Run from the repository root using uv run --no-sync python and this path.
Optional --outdir writes disposable JSON. No success cache is consumed.
All theorem checks remain active under python -O. Infinite conclusions use
the accompanying proofs; ordinary infinite realization is not checked.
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
    key = "affine_return_" + name
    if key not in sys.modules:
        spec = spec_from_file_location(key, HERE / "util" / (name + ".py"))
        require(spec is not None and spec.loader is not None, "local helper unavailable")
        module = module_from_spec(spec)
        sys.modules[key] = module
        spec.loader.exec_module(module)
    return sys.modules[key]


def fixtures():
    return json.loads((HERE / "assets/fixtures.json").read_text())


def palette():
    result = load("ordinary").palette_tests()
    expected = fixtures()["palette"]
    require({k:result[k] for k in expected} == expected, "complete five-step palette")
    return result


def half_one():
    result = load("ordinary").mixed_return_tests()
    require(result["fixtures"] == fixtures()["half_one"], "all four offset-one ordinary witnesses")
    return result


def half_five():
    result = load("offsets").mixed_center_five_tests()
    require(result["fixtures"] == fixtures()["half_five"], "all four offset-five ordinary witnesses")
    require(result["fixtures"][2]["returns"][-1]["actual_full_D"] == 10,
            "finite prefix must not imply the infinite-language envelope bound")
    return result


def families():
    result = load("offsets").family_tests()
    require(result == fixtures()["terminal_families"], "all terminal powers and output depth witnesses")
    return result


def returns():
    result = load("offsets").center_return_tests()
    expected = fixtures()["center_returns"]
    # JSON object keys are strings; the mathematical center labels are integers.
    result = json.loads(json.dumps(result))
    require(result == expected, "all center-return counts and first mixed witnesses")
    return result


def two_offsets():
    result = load("offsets").two_offset_counterexample()
    require(result == fixtures()["two_offsets"], "two-offset counterexample")
    return result


def native():
    return dict(inverse=load("ordinary").native_tests(), adapted=load("offsets").native_tests())


JOBS = {"terminal_power_families":families, "half_one_recoding":half_one,
        "half_five_recoding":half_five, "complete_return_dictionary":returns,
        "bounded_palette":palette, "two_offset_counterexample":two_offsets,
        "finite_old_depth_family":lambda:load("ordinary").depth_transfer_tests(),
        "clean_density_fixtures":lambda:load("ordinary").density_tests(),
        "native_controls":native}


def run(outdir=None, parts=None):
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
    return run(args.outdir)


if __name__ == "__main__":
    raise SystemExit(main())
