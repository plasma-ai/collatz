#!/usr/bin/env python3
"""Stage M numerical certificate for nine-row independence at large cutoff.

Rebuilds the integer cost kernel, the degree-512 trigonometric majorant,
the four rotation laws, the Fourier upper bounds, the residual direct
averages, and the independent audit. A passing run means those numerical
checks hold. It does not verify the earlier reductions in stages C-L, and
it does not prove L11447.

Full command, from the repository root:

    uv run --no-sync python wiki/research/models_computation/nine_row_independence_l11447/evidence/main.py

The default run is the full check and takes about half a minute. `--quick`
skips the independent audit. Arithmetic is integer and rational, with a
floating-point diagnostic inside the audit that is not used as a
certificate. Inputs are the weight files and `poly.txt` under `assets/`.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
UTIL = HERE / "util"
ASSETS = HERE / "assets"

SCRIPTS = ("kernM", "fourM", "polyM", "boundM", "directM", "auditM")
QUICK_SCRIPTS = ("kernM", "fourM", "polyM", "boundM", "directM")
WEIGHTS = [
    f"{prefix}{m}-{s}{suffix}.txt"
    for m in (4, 12)
    for s in (1, 3)
    for prefix, suffix in [("w", "")]
    + [("r", "-" + str(q)) for q in (11, 13, 17, 19, 23)]
]
UTIL_INPUTS = ("means9.py", "signK.py") + tuple(f"{name}.py" for name in SCRIPTS)
ASSET_INPUTS = ("poly.txt",) + tuple(WEIGHTS)

BOUND_LINES = (
    "4 1 orders 38560 fallback 283 largest 3960 spectral peak (billionths, N) (777558036, 285)",
    "4 3 orders 38560 fallback 296 largest 4032 spectral peak (billionths, N) (777299395, 207)",
    "12 1 orders 24512 fallback 214 largest 3360 spectral peak (billionths, N) (771802989, 880)",
    "12 3 orders 24512 fallback 218 largest 3360 spectral peak (billionths, N) (773874559, 1728)",
)
DIRECT_LINES = (
    "4 1 tests 6398 orders 283 peak (776899, 25, 256) failures 0",
    "4 3 tests 6856 orders 296 peak (777354, 11, 144) failures 0",
    "12 1 tests 1102 orders 214 peak (777470, 23, 600) failures 0",
    "12 3 tests 1118 orders 218 peak (777172, 13, 320) failures 0",
)
AUDIT_LINES = (
    "4 1 spectrum entries 100883 orders 38560 by polynomial 38277 direct gaps 6398 peak ppm 776899",
    "4 3 spectrum entries 100883 orders 38560 by polynomial 38264 direct gaps 6856 peak ppm 777354",
    "12 1 spectrum entries 10163 orders 24512 by polynomial 24298 direct gaps 1102 peak ppm 777470",
    "12 3 spectrum entries 10163 orders 24512 by polynomial 24294 direct gaps 1118 peak ppm 777172",
)


def _copy_inputs(work: Path) -> None:
    for name in UTIL_INPUTS:
        shutil.copy2(UTIL / name, work / name)
    for name in ASSET_INPUTS:
        shutil.copy2(ASSETS / name, work / name)


def _run_script(work: Path, name: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-B", f"{name}.py"],
        cwd=work,
        text=True,
        capture_output=True,
        check=False,
    )


def main() -> int:
    parser = evidence_parser(__doc__)
    args = parser.parse_args()
    checker = Checker()
    scripts = QUICK_SCRIPTS if args.quick else SCRIPTS

    missing = [name for name in UTIL_INPUTS if not (UTIL / name).is_file()]
    missing += [name for name in ASSET_INPUTS if not (ASSETS / name).is_file()]
    checker.check("declared inputs are present", not missing, ", ".join(missing))
    if missing:
        return checker.finish()

    outputs: dict[str, str] = {}
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        _copy_inputs(work)
        for name in scripts:
            proc = _run_script(work, name)
            text = (proc.stdout or "") + (proc.stderr or "")
            outputs[name] = proc.stdout or ""
            checker.check(
                f"{name} exits 0",
                proc.returncode == 0,
                text[-400:],
            )
            if proc.returncode != 0:
                return checker.finish()

    kern = outputs["kernM"]
    checker.check("kernM reports PASS", "PASS" in kern.splitlines())
    checker.check(
        "kernM upper peaks stay below the Stage M tail bound",
        "upper peaks (777371, 62) (703594, 121)" in kern,
        kern,
    )

    poly = outputs["polyM"]
    checker.check("polyM reports PASS", "PASS" in poly.splitlines())
    checker.check(
        "polyM grid margin exceeds the curvature allowance",
        "grid lower margin in billionths and node 500001 19864 curvature allowance 25000"
        in poly,
        poly,
    )

    four = outputs["fourM"]
    checker.check("fourM reports PASS", "PASS" in four.splitlines())

    bound = outputs["boundM"]
    for line in BOUND_LINES:
        checker.check(f"boundM {line.split()[0]} {line.split()[1]} counts", line in bound, bound)

    direct = outputs["directM"]
    checker.check("directM reports PASS", "PASS" in direct.splitlines())
    for line in DIRECT_LINES:
        checker.check(
            f"directM {line.split()[0]} {line.split()[1]} residual gaps",
            line in direct,
            direct,
        )
    checker.check(
        "every residual direct mean stays below 7/9",
        all(peak * 9 < 7_000_000 for peak in (776899, 777354, 777470, 777172)),
    )

    if not args.quick:
        audit = outputs["auditM"]
        checker.check("auditM reports PASS", "PASS" in audit.splitlines())
        for line in AUDIT_LINES:
            checker.check(
                f"auditM {line.split()[0]} {line.split()[1]} independent counts",
                line in audit,
                audit,
            )

    if args.quick:
        print("quick run: independent audit skipped")
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
