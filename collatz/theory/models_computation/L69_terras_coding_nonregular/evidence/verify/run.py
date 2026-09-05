#!/usr/bin/env python3
"""Entry point for the second-route check: runs the frozen L69
checkers at their committed scopes and gates on both. l69_core runs
its five legs (WD, ORD, RS, NER, TIGHT) with its own exit
discipline; l69_table rebuilds min-DFA(R_k) for k = 1..16 by the
verifier's trie construction and generic Moore refinement, and this
wrapper diffs the printed sizes against the page's 16-row table.
Runs in a scratch cwd (l69_table writes a results file). Exit 0 =
both frozen checkers green and the table identical."""

import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = [3, 4, 7, 10, 14, 22, 33, 48, 69, 102, 155, 232, 350, 514,
         757, 1103]

if __name__ == "__main__":
    scratch = tempfile.mkdtemp(prefix="l69_verify_")
    core = subprocess.run(
        [sys.executable, os.path.join(HERE, "l69_core.py")],
        cwd=scratch, capture_output=True, text=True)
    sys.stdout.write(core.stdout)
    if core.returncode != 0:
        sys.exit(core.returncode)
    table = subprocess.run(
        [sys.executable, os.path.join(HERE, "l69_table.py"),
         "--kmax", "16"],
        cwd=scratch, capture_output=True, text=True)
    sys.stdout.write(table.stdout)
    if table.returncode != 0:
        sys.exit(table.returncode)
    sizes = [int(m) for m in re.findall(r"min_dfa=\s*(\d+)",
                                        table.stdout)]
    if sizes != TABLE:
        print(f"second-route table MISMATCH: {sizes}")
        sys.exit(1)
    print("second-route table: 16/16 rows identical")
    sys.exit(0)
