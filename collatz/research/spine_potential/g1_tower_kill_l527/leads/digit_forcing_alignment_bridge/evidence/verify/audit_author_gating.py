#!/usr/bin/env python3
"""Reproduce four green-after-corruption defects on the pinned bridge evidence.

Pass the extracted ``evidence`` directory.  The program works only in temporary
copies.  Exit zero means every advertised author result was changed while the
corresponding driver still reported aggregate success; a repaired gate makes
this reproducer exit nonzero.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def patch_once(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    if text.count(old) != 1:
        raise RuntimeError(f"expected one patch site in {path.name}: {old!r}")
    path.write_text(text.replace(old, new, 1))


def run(script: Path, *args: str, timeout: int = 240) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script), *args],
        cwd=script.parent,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
        check=False,
    )


def require_green(label: str, proc: subprocess.CompletedProcess[str]) -> None:
    if proc.returncode != 0 or "FAILURES=0" not in proc.stdout and "PASS bridge_driver" not in proc.stdout:
        raise RuntimeError(
            f"{label}: mutation did not remain green (rc={proc.returncode})\n"
            f"stdout:\n{proc.stdout}\nstderr:\n{proc.stderr}"
        )


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("usage: audit_author_gating.py EXTRACTED_EVIDENCE_DIR")
    source = Path(sys.argv[1]).resolve()
    required = {
        "bridge_driver.py",
        "dictionary_deficit_driver.py",
        "deficit_trend.py",
        "r2_wedge_driver.py",
    }
    missing = sorted(name for name in required if not (source / name).is_file())
    if missing:
        raise SystemExit(f"missing frozen author artifacts: {missing}")

    with tempfile.TemporaryDirectory(prefix="mplusn-gating-") as temp:
        root = Path(temp)

        # 1. Reduce the actual abstract-word sample from 24 to 23.  The driver
        # still hardcodes scope.abstract_words=24 and emits aggregate PASS.
        bdir = root / "bridge"
        shutil.copytree(source, bdir)
        patch_once(bdir / "bridge_driver.py", "for _ in range(24):", "for _ in range(23):")
        bout = bdir / "mutated.json"
        bp = run(bdir / "bridge_driver.py", str(bout))
        require_green("bridge scope", bp)
        bmatch = re.search(r"abstract_runs=(\d+)", bp.stdout)
        bjson = json.loads(bout.read_text())
        first_detail = bjson["checks"][0]["detail"]
        if not bmatch or int(first_detail["words"]) != 23 or bjson["scope"]["abstract_words"] != 24:
            raise RuntimeError("bridge mutation did not reach the claimed scope/result path")
        print(
            "DEFECT REPRODUCED bridge: 23 actual abstract words, "
            f"abstract_runs={bmatch.group(1)}, hardcoded scope=24, aggregate PASS"
        )

        # 2. Reduce the exact exhaustive ceiling from length 14 to 13.  The
        # evidence page promises length <=14 / 32,766 words, but all 32 checks
        # remain green at the smaller scope.
        ddir = root / "dictionary"
        shutil.copytree(source, ddir)
        patch_once(
            ddir / "dictionary_deficit_driver.py",
            "FORMULA_NMAX = 14",
            "FORMULA_NMAX = 13",
        )
        dout = ddir / "mutated.json"
        dp = run(ddir / "dictionary_deficit_driver.py", str(dout))
        require_green("dictionary scope", dp)
        if '"words": 16382' not in dp.stdout or "CHECKS=32 FAILURES=0" not in dp.stdout:
            raise RuntimeError("dictionary mutation did not change the advertised census")
        print(
            "DEFECT REPRODUCED dictionary: exhaustive ceiling 13, "
            "words=16382 instead of 32766, CHECKS=32 FAILURES=0"
        )

        # 3. Corrupt the first displayed deficit table by +1.  deficit_trend
        # has no check or failure exit at all, so the false table still rc=0.
        tdir = root / "trend"
        shutil.copytree(source, tdir)
        patch_once(
            tdir / "deficit_trend.py",
            "    dh = flog(Ot) - t - L\n    print(\"%3d %11d",
            "    dh = flog(Ot) - t - L + 1\n    print(\"%3d %11d",
        )
        tp = run(tdir / "deficit_trend.py", "20")
        if tp.returncode != 0 or "  1          32          32         -18" not in tp.stdout:
            raise RuntimeError(
                f"trend mutation did not remain silently green (rc={tp.returncode})\n{tp.stdout}"
            )
        if "FAIL" in tp.stdout:
            raise RuntimeError("trend unexpectedly acquired a content failure gate")
        print("DEFECT REPRODUCED trend: block-1 delta -18 instead of -19, rc=0, no FAIL channel")

        # 4. Reduce the endpoint audit from 12 blocks to 11.  Every one of the
        # 20 checks remains green and the sign-site tally silently becomes 11.
        rdir = root / "r2"
        shutil.copytree(source, rdir)
        patch_once(rdir / "r2_wedge_driver.py", "BLOCKS_AUDIT = 12", "BLOCKS_AUDIT = 11")
        rout = rdir / "mutated.json"
        rp = run(rdir / "r2_wedge_driver.py", str(rout))
        require_green("R2 scope", rp)
        rjson = json.loads(rout.read_text())
        sign = next(c for c in rjson["checks"] if c["name"].startswith("R2:signsite"))
        if len(rjson["schedule"]) != 11 or sign["detail"]["rejected"] != 11:
            raise RuntimeError("R2 mutation did not reduce the advertised twelve-block scope")
        print(
            "DEFECT REPRODUCED R2: 11 audited blocks/sign-sites instead of 12, "
            "CHECKS=20 FAILURES=0"
        )

    print("PASS: all four green-after-corruption defects reproduced")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
