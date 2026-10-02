# evidence: full
"""Evidence battery for L583 (canonical-word values-form kill, all scales).

Four legs, run in order; any failure exits nonzero. Standard library only,
exact integer arithmetic throughout except leg 3's guarded high-precision
`decimal` bracket for beta (every floor comparison is asserted to sit more
than 1e-60 from an integer, so no letter is decided by rounding).

  1. plateau_all_rungs.py   -- the CF ladder as a certificate chain, Lemma P
     and both endpoints at all seven supercritical rungs with the minimum
     over ALL phases swept exhaustively, Lemma D+ in exact rationals, the
     anchors 208/11849/24739, the (3,2) brick and its scope, Theorem C's
     B_safe >= h'-2. ~30 s.
  2. ceiling_exact_points.py -- the exact ceiling points at (84,53),
     (1054,665), (50508,31867), (176251,111202) from the kernel-safe
     c_max < q 3^q upper bound, and the D-is-a-power-of-two reconciliation
     at (3,2). ~7 min (478243-bit integer square root at the last rung).
  3. intercept_uniform.py   -- Theorem U's three ingredients: occurrence of
     the plateau factor at six intercepts x three rungs, the value bound
     x_t <= 3x_0+t+1 on 2-adically constructed orbits, and the composed
     intercept-uniform ceiling. ~1 s.
  4. defect_tolerant.py    -- twelve deterministic seeded samples for
     Corollary U': injected defects leave a clean run >= L/(d+1), and sampled
     clean runs of length >= Lambda contain the plateau factor; plus the
     per-rung Lambda/B_safe table (the deviation-rate fence). ~1 s.  The
     universal pigeonhole inequality is prose, not exhaustive computation.
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

LEGS = [
    [sys.executable, str(HERE / "plateau_all_rungs.py"), str(HERE / "output")],
    [sys.executable, str(HERE / "ceiling_exact_points.py")],
    [sys.executable, str(HERE / "intercept_uniform.py")],
    [sys.executable, str(HERE / "defect_tolerant.py")],
]


def main():
    for cmd in LEGS:
        name = Path(cmd[1]).name
        print(f"== {name}")
        if subprocess.run(cmd, cwd=str(HERE)).returncode != 0:
            print(f"[FAIL] {name}")
            return 1
        print(f"[PASS] {name}")
    print("all L583 legs passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
