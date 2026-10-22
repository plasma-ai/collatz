"""Rerun each deliberate mutation and require its exact failure diagnostic.

Run: python -I run_controls.py
The checker runs normally and under -O before the controls. Every control is
then run in both modes and must exit 1 at its named mathematical predicate.
No cached results are read. No repository or third-party package is imported.
"""

import sys
from pathlib import Path

sys.dont_write_bytecode = True
_runtime_roots = (Path(sys.base_prefix).resolve(), Path(sys.prefix).resolve())
sys.path[:] = [
    value for value in sys.path
    if value and any(Path(value).resolve().is_relative_to(root)
                     for root in _runtime_roots)
]

import subprocess


DIAGNOSTICS = {
    "branch": "branch-exponent control",
    "depth": "extra-depth control",
    "recurrence": "negative R recurrence",
    "run_index": "negative Q recurrence / preceding-run index",
    "coverage": "pattern coverage count",
    "ray": "ray fails actual integral entrance",
    "width": "width bound at K=1, A=2",
    "width_maximum": "exact width maximum key",
    "endpoint": "universal endpoint control",
    "bridge_domain": "trivial word cannot give strict A<2K",
    "cyclic_run": "cyclic box transfer",
}

CENSUS_DIAGNOSTICS = {
    "rotation": "raw-preimage rotation word",
    "conductor": "full-conductor rejection",
    "large_depth": "large-m depth predicate",
    "relaxation": "relaxation is not actual conductor",
}


def main():
    program = Path(__file__).with_name("independent_checks.py")
    for optimized in (False, True):
        command = [sys.executable, "-I"] + (["-O"] if optimized else []) + [str(program)]
        baseline = subprocess.run(command, capture_output=True, text=True, timeout=45)
        if baseline.returncode or "INDEPENDENT CHECKS PASS" not in baseline.stdout:
            raise RuntimeError(f"baseline failed (optimized={optimized}): {baseline.stderr}")
        print(f"baseline optimized={optimized}: pass")
        for name, diagnostic in DIAGNOSTICS.items():
            result = subprocess.run(command + ["--control", name], capture_output=True,
                                    text=True, timeout=45)
            expected = "CHECK FAILED: " + diagnostic
            if result.returncode != 1 or result.stderr.strip() != expected:
                raise RuntimeError(
                    f"control {name} failed to reach its predicate: "
                    f"code={result.returncode}, stderr={result.stderr!r}"
                )
            print(f"control {name} optimized={optimized}: rejected at {diagnostic}")
    program = Path(__file__).with_name("census_checks.py")
    for optimized in (False, True):
        command = [sys.executable, "-I"] + (["-O"] if optimized else []) + [str(program)]
        baseline = subprocess.run(command, capture_output=True, text=True, timeout=45)
        if baseline.returncode or "ALL FULL-CENSUS FIGURES REPRODUCED" not in baseline.stdout:
            raise RuntimeError(f"census baseline failed (optimized={optimized}): {baseline.stderr}")
        print(f"census baseline optimized={optimized}: pass")
        for name, diagnostic in CENSUS_DIAGNOSTICS.items():
            result = subprocess.run(command + ["--control", name], capture_output=True,
                                    text=True, timeout=45)
            expected = "CHECK FAILED: " + diagnostic
            if result.returncode != 1 or result.stderr.strip() != expected:
                raise RuntimeError(
                    f"census control {name} failed to reach its predicate: "
                    f"code={result.returncode}, stderr={result.stderr!r}"
                )
            print(f"census control {name} optimized={optimized}: rejected at {diagnostic}")
    print("ALL 30 FAILURE CONTROLS REJECTED; ALL FOUR BASELINES PASS")


if __name__ == "__main__":
    main()
