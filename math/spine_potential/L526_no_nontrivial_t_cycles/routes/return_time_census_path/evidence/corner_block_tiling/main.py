#!/usr/bin/env python3
"""Corner block tiling evidence for the return_time_census_path map.

Runs the whole chain fresh and judges printed output, no committed
artifact consulted:

1. `census_port.py` — the classwise-exact validation battery (below
   2^20/2^22/2^24/2^25 and the aligned corner 2^25 band): every band
   must report zero class/direct survivor mismatches, zero
   word/integer discrepancies, zero return equalities, zero
   safe-budget boundary equalities.
2. `sound_dp.py` at N = 25 (corner kind) — the SOUND instrument
   (descent + budget only; the pathmerge and mod-9 cuts are fenced
   off this census by the map's r2 fence): its survivor count must
   equal the attack configuration's 111,623 (subsumption), and the
   plain-descent miniport count must be 573,162.
3. `full_window_certificate.py` on the fresh battery result — the
   block-uniform tiling certificate must exit 0.
4. The tiled ledger, re-derived here in exact integer arithmetic from
   the corner-cell constants: block count 178,770,943,118,956;
   fragment count 25,243,534 (both endpoint fragments, odd members of
   (T, X*] outside complete 2^25-aligned blocks); sound tiled
   remaining nblocks*111,623 + fragments = 19,954,948,983,792,469,122
   (fragments charged live, worst case); sound exclusion ledger
   E_raw = nblocks*(573,162 - 111,623) = 82,509,762,316,179,833,284,
   E_live >= E_raw - 144,115,188,075,855,872 =
   82,365,647,128,103,977,412 (the door's live-count difference
   charged entirely as overlap, worst case), so the excluded fraction
   of the door's 2,999,134,612,042,387,894,158 live odd minima is
   f >= 0.0274631377... .

Exit 0 iff every check passes. ~2-4 minutes.
"""

import json
import os
import subprocess
import sys
import tempfile
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable

FAILS = []


def check(label, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + label + ("  " + detail if detail else ""))
    if not ok:
        FAILS.append(label)


def main():
    out = tempfile.mkdtemp(prefix="corner_block_tiling_")

    # --- 1. the battery -------------------------------------------------
    battery_dir = os.path.join(out, "battery")
    r = subprocess.run(
        [PY, os.path.join(HERE, "census_port.py"),
         "--Ns", "20,22,24,25", "--corner-N", "25",
         "--timeout-seconds", "2400", "--out", battery_dir],
        capture_output=True, text=True)
    check("census_port.py battery exit 0", r.returncode == 0,
          (r.stderr or r.stdout)[-200:] if r.returncode != 0 else "")
    result_path = os.path.join(battery_dir, "result.json")
    result = json.load(open(result_path))
    rows = result["rows"]
    corner_row = None
    for row in rows:
        d = row["direct_integrated"]
        label = f"{row['kind']} N={row['N']}"
        check(f"battery {label}: zero mismatches / discrepancies / equalities",
              d["mismatches"] == 0
              and d["prefix_word_integer_discrepancies"] == 0
              and d["threshold_equalities"] == 0
              and d["safe_budget_equalities"] == 0)
        if row["kind"] == "corner":
            corner_row = row
    assert corner_row is not None, "battery result carries no corner row"
    cb = corner_row["configs"]["corner_budget"]
    mp = corner_row["configs"]["miniport"]
    check("corner band: attack budget config survivors = 111,623",
          cb["survivors"] == 111623, f"got {cb['survivors']}")
    check("corner band: plain-descent miniport survivors = 573,162",
          mp["survivors"] == 573162, f"got {mp['survivors']}")
    check("corner band: class nodes = 284,795",
          cb["nodes"] == 284795, f"got {cb['nodes']}")

    # --- 2. the sound instrument (descent + budget only) ----------------
    sound_path = os.path.join(out, "sound.json")
    r = subprocess.run(
        [PY, os.path.join(HERE, "sound_dp.py"),
         "--N", "25", "--kind", "corner", "--out", sound_path],
        capture_output=True, text=True)
    check("sound_dp.py exit 0", r.returncode == 0,
          (r.stderr or r.stdout)[-200:] if r.returncode != 0 else "")
    sound = json.load(open(sound_path))
    sound_survivors = sound["configs"]["SOUND_budget"]["survivors"]
    check("sound (descent+budget) survivors = 111,623 (subsumption: equals attack config)",
          sound_survivors == 111623, f"got {sound_survivors}")
    check("sound (descent+budget) class nodes = 284,795",
          sound["configs"]["SOUND_budget"]["nodes"] == 284795)

    # --- 3. the tiling certificate --------------------------------------
    cert_path = os.path.join(out, "certificate.json")
    r = subprocess.run(
        [PY, os.path.join(HERE, "full_window_certificate.py"),
         "--result", result_path, "--out", cert_path],
        capture_output=True, text=True)
    check("full_window_certificate.py exit 0 on the fresh battery",
          r.returncode == 0,
          (r.stderr or r.stdout)[-200:] if r.returncode != 0 else "")

    # --- 4. the tiled ledger, exact -------------------------------------
    t0 = 11235001691093021257301
    Xs = 17233559145553948757361
    B = 1 << 25
    raw_odd = (Xs - (t0 + 2)) // 2 + 1
    first_base = ((t0 + 2) + B - 1) // B * B
    last_end = (Xs + 1) // B * B
    nblocks = (last_end - first_base) // B
    frag = raw_odd - nblocks * (1 << 24)
    check("block count = 178,770,943,118,956", nblocks == 178770943118956,
          f"got {nblocks}")
    check("fragment count = 25,243,534", frag == 25243534, f"got {frag}")
    remaining = nblocks * 111623 + frag
    check("sound tiled remaining = 19,954,948,983,792,469,122",
          remaining == 19954948983792469122, f"got {remaining}")
    E_raw = nblocks * (573162 - 111623)
    check("sound E_raw = 82,509,762,316,179,833,284",
          E_raw == 82509762316179833284, f"got {E_raw}")
    E_live = E_raw - 144115188075855872
    check("sound E_live = 82,365,647,128,103,977,412",
          E_live == 82365647128103977412, f"got {E_live}")
    door_live = 2999134612042387894158
    f_frac = Fraction(E_live, door_live)
    check("excluded fraction f >= 0.0274631377",
          f_frac > Fraction(274631377, 10**10), f"f = {float(f_frac):.10f}")

    print()
    if FAILS:
        print(f"{len(FAILS)} FAILURES: {FAILS}")
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
