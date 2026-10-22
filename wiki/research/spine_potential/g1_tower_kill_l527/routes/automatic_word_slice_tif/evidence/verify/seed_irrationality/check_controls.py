#!/usr/bin/env python3
"""Run the independent finite checker and each rejecting control.

Uses only the standard library and the two adjacent retained input/code files.
Runs sequentially with the current interpreter, always -I and also -O in the
second pass. Every negative control must return 1 for its specified obligation;
an arbitrary exception or argument-parsing failure is not a successful test.
No files are written. This validates finite failure paths, not infinite claims.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


EXPECTED = {
    "word": "word/machine disagreement at 3",
    "pd": "forward pd records:",
    "counts": "boundary count at 64",
    "height": "J=1: numerator height",
    "completion": "J=3: error valuation 17, expected 107",
    "zero_error": "zero error has no finite valuation",
    "block_sum": "J=1: finite run-sum identity",
    "series": "four-series decomposition: nonzero discrepancy True",
    "equation1": "family 1: cleared functional equation",
    "equation2": "family 2: cleared functional equation",
    "equation3": "family 3: cleared functional equation",
    "equation4": "family 4: cleared functional equation",
}


def main() -> int:
    checker = Path(__file__).resolve().with_name("independent_check.py")
    outcomes = []
    for optimized in (False, True):
        base = [sys.executable, "-I"] + (["-O"] if optimized else []) + [str(checker)]
        for control in (None, *EXPECTED):
            command = base + (["--control", control] if control else [])
            result = subprocess.run(command, capture_output=True, text=True, check=False)
            try:
                record = json.loads(result.stdout)
            except (ValueError, TypeError):
                print(json.dumps({"result": "failed", "control": control,
                                  "optimized": optimized,
                                  "reason": "missing valid checker JSON",
                                  "returncode": result.returncode}))
                return 1
            if control is None:
                accepted = result.returncode == 0 and record.get("result") == "passed"
            else:
                accepted = (result.returncode == 1 and record.get("result") == "failed"
                            and record.get("control") == control
                            and record.get("obligation", "").startswith(EXPECTED[control]))
            if not accepted:
                print(json.dumps({"result": "failed", "control": control,
                                  "optimized": optimized,
                                  "returncode": result.returncode, "observed": record}))
                return 1
            outcomes.append({"control": control, "optimized": optimized,
                             "returncode": result.returncode,
                             "obligation": record.get("obligation")})
    print(json.dumps({"result": "passed", "positive_runs": 2,
                      "negative_controls": 24, "outcomes": outcomes}, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
