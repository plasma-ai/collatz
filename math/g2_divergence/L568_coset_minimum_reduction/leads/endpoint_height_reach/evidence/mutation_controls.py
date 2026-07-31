"""Mutation controls for the endpoint-height evidence battery.

Each named control copies a sibling driver, applies one exact textual
mutation (the replacement count is asserted), runs the copy, and requires
BOTH a nonzero exit AND at least one printed FAIL line.  A control that
does not die kills this harness: every mutation below must be caught by
the drivers' checks, proving the checks are exit-determining.

  thr_half   battery.py: the threshold D // 2**v becomes D // 2**(v+1).
             Killed by the tight cell (base 4672, odd-minimum 73, which
             sits strictly between thr/2 and thr) and by the pinned
             boundary cells.
  clip_off   battery.py: the h >= v readability clip is removed from the
             catalog route.  Killed by the base-105 cells (a v-bad state
             at h = 0 is not readable).
  f7_80      battery.py: the deliberately truncated log2(3) surrogate
             79/50 becomes 80/50, destroying the designated sign flip.
             This is the truncated-constant control probe: it proves the
             battery notices a precision-hazard regression.
  cen_sign   rung_scale_census.py: the endpoint map tau - h becomes
             tau + h inside the residue read law.  Killed by the census
             pins and the witness end-to-end rows.
  cen_strict rung_scale_census.py: the strict up-step bound T(n) <= 2n
             becomes non-strict counting, so the n = 1 equality is
             miscounted as a violation.  Killed by the window-continuity
             check.

Stdlib only.  Usage: python3 mutation_controls.py [--output-dir DIR]
"""

import argparse
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

CONTROLS = [
    ("thr_half", "battery.py",
     "thr = D // 2 ** v",
     "thr = D // 2 ** (v + 1)", 1),
    ("clip_off", "battery.py",
     "side1 = sorted(t for t in cat if v <= (tau - t) % P <= ell)",
     "side1 = sorted(t for t in cat if (tau - t) % P <= ell)", 1),
    ("f7_80", "battery.py",
     "12 * 79 < 19 * 50", "12 * 80 < 19 * 50", 1),
    ("cen_sign", "rung_scale_census.py",
     "        if not flags[(tau - h) % P]:\n            continue\n"
     "        dips.append(h)",
     "        if not flags[(tau + h) % P]:\n            continue\n"
     "        dips.append(h)", 1),
    ("cen_strict", "rung_scale_census.py",
     "if T(n) > 2 * n)", "if T(n) >= 2 * n)", 1),
]


def run_control(name, fname, old, new, count, outdir):
    src = open(os.path.join(HERE, fname)).read()
    got = src.count(old)
    if got != count:
        print(f"[FAIL] {name}: mutation site count {got} != {count}")
        return False
    with tempfile.TemporaryDirectory() as td:
        mut = os.path.join(td, fname)
        with open(mut, "w") as fh:
            fh.write(src.replace(old, new))
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        proc = subprocess.run([sys.executable, mut], capture_output=True,
                              text=True, env=env)
    fails = [ln for ln in proc.stdout.splitlines() if ln.startswith("[FAIL")]
    killed = proc.returncode != 0 and bool(fails)
    print(f"[{'ok ' if killed else 'FAIL'}] control {name}: rc="
          f"{proc.returncode}, fail lines={len(fails)}"
          + (f", first: {fails[0][:100]}" if fails else ""))
    if outdir:
        with open(os.path.join(outdir, f"{name}.log"), "w") as fh:
            fh.write(proc.stdout)
            fh.write(proc.stderr)
    return killed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output-dir", default=None)
    args = ap.parse_args()
    if args.output_dir:
        os.makedirs(args.output_dir, exist_ok=True)
    ok = True
    for name, fname, old, new, count in CONTROLS:
        ok = run_control(name, fname, old, new, count, args.output_dir) and ok
    status = "PASS" if ok else "FAIL"
    print(f"\nMUTATION CONTROLS: {status} controls={len(CONTROLS)}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
