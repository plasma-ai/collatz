#!/usr/bin/env python3
"""Entry point for the second-route check: runs the frozen L496
checker (l436.py, named for the ledger id the claim carried when it
was frozen) in a scratch cwd with --quick, loads its JSON results,
and gates on every boolean flag. A small whitelist of flags is
EXPECTED false and asserted false: the horizon-push pattern (the
first level past each statement horizon is empty and off-staircase,
the second nonempty) and the member-level h reading at (3, -1)
(fresh pieces are often memberless bounds; the data-layer reading
h_cond is asserted all-ones separately). Quick mode still builds
the full statement range (j <= 18/18/12) plus the push levels;
expect ~5 minutes. Running `python3 l436.py` bare adds the
Myhill-Nerode certificate leg. Exit 0 = green."""

import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

EXPECTED_FALSE = {
    ".3p.push.19.on_stair", ".3p.push.20.empty",
    ".3m.push.19.on_stair", ".3m.push.20.empty",
    ".5p.push.13.on_stair", ".5p.push.14.empty",
    ".cross.h_memb_3m_all_ones",
}


def walk(obj, pre=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk(v, pre + "." + str(k))
    elif isinstance(obj, bool):
        yield pre, obj


if __name__ == "__main__":
    scratch = tempfile.mkdtemp(prefix="l496_verify_")
    out = os.path.join(scratch, "results.json")
    proc = subprocess.run(
        [sys.executable, os.path.join(HERE, "l436.py"), "--quick",
         "--out", out],
        cwd=scratch, capture_output=True, text=True)
    if proc.returncode != 0:
        sys.stdout.write(proc.stdout)
        sys.stderr.write(proc.stderr)
        sys.exit(proc.returncode)
    flags = dict(walk(json.load(open(out))))
    bad = sorted(k for k, v in flags.items()
                 if v != (k not in EXPECTED_FALSE))
    print(f"l496 second route: {len(flags)} boolean flags, "
          f"{len(bad)} wrong")
    for k in bad:
        print(f"   WRONG: {k} = {flags[k]}")
    sys.exit(1 if bad else 0)
