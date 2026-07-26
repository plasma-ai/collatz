#!/usr/bin/env python3
"""Entry point for the second-route check: stages the committed
N_counts.json cache (the verifier's own DP counts, k <= 700;
regenerable via iv_survival.dp_N) into a temporary directory and
runs the frozen independent checker there, so its B_values.json
byproduct never lands in the tree. Exit 0 = all legs pass."""

import os
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import iv_l437

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        cache = os.path.join(HERE, "N_counts.json")
        if not os.path.exists(cache):
            import iv_survival
            import json
            with open(cache, "w") as f:
                json.dump({"N3": [str(x) for x in iv_survival.dp_N(3, 700)],
                           "N5": [str(x) for x in iv_survival.dp_N(5, 700)]}, f)
        shutil.copy(cache, tmp)
        iv_l437.TMP = tmp
        sys.exit(iv_l437.main())
