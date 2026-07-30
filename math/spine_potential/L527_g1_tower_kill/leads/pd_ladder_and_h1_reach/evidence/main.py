"""Evidence driver for the pd_ladder_and_h1_reach lead.

Runs the two independent legs of the pd-ladder / W-star package, each
exact-integer, and fails if any leg fails:

1. reach_law_and_witness -- the pd ladder (both inequalities as integer
   comparisons at every consecutive pd pair) on four words to 30,000
   letters; W-star built from its greedy rule with the boundary band,
   P_k >= 1, peak envelope, DIV* certified lower bound, and the exact
   per-block pd criterion executed; measured factor counts; W-star
   cylinder representatives to 384 hops by running T.
2. complexity_lemma_check -- an independent W-star implementation (no
   shared code with leg 1): stretch structure, exact q_d power tests,
   m_i in {q_d, q_d+1}, boundary band, the 2^14 (k+2)^{3/5} peak envelope
   at every peak, the in-stretch cylinder bound, factor counts to K = 512
   on a 250,000-letter prefix against the lemma bound, and the exclusion
   arithmetic at four seeds to 2^1000.

After both legs, the driver cross-pins the two implementations: their
independently computed 30k-prefix factor tables must agree exactly (a
word-build drift in either leg fires here).

Expected runtime ~60 s. Exit 0 = all legs green.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
UTIL = HERE / "util"
OUT = HERE / "output"

EXPECTED_30K = {"8": 17, "16": 33, "32": 119, "64": 564, "128": 1445, "256": 2858}


def run(name: str, cmd: list[str]) -> None:
    print(f"== {name} ==", flush=True)
    proc = subprocess.run(cmd, cwd=HERE, text=True, capture_output=True)
    sys.stdout.write(proc.stdout)
    sys.stderr.write(proc.stderr)
    if proc.returncode != 0:
        print(f"LEG FAILED: {name} (exit {proc.returncode})")
        raise SystemExit(1)


def main() -> int:
    OUT.mkdir(exist_ok=True)
    py = sys.executable
    run(
        "reach_law_and_witness",
        [py, str(UTIL / "reach_law_and_witness.py"), str(OUT / "reach_law.json")],
    )
    run(
        "complexity_lemma_check",
        [
            py,
            str(UTIL / "complexity_lemma_check.py"),
            str(OUT / "complexity_lemma_check.json"),
            "--letters",
            "250000",
        ],
    )
    reach = json.loads((OUT / "reach_law.json").read_text())
    lemma = json.loads((OUT / "complexity_lemma_check.json").read_text())
    reach_counts = {str(k): v for k, v in reach["wstar_factor_counts"].items()}
    lemma_counts = {str(k): v for k, v in lemma["factor_counts_30k"].items()}
    if reach_counts != EXPECTED_30K or lemma_counts != EXPECTED_30K:
        print(f"CROSS-PIN FAILED: {reach_counts} vs {lemma_counts}")
        raise SystemExit(1)
    print("CROSS-PIN GREEN: both implementations agree on the 30k factor table")
    print("ALL LEGS GREEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
