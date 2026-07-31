# Frozen-docket verifier harness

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

.fractal/main.collatz.g1.verify_unlock_wave/tmp/venv/bin/python -u \
  .fractal/main.collatz.g1.verify_unlock_wave/harness/theta/attack.py \
  --pin 02207a9aca110aeca5ac89d8998ac1cb7b52a886 \
  --max-c 80 --max-power-denominator 512 --max-regroup-k 8 \
  --boundary-n 64 \
  --json-output \
  .fractal/main.collatz.g1.verify_unlock_wave/harness/logs/theta/independent.json

.fractal/main.collatz.g1.verify_unlock_wave/tmp/venv/bin/python -u \
  .fractal/main.collatz.g1.verify_unlock_wave/harness/bandfloor/attack.py \
  --repo-root . \
  --pin 02207a9aca110aeca5ac89d8998ac1cb7b52a886 \
  --missing-path \
  math/spine_potential/L527_g1_tower_kill/leads/band_return_seed_floors \
  --control-path \
  math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality \
  --json-output \
  .fractal/main.collatz.g1.verify_unlock_wave/harness/logs/bandfloor/independent.json

.fractal/main.collatz.g1.verify_unlock_wave/tmp/venv/bin/python -u \
  .fractal/main.collatz.g1.verify_unlock_wave/harness/bandfloor/attack.py \
  --repo-root . \
  --pin 02207a9aca110aeca5ac89d8998ac1cb7b52a886 \
  --missing-path math/g1_tower/L610_smooth_hop_exclusion_import \
  --control-path math/g1_tower/L614_supply_side_positional_saturation \
  --json-output \
  .fractal/main.collatz.g1.verify_unlock_wave/harness/logs/l610/independent.json
```

Structural disjointness and every named failing input are recorded in the
corresponding parts (d) of `../memory/report.md`.  In brief: L600 uses local
two-lift construction plus baby-step/giant-step discrete logarithms; LIFTBIT
uses local branch lifting instead of the carry formula/full residue table; and
SURPLUS uses exhaustive affine-cylinder composition plus mantissa-generated
anchors instead of random block words and consecutive seed sweeps.  Each route
includes `2^N-1`, `2^N-3`, and `2^N-5` for `N=32,64`.

THETA uses exact finite whole-block geometric sums with the terminal term kept
symbolically, rather than the author's per-letter/cylinder modular generation;
it constructs logarithm brackets by exhaustive descending-denominator power
comparisons rather than inserting the author's `41/65` and `12/19`; and it
derives every residue-class theta subladder explicitly rather than sampling the
claimed regrouping formula.  Its five named failing inputs are: the identity
mutations at `(d0,g0,c,h,blocks)=(1,1,2,1,5)`; threshold/corridor mutations at
`(c,h)=(2,1),(5,1),(1,1)`; `q^k` in place of `q^(k^2)` at
`q=9/8, alpha=4/3, k=2, residue=0, m=2`; the wrong cleared coefficient at
`(d0,g0,a,b)=(1,1,-7,1)`; and the dropped inverse-cylinder minus sign at
`2^32-1`.  It also runs the standing saturation family
`2^N-1,2^N-3,2^N-5` at `N=32,64`.  All decisions use exact integers and
`Fraction`; decimal text is never a proof input.

BANDFLOOR has no mathematical author route to reproduce: the commissioned path
does not exist in the pinned tree.  Its disjoint artifact leg uses direct Git
object lookup and, separately, Git archive pathspec resolution plus tar-member
inspection.  Both absence checks would fail on the named neighboring THETA
directory, which is the negative control.  The leg is not orbit-touching (there
is no page or evidence to execute), so it explicitly does not consume the
saturation boundary family.

The commissioned L610 spare path is likewise absent.  The same generic
artifact-existence harness was rerun with the independently present L614 card
as its failing input/control.  The two Git primitives again agree, and the
preserved transcript is `logs/l610/independent.txt`.  This verdict is confined
to the named frozen path and does not substitute the differently named L610
card linked by the ledger.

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

For THETA, the frozen aggregator and every child leg (the aggregator suppresses
four child stdout streams) were also run directly.  From the repository root,
after extracting the pinned THETA directory to `tmp/artifact`, the exact shape
is:

```sh
ROOT="$PWD"
NODE="$ROOT/.fractal/main.collatz.g1.verify_unlock_wave"
THETA="$NODE/tmp/artifact/math/spine_potential/L527_g1_tower_kill/leads/tschakaloff_ramp_seed_irrationality"
PY="$NODE/tmp/venv/bin/python"
LOG="$NODE/harness/logs/theta"
(cd "$THETA" && "$PY" evidence/main.py)
for LEG in probe deep_probe audit_forms literature_window; do
  "$PY" "$THETA/evidence/util/$LEG.py" \
    --output "$LOG/author_${LEG}_result.json" \
    > "$LOG/author_${LEG}.txt"
done
(cd "$THETA/evidence" && "$PY" growing_gap_theta_check.py \
  "$LOG/author_growing_gap_result.json" > "$LOG/author_growing_gap.txt")
```

The printed transcripts and fresh JSON are preserved under `logs/theta/`.

There is no BANDFLOOR author-evidence command: both the lead directory and its
purported `evidence/` subtree are absent at the literal pin.  The preserved
absence/control transcript is `logs/bandfloor/independent.txt`.

There is likewise no author-evidence command under the commissioned L610 spare
path.  Its preserved absence/control transcript is
`logs/l610/independent.txt`.
