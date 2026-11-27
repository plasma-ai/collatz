"""Complete finite checks for weighted cofactor content and its source gap.

Run from the repository root with uv run --no-sync python at this path.
Regenerates all 13 degree-filtered probes with unchanged original coverage,
then exact transport, complete content, weighted bases, source-zero kernels,
trace families, perturbations, all 512 literal guards and two nested stages.
Python integers, Fraction and python-flint; deterministic, one CPU, normally
several minutes. No quick subset. Logs and generated JSON go to output/.
No infinite source-selection theorem, GE exclusion or unrestricted H2 cover
is checked. Formal extensions never extend a held original's literal guard.
"""

from __future__ import annotations
import contextlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
PRIOR = HERE.parents[2] / "evidence" / "filtered"


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--output-dir", type=Path, default=HERE / "output")
    args = parser.parse_args()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    checker = Checker()
    names = (
        "joint_context",
        "filtration",
        "pairing",
        "normal_chain",
        "fixed_bank",
        "residue_repairs",
        "literal_blocks",
        "state_determinants",
        "positive_values",
        "prime_rows",
        "nonlinear_rows",
        "elimination",
        "retained_witnesses",
    )
    with TemporaryDirectory(prefix="fresh-", dir=output) as temporary:
        work = Path(temporary)
        filtered = work / "filtered"
        filtered.mkdir()
        for name in names:
            log = output / (name + ".log")
            command = [sys.executable]
            if sys.flags.optimize:
                command += ["-" + "O" * sys.flags.optimize]
            command += [str(PRIOR / "probes" / (name + ".py")), str(filtered)]
            with log.open("w") as stream:
                result = subprocess.run(
                    command, stdout=stream, stderr=subprocess.STDOUT, check=False
                )
            if not checker.check(
                "filtered " + name, result.returncode == 0, log.read_text()[-4000:]
            ):
                return checker.finish()
        declared = runpy.run_path(str(PRIOR / "main.py"))["declared_coverage"]
        if not checker.check("unchanged degree-128 coverage", declared(filtered)):
            return checker.finish()
        os.environ["WEIGHTED_CONTENT_OUTPUT"] = str(work)
        from util import checks

        stages = (
            "common",
            "transport",
            "cumulative",
            "trace_family",
            "lattice",
            "literal_controls",
            "weighted_basis",
            "evaluation_kernel",
            "exterior",
            "boolean_content",
            "nested_trace",
            "full_content",
        )
        counts = {}
        for name in stages:
            checks.CHECKER = Checker(quiet=True)
            log = output / (name + ".log")
            saved_argv = sys.argv
            sys.argv = [name, "ABD"] if name == "common" else [name]
            try:
                with log.open("w") as stream, contextlib.redirect_stdout(stream):
                    runpy.run_path(
                        str(HERE / "util" / (name + ".py")), run_name="__main__"
                    )
                    print(checks.CHECKER.summary())
                passed = checks.CHECKER.passed
                detail = log.read_text()[-4000:]
            except (Exception, SystemExit) as error:
                passed = False
                detail = f"{type(error).__name__}: {error}"
            finally:
                sys.argv = saved_argv
            if not checker.check(name, passed, detail):
                return checker.finish()
            counts[name] = checks.CHECKER.summary()
        for file in work.glob("*.json"):
            shutil.copyfile(file, output / file.name)
        (output / "coverage.json").write_text(
            json.dumps(
                {
                    "filtered_probes": names,
                    "weighted_stages": counts,
                    "unchanged_original_coverage": [29, 44],
                    "infinite_selection_proved": False,
                },
                indent=2,
            )
            + "\n"
        )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
