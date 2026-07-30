"""Thin exit-0 driver: the fixed-t prefix floor, enumerated and certified.

Enumerates min I_0(j, j-t) exactly for t = 2..6 through j = 20 (cylinder
residues, exact integers; the internal residue formula cross-validated
against a direct carry recurrence through j = 12), then checks every
enumerated minimum against the candidate proof's rational certificate
floor(log2(n+1)) * (8^(t+1) - 5^(t+1)) >= 3 * 5^t * (j - t).
"""

import json
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent


def main() -> int:
    proc = subprocess.run(
        [sys.executable, str(HERE / "residue_floor.py"), "--max-j", "20",
         "--t-min", "2", "--t-max", "6", "--time-cap", "60",
         "--validate-through-j", "12"],
        capture_output=True, text=True, check=True)
    out = json.loads(proc.stdout)
    assert not out["timed_out"]
    rows = out["rows"]
    assert len(rows) > 0
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
        json.dump(out, fh)
        path = fh.name
    proc2 = subprocess.run(
        [sys.executable, str(HERE / "check_proved_floor.py"), "--input", path],
        capture_output=True, text=True, check=True)
    verdict = json.loads(proc2.stdout)
    assert verdict["failures"] == []
    print(f"fixed-t floor green: {len(rows)} enumerated minima, "
          f"{verdict['rows_checked']} certificate checks, 0 failures, "
          f"min integer slack {verdict['minimum_integer_bit_floor_slack']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
