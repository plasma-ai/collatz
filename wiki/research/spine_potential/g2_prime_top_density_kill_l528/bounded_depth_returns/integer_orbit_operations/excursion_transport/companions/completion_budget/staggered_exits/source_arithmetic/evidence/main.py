"""Exact finite evidence for original-source charge and guarded ancestors.

Run: uv run --no-sync python -O <this evidence/main.py>.
Full default: paired ordinary charges, complete bounded-price inverse trees,
four literal repairs and canonical normalization diagnostics. Integer/Fraction
arithmetic, seconds on one CPU; no infinite-source or exit supplier is checked.
"""
import contextlib
import importlib.util
import io
import json
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    modules = (
        ("paired_charge", "paired_charge_checks.json", "complete ordinary paired charge controls"),
        ("guard_ancestors", "guard_ancestor_checks.json", "full declared guarded inverse tests"),
        ("normalization", "paired_completion_probe.json", "nine canonical closure diagnostics"),
    )
    for module_name, filename, label in modules:
        try:
            spec = importlib.util.spec_from_file_location(module_name, HERE/"util"/(module_name+".py"))
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            with contextlib.redirect_stdout(io.StringIO()) as stream:
                module.main()
            (output/(module_name+".txt")).write_text(stream.getvalue())
            actual = json.loads((output/filename).read_text())
            retained = json.loads((HERE/"assets"/filename).read_text())
            if not checker.check(label+" and exact retained witnesses", actual == retained):
                return checker.finish()
            if hasattr(module, "CHECKER"):
                if not checker.check(label+" internal obligations", module.CHECKER.passed):
                    return checker.finish()
            if hasattr(module, "POLE"):
                if not checker.check(label+" shared literal-word obligations", module.POLE.CHECKER.passed):
                    return checker.finish()
        except Exception as exc:
            checker.check(label, False, repr(exc))
            return checker.finish()
    guards = json.loads((output/"guard_ancestor_checks.json").read_text())
    checker.check("complete finite domain and inverse-state count",
        [r["peak"] for r in guards["capacities"]] == [4,8,16,32,64,128,256]
        and [r["root"] for r in guards["acquired"]] == [7,11,19,25,31,47,79,101,334,451,767,760]
        and [r["s"] for r in guards["repairs"]] == [89,191,293,395]
        and sum(r["states"] for r in guards["capacities"]+guards["acquired"]) == 4424)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
