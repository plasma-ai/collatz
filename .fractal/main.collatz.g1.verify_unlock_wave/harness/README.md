# Frozen rows 1–3 verifier harness

All claim-bearing computations target commit
`02207a9aca110aeca5ac89d8998ac1cb7b52a886`.  The three independent
programs extract their own committed evidence bytes with `git archive`; they
never read the working copy of `math/`.  They require only Python's standard
library.  Every mathematical branch in the verifier routes uses integers,
`Fraction`, or an exact modular comparison.  Source-audit legs identify float
use in the author tree but do not use those floats to establish mathematics.

Create the dependency-free scratch interpreter from the repository root:

```sh
python3 -m venv .fractal/main.collatz.g1.verify_unlock_wave/tmp/venv
.fractal/main.collatz.g1.verify_unlock_wave/tmp/venv/bin/python -m pip freeze
```

The second command must print no installed package.

## Independent attacks

```sh
.fractal/main.collatz.g1.verify_unlock_wave/tmp/venv/bin/python -u \
  .fractal/main.collatz.g1.verify_unlock_wave/harness/l600unlock/attack.py \
  --repo-root . \
  --pin 02207a9aca110aeca5ac89d8998ac1cb7b52a886 \
  --max-h 8 --boundary-n 64 --clearance-depth 24

.fractal/main.collatz.g1.verify_unlock_wave/tmp/venv/bin/python -u \
  .fractal/main.collatz.g1.verify_unlock_wave/harness/liftbit/attack.py \
  --repo-root . \
  --pin 02207a9aca110aeca5ac89d8998ac1cb7b52a886 \
  --max-h 9 --boundary-n 64

.fractal/main.collatz.g1.verify_unlock_wave/tmp/venv/bin/python -u \
  .fractal/main.collatz.g1.verify_unlock_wave/harness/surplus/attack.py \
  --repo-root . \
  --pin 02207a9aca110aeca5ac89d8998ac1cb7b52a886 \
  --max-depth 3 --max-gap 2 --boundary-n 64
```

Structural disjointness and every named failing input are recorded in the
corresponding parts (d) of `../memory/report.md`.  In brief: L600 uses local
two-lift construction plus baby-step/giant-step discrete logarithms; LIFTBIT
uses local branch lifting instead of the carry formula/full residue table; and
SURPLUS uses exhaustive affine-cylinder composition plus mantissa-generated
anchors instead of random block words and consecutive seed sweeps.  Each route
includes `2^N-1`, `2^N-3`, and `2^N-5` for `N=32,64`.

## Author evidence reruns

Recreate the frozen author tree and rerun every named aggregator:

```sh
PIN=02207a9aca110aeca5ac89d8998ac1cb7b52a886
OUT=.fractal/main.collatz.g1.verify_unlock_wave/tmp/author-replay
rm -rf "$OUT"
mkdir -p "$OUT"
git archive --format=tar "$PIN" \
  math/g1_tower/L600_post_tape_universality \
  math/spine_potential/L527_g1_tower_kill/leads/lift_bit_law_of_record \
  math/spine_potential/L527_g1_tower_kill/leads/surplus_demand_law \
  | tar -x -C "$OUT"
PY=.fractal/main.collatz.g1.verify_unlock_wave/tmp/venv/bin/python
"$PY" -u "$OUT/math/g1_tower/L600_post_tape_universality/evidence/main.py"
"$PY" -u "$OUT/math/g1_tower/L600_post_tape_universality/evidence/verify/l600_reproduction.py" \
  --max-h 8 --boundary-max-n 64
"$PY" -u "$OUT/math/g1_tower/L600_post_tape_universality/evidence/verify/l600_clearance_refutation.py" \
  --max-depth 64
"$PY" -u "$OUT/math/spine_potential/L527_g1_tower_kill/leads/lift_bit_law_of_record/evidence/main.py"
"$PY" -u "$OUT/math/spine_potential/L527_g1_tower_kill/leads/surplus_demand_law/evidence/main.py"
```

The first `rm -rf` is deliberately scoped to the exact scratch directory
declared immediately above it. Preserved printed outputs from the executed
audit are under `logs/l600unlock/`, `logs/liftbit/`, and `logs/surplus/`.

