#!/usr/bin/env python3
"""Census price bracket evidence for the return_time_census_path map.

Both ends of the r2 purchase bracket are exact word-DP computations
(no growth fit); this driver runs them fresh and asserts the recorded
figures:

1. `rigorous_price_bound.py --max-h 122` — the CEILING: self-anchoring
   assert ballot(25) = 573,162 (the plain-descent survivor count of
   the tiling battery); at s = 3.5 odd-steps-per-exclusion the optimum
   is h = 70 with TOTAL <= 2^64.44 (saving 2^8.7 vs the 2^73.15
   sweep); at s = 6 (the measured deep-survivor rate) 2^65.14.
2. `price_lower_bound.py` — the FLOOR: safe budget cap with 60-digit
   head 0.533916916026502614723811374434854730907695145500773220363328;
   floor 2^56.15 (s = 3.5) / 2^56.93 (s = 6), attained at h = 72 where
   every residue class holds at most one window representative.

The bracket [2^56.15, 2^64.44] is what the map's r2 entry and CLOSE
step carry. Exit 0 iff every check passes. ~1-2 minutes.
"""

import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable

FAILS = []


def check(label, ok, detail=""):
    print(("PASS  " if ok else "FAIL  ") + label + ("  " + detail if detail else ""))
    if not ok:
        FAILS.append(label)


def main():
    out = tempfile.mkdtemp(prefix="census_price_bracket_")

    # --- the ceiling -----------------------------------------------------
    rpb_path = os.path.join(out, "rigorous_price_bound.json")
    r = subprocess.run(
        [PY, os.path.join(HERE, "rigorous_price_bound.py"),
         "--max-h", "122", "--out", rpb_path],
        capture_output=True, text=True)
    check("rigorous_price_bound.py exit 0", r.returncode == 0,
          (r.stderr or r.stdout)[-200:] if r.returncode != 0 else "")
    rpb = json.load(open(rpb_path))
    check("self-anchoring: ballot(25) = 573,162",
          rpb["anchor_ballot_25"] == 573162, f"got {rpb['anchor_ballot_25']}")
    opt = rpb["optima"]["3.5"]
    check("ceiling optimum at h = 70 (s = 3.5)", opt["h"] == 70,
          f"got h = {opt['h']}")
    check("ceiling 2^64.43-64.44 (s = 3.5)", 64.43 <= opt["log2"] <= 64.44,
          f"got 2^{opt['log2']:.5f}")
    opt6 = rpb["optima"]["6.0"]
    check("ceiling 2^65.14 (s = 6)", 65.14 <= opt6["log2"] <= 65.15,
          f"got 2^{opt6['log2']:.5f}")

    # --- the floor -------------------------------------------------------
    plb_path = os.path.join(out, "price_lower_bound.json")
    r = subprocess.run(
        [PY, os.path.join(HERE, "price_lower_bound.py"), "--out", plb_path],
        capture_output=True, text=True)
    check("price_lower_bound.py exit 0", r.returncode == 0,
          (r.stderr or r.stdout)[-200:] if r.returncode != 0 else "")
    plb = json.load(open(plb_path))
    check("safe budget cap 60-digit head",
          plb["safe_cap"] ==
          "0.533916916026502614723811374434854730907695145500773220363328",
          f"got {plb['safe_cap']}")
    check("floor 2^56.14-56.15 (s = 3.5)",
          56.14 <= plb["floor_s3_5_log2"] <= 56.15,
          f"got 2^{plb['floor_s3_5_log2']:.5f}")
    check("floor 2^56.92-56.93 (s = 6)",
          56.92 <= plb["floor_s6_log2"] <= 56.93,
          f"got 2^{plb['floor_s6_log2']:.5f}")
    check("bracket is nonempty: floor < ceiling",
          plb["floor_s3_5_log2"] < opt["log2"])

    print()
    if FAILS:
        print(f"{len(FAILS)} FAILURES: {FAILS}")
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
