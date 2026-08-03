#!/usr/bin/env python3
"""Exact finite audit for the two-level carrier weld.

This driver does not prove an asymptotic statement.  It checks the finite
algebra behind the lead page's carrier note:

* the logarithmic schedule is in the old class Pi;
* the geometric schedule is in the larger M+ admissible class but not Pi;
* at geometric block peaks, the positional height lower bound
      H*(n_i) >= P_{n_i} >= (3/2)^D_i
  beats n_i^A for each enumerated A;
* the source M+ audit (family_kill.py, beside this script) re-runs green
  with its geometric firing rows present, and the stored results JSON
  (carrier_weld_results.json, beside this script) matches this run's
  witnesses.

All comparisons are exact integer comparisons.  With no argument no file is
written; pass an output path as the first argument to (re)write the stored
results JSON.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path


HERE = Path(__file__).resolve().parent


def ceil_log2(n: int) -> int:
    assert n >= 1
    return (n - 1).bit_length()


def log_schedule(count: int) -> list[int]:
    # D_i = 20 + ceil(log_2(i+2)).
    return [20 + ceil_log2(i + 2) for i in range(count)]


def geo_schedule(count: int) -> list[int]:
    out: list[int] = []
    d = 22
    for _ in range(count):
        out.append(d)
        d += d // 2
    return out


def ge_power(o: int, n: int) -> bool:
    """Return 3^o >= 2^n, exactly."""
    return 3**o >= 2**n


def greedy_blocks(depths: list[int]) -> list[dict[str, int]]:
    """Build only the exact block ledgers, without materializing the word."""
    n = o = 0
    rows: list[dict[str, int]] = []
    for d in depths:
        # Maximal m with 3^(o+d+m) >= 2^(n+d+1+3m).
        lo, hi = 0, d + 2
        while ge_power(o + d + hi, n + d + 1 + 3 * hi):
            hi *= 2
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if ge_power(o + d + mid, n + d + 1 + 3 * mid):
                lo = mid
            else:
                hi = mid - 1
        m = lo
        rows.append(
            {
                "D": d,
                "m": m,
                "start": n,
                "peak": n + d,
                "O_at_peak": o + d,
            }
        )
        n += d + 1 + 3 * m
        o += d + m
    return rows


def main() -> int:
    stored_result = HERE / "carrier_weld_results.json"
    checks: list[dict[str, object]] = []

    def check(name: str, ok: bool, detail: object = "") -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})
        print(("PASS " if ok else "FAIL ") + name + (f" -- {detail}" if detail else ""))

    logd = log_schedule(4096)
    check("log schedule is nondecreasing and unbounded on sample",
          all(a <= b for a, b in zip(logd, logd[1:])) and logd[-1] > logd[0])
    check("log schedule has eventual increments in {0,1}",
          all(b - a in (0, 1) for a, b in zip(logd, logd[1:])))
    check("log schedule obeys D_i <= log ceiling + 20 exactly",
          all(d == 20 + ceil_log2(i + 2) for i, d in enumerate(logd)))

    geod = geo_schedule(26)
    check("geometric schedule is M+ admissible",
          geod[0] >= 22
          and all(0 <= b - a <= a // 2 for a, b in zip(geod, geod[1:])))
    first_nonunit = next(i for i, (a, b) in enumerate(zip(geod, geod[1:]))
                         if b - a > 1)
    check("geometric schedule violates Pi eventual-unit-step clause",
          all(b - a > 1 for a, b in zip(geod[first_nonunit:], geod[first_nonunit + 1:])),
          {"first_nonunit_transition": first_nonunit,
           "increment": geod[first_nonunit + 1] - geod[first_nonunit]})

    rows = greedy_blocks(geod)
    witnesses: dict[str, object] = {}
    for exponent in range(1, 21):
        hit = None
        for i, row in enumerate(rows):
            d, n, o = row["D"], row["peak"], row["O_at_peak"]
            # P_peak = 3^o/2^n >= (3/2)^d because the block boundary
            # has P >= 1.  Check both assertions directly.
            boundary_o = o - d
            boundary_n = n - d
            boundary_ge_one = ge_power(boundary_o, boundary_n)
            beats = 3**o > 2**n * n**exponent
            if boundary_ge_one and beats:
                hit = {
                    "block": i,
                    "D": d,
                    "peak_n": n,
                    "exponent": exponent,
                    "bit_margin_lower_bound": (3**o).bit_length()
                    - (2**n * n**exponent).bit_length(),
                }
                break
        check(f"geometric peak beats n^{exponent}", hit is not None, hit or "")
        if hit:
            witnesses[str(exponent)] = hit

    # The source M+ audit, re-run live from the copy beside this script, and
    # the stored results JSON compared against this run's fresh witnesses.
    with tempfile.TemporaryDirectory() as tmp:
        payload_path = Path(tmp) / "family_kill_results.json"
        proc = subprocess.run(
            [sys.executable, str(HERE / "family_kill.py"), str(payload_path)],
            capture_output=True,
            text=True,
        )
        log_tail = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else ""
        geo_ks: list[object] = []
        if proc.returncode == 0 and payload_path.exists():
            payload = json.loads(payload_path.read_text())
            geo_ks = [
                r.get("K") for r in payload.get("firing", [])
                if r.get("tag") == "GEO(theta=1)"
            ]
    stored_matches = False
    if stored_result.exists():
        stored = json.loads(stored_result.read_text())
        stored_matches = stored.get("polynomial_witnesses") == witnesses
    source_detail = {
        "geo_firing_K": geo_ks,
        "log_tail": log_tail,
        "stored_witnesses_match": stored_matches,
    }
    source_ok = (
        geo_ks == [40, 100, 200]
        and log_tail == "CHECKS=118 FAILURES=0"
        and stored_matches
    )
    check("source M+ audit re-runs green and stored results JSON matches",
          source_ok, source_detail)

    failures = [r["name"] for r in checks if not r["ok"]]
    result = {
        "scope": {
            "polynomial_exponents": [1, 20],
            "geometric_blocks": len(rows),
            "claim": "finite witnesses only; the asymptotic statement is the page's carrier note",
        },
        "checks": len(checks),
        "failures": failures,
        "polynomial_witnesses": witnesses,
    }
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if output is not None:
        output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
        print(f"WROTE {output}")
    print(f"CHECKS={len(checks)} FAILURES={len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
