#!/usr/bin/env python3
"""Evidence driver: reproduces the recorded display machine-check, the
beam-witness replay, and the dodge-budget constant for the psi2 display
route in a temporary copy of this directory.

Legs, in order (each verdict read back immediately after its run):
  1. psi2_probe.py          -- the exact display check over the four e4
                               ensembles + the H2-intersection statistic
                               (expected outcome: survived-probe).
  2. replay_beam_witness.py -- independent replay of the saved beam dodge
                               witness (expected: 0 H2/nonzero sites, 3
                               non-H2/nonzero sites).
  3. dodge_budget.py        -- the finite dodge-budget constant at the
                               witness's non-H2 shift sites (expected:
                               inequality holds, least uniform integer
                               constant 92 at V=2).

Exits 0 iff every recorded verdict reproduces. Scripts write their outputs
beside themselves, so everything runs in a temp copy and this directory is
never modified. The beam SEARCH (beam_dodge.py) is adopted for provenance
and is not re-run here -- its product is the witness the replay certifies.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(tmp, args, timeout=600):
    r = subprocess.run([sys.executable] + args, cwd=tmp, capture_output=True,
                       text=True, timeout=timeout)
    return r.returncode


def verdict(tmp, name):
    return json.loads((Path(tmp) / name).read_text())


def main():
    fails = []
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        for f in HERE.iterdir():
            if f.is_file():
                shutil.copy(f, tmp / f.name)

        # 1. The display machine check at the full registered ensembles.
        run(tmp, ["psi2_probe.py", "--V", "2", "--max-all-length", "5",
                  "--max-separator-macros", "8", "--max-seconds", "300"])
        v = verdict(tmp, "verdict.json")
        if v.get("outcome") != "survived-probe":
            fails.append("psi2:outcome")
        tot = v.get("total", {})
        if isinstance(tot, dict) and tot.get("mutations_rejected") is False:
            fails.append("psi2:mutations")

        # 2. Independent replay of the saved beam witness.
        run(tmp, ["replay_beam_witness.py"])
        v = verdict(tmp, "beam_replay.json")
        if v.get("h2_nonzero") != 0:
            fails.append("replay:h2_nonzero")
        if v.get("nonh2_nonzero") != 3:
            fails.append("replay:nonh2_nonzero")

        # 3. The dodge-budget constant at the replayed sites.
        run(tmp, ["dodge_budget.py", "--beam-verdict",
                  str(tmp / "beam_verdict.json"), "--beam-replay",
                  str(tmp / "beam_replay.json"), "--V", "2",
                  "--max-sites", "10", "--max-seconds", "30"])
        v = verdict(tmp, "verdict.json")
        if v.get("inequality_holds_at_witness") is not True:
            fails.append("dodge:inequality")
        if v.get("least_uniform_integer_constant") != 92:
            fails.append("dodge:constant")

    if fails:
        print("FAIL:", fails)
        return 1
    print("OK: all three recorded verdicts reproduce")
    return 0


if __name__ == "__main__":
    sys.exit(main())
