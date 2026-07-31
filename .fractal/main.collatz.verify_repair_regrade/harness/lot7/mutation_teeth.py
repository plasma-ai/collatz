#!/usr/bin/env python3
"""Fresh source mutations for the four frozen L583 evidence legs.

Three legs must reject a wrong expected boundary.  The ceiling leg is expected
to expose the pinned defect: it merely prints a false comparison and exits 0.
The audit succeeds only on precisely that 3-killed/1-escaped pattern.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path


def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    if text.count(old) != 1:
        raise RuntimeError(f"{path.name}: expected one mutation site, got {text.count(old)}")
    path.write_text(text.replace(old, new))


def run(python: Path, root: Path, name: str) -> tuple[int, str]:
    proc = subprocess.run(
        [str(python), str(root / name)],
        cwd=root,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    tail = "\n".join(proc.stdout.splitlines()[-12:])
    print(f"--- {name} EXIT {proc.returncode}")
    print(tail)
    return proc.returncode, proc.stdout


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--python", type=Path, required=True)
    ap.add_argument("--evidence", type=Path, required=True)
    args = ap.parse_args()
    python = args.python.resolve()
    evidence = args.evidence.resolve()

    killed = 0
    escaped = 0
    with tempfile.TemporaryDirectory(prefix="lot7_mutation_") as td:
        root = Path(td)
        for src in evidence.iterdir():
            if src.is_file():
                shutil.copy2(src, root / src.name)

        # A small-rung terminal anchor: the plateau leg has an actual tooth.
        replace_once(
            root / "plateau_all_rungs.py",
            'a84["prefix_exact_c_mid"] == 208)',
            'a84["prefix_exact_c_mid"] == 209)',
        )
        rc, out = run(python, root, "plateau_all_rungs.py")
        if rc != 0 and "FAIL" in out:
            killed += 1
            print("TOOTH plateau_anchor KILLED")
        else:
            print("TOOTH plateau_anchor UNEXPECTED_ESCAPE")

        # The intercept-composition leg has a real aggregate FAIL list.
        replace_once(
            root / "intercept_uniform.py",
            "fires and b_max >= hp - 4,",
            "fires and b_max > hp + 1000000,",
        )
        rc, out = run(python, root, "intercept_uniform.py")
        if rc != 0 and "FAIL" in out:
            killed += 1
            print("TOOTH intercept_ceiling KILLED")
        else:
            print("TOOTH intercept_ceiling UNEXPECTED_ESCAPE")

        # Make the d=0 equality boundary falsely strict.
        replace_once(
            root / "defect_tolerant.py",
            "longest >= L // (d + 1))",
            "longest > L // (d + 1))",
        )
        rc, out = run(python, root, "defect_tolerant.py")
        if rc != 0 and "FAIL" in out:
            killed += 1
            print("TOOTH defect_pigeonhole KILLED")
        else:
            print("TOOTH defect_pigeonhole UNEXPECTED_ESCAPE")

        # Remove the 478243-bit last rung so this mutation tests the same
        # ungated third-point comparison without paying for unrelated output.
        ceiling = root / "ceiling_exact_points.py"
        text = ceiling.read_text()
        text = text.replace(
            '    "(176251,111202)": (176251, 111202, 301994, 190537),\n',
            "",
        )
        ceiling.write_text(text)
        replace_once(ceiling, "sh == 125758", "sh == 125759")
        rc, out = run(python, root, "ceiling_exact_points.py")
        if rc == 0 and "match: shifted False, prefix True" in out:
            escaped += 1
            print("TOOTH ceiling_exact_point ESCAPED_FALSE_COMPARISON")
        else:
            print("TOOTH ceiling_exact_point UNEXPECTED_RESULT")

    print(
        "LOT7_MUTATION_AUDIT "
        f"killed={killed} escaped={escaped} "
        "failing_input=wrong_expected_ceiling_125759"
    )
    return 0 if (killed, escaped) == (3, 1) else 1


if __name__ == "__main__":
    raise SystemExit(main())
