#!/usr/bin/env python3
"""Order-coupling law: all executable legs, run from this folder.

Exact integer arithmetic, standard library only.  Runs the four decisive
legs from util/ into a temporary directory (no outputs are committed):

1. the law-compliance check on every local-prime row exposed by the
   committed factor-aware calibration transcript (read in place from the
   sibling route's evidence -- never regenerated);
2. the relation-lattice composition check on the four committed off-line
   relation witnesses;
3. the out-of-sample p=37 block at (1054,665);
4. the exact spine battery (22 prime-power blocks, 8 whole conductors),
   carrying the two support-table corrections;
5. the independent 100-block product certificate for ord_D(2) > 10^7 at
   (1054,665).

Exits 0 only if every leg passes with the recorded figures.
"""

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
UTIL = HERE / "util"
CALIBRATION = (
    HERE / ".." / ".." / ".." / "routes" / "factor_aware_two_clause_repose"
    / "evidence" / "calibration_out.txt"
).resolve()


def run(cmd: list[str], *, timeout: int, stdout_path: Path) -> None:
    with stdout_path.open("w", encoding="utf-8") as out:
        proc = subprocess.run(cmd, cwd=UTIL, stdout=out, stderr=subprocess.STDOUT, timeout=timeout)
    if proc.returncode != 0:
        raise SystemExit(f"command failed ({proc.returncode}): {' '.join(cmd)}")


def main() -> None:
    py = sys.executable
    with tempfile.TemporaryDirectory() as scratch:
        check = Path(scratch)
        run([py, "check_committed_class_objects.py", "--input", str(CALIBRATION),
             "--output", str(check / "committed_class_checks.json")], timeout=120,
            stdout_path=check / "committed_class_checks_stdout.txt")
        run([py, "probe_relation_witnesses.py", "--output", str(check / "relation_witnesses.json")],
            timeout=120, stdout_path=check / "relation_witnesses_stdout.txt")
        run([py, "probe_37.py", "--output", str(check / "deepen_37_result.json")], timeout=30,
            stdout_path=check / "deepen_37_stdout.txt")
        run([py, "probe04.py"], timeout=300, stdout_path=check / "probe04_stdout.txt")
        run([py, "verify_product.py", "--limit", "10000000", "--blocks", "100",
             "--output", str(check / "verify_product_result.json")], timeout=600,
            stdout_path=check / "verify_product_stdout.txt")

        class_rows = json.loads((check / "committed_class_checks.json").read_text())
        relations = json.loads((check / "relation_witnesses.json").read_text())
        p37 = json.loads((check / "deepen_37_result.json").read_text())
        product = json.loads((check / "verify_product_result.json").read_text())
        spine_text = (check / "probe04_stdout.txt").read_text()

    block_lines = [line for line in spine_text.splitlines() if "p^e=" in line]
    rung_lines = [line for line in spine_text.splitlines() if re.match(r"^\(\d+,\d+\) bits\(D\)=", line)]
    assert len(block_lines) == 22
    assert len(rung_lines) == 8
    assert all("|A:True" in line and "|K:True" in line for line in block_lines)
    assert "p^e=13^1: ord2=12 ord3=3 p'=4|A:True r'=1|K:True" in spine_text
    assert class_rows["objects_checked"] == 20
    assert relations["rows_checked"] == 4
    assert p37["all_pass"]
    assert product["blocks"] == 100
    assert product["all_block_gcds_one"]

    print("PASS: 20 exposed class rows, 22 spine blocks / 8 conductors, "
          "4 relation witnesses, p=37 out-of-sample, 100-block product certificate")


if __name__ == "__main__":
    main()
