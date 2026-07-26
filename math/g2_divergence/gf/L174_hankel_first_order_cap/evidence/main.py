"""Machine evidence for L174 (Hankel first-order cap; H1 dead end).

Runs the exact Hankel-determinant instrument's go/no-go probe
battery (util/probe.py; util/hankel.py + util/orbits.py are its
exact-arithmetic machinery):

  - collapse controls: eventually periodic orbits show the Kronecker
    rank collapse (rank-law re-verified empirically on periodic
    controls of all three maps);
  - the K1 control (the 5x+1 orbit of 7, the divergence stand-in)
    and 3x+1 transients (orbit of 27 inside its preperiod window):
    exact v_2(D_m^(N)) against log_2|D_m^(N)| on every window --
    valuations stay bounded (max 12, isolated spikes, slope ~0)
    while the H1 shape requires ~c m^2 growth with
    c > log_2 lambda (~460 at m = 48 on the K1 control);
  - F_2 parity-word coranks on all probed windows (<= 3: no
    F_2-linear compressibility, so the first-order Smith
    certificate v_2 >= m - rank stays O(1));
  - the climb-window vanish check (inside one T-norm climb the
    Hankel rank is <= 2, every m >= 3 minor vanishes; verified on
    27's climb 31..161);
  - sparsification-op mechanics (unimodular; mod 2 the transformed
    matrix equals the parity-word Hankel window).

All determinants exact integers (fraction-free Bareiss); floats
display-only and marked. ~1 s. Exit 0 = green (requires the probe's
'== sanity gates: ALL PASS ==' banner).
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    proc = subprocess.run(
        [sys.executable, str(HERE / "util" / "probe.py")],
        capture_output=True, text=True)
    sys.stdout.write(proc.stdout)
    sys.stderr.write(proc.stderr)
    if proc.returncode != 0:
        print("FAIL: probe exited nonzero")
        return 1
    if "== sanity gates: ALL PASS ==" not in proc.stdout:
        print("FAIL: probe PASS banner missing")
        return 1
    print("RESULT: L174 evidence green (probe battery ALL PASS)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
