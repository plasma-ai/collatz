# UNDERCUT transcription and scope audit harness

This harness audits clause (D)'s inherited scope, refutes its advertised tight
case, and probes every author result family with a live-path mutation. It uses only the Python standard
library.  Every verdict-bearing comparison is an exact integer comparison;
floating-point arithmetic is absent.

From the worktree root, after extracting the pinned lead as described below:

```sh
ROOT=.fractal/main.collatz.g1.verify_mint_recycle
PYTHONDONTWRITEBYTECODE=1 python3 "$ROOT/report/harness/undercut/check.py"
for CASE in anchor delta tight boundary; do
  ! PYTHONDONTWRITEBYTECODE=1 python3 \
    "$ROOT/report/harness/undercut/check.py" --negative-control "$CASE"
done
PYTHONDONTWRITEBYTECODE=1 python3 \
  "$ROOT/report/harness/undercut/mutate_author.py" "$EVIDENCE" \
  --output-dir "$ROOT/tmp/undercut_mutations"
```

The exact negative-control inputs are:

- `anchor`: seed `447`, whose directly computed window anchors are
  `[4,9,15,23]`; replacing the final anchor by `22` fails;
- `delta`: the exact pair
  `(13^24*2^39, 40^24)`, whose true order is deliberately reversed;
- `tight`: the advertised tuple `x_(r_t)=13, J_t=1`; the control reverses
  the exact conclusion that no positive `Q_t` can realize it;
- `boundary`: standing saturation seed `2^16-3`, step `0`, where injecting
  `+1` into the shortcut image breaks the exact `y=x+1` step law.

The positive direct checker also runs 64 exact steps on each of
`2^N-1`, `2^N-3`, and `2^N-5` for `N=16,32,64`.  Thus its orbit-facing leg
has a named failing input rather than passing decoratively.

## Structural disjointness

The author's two orbit engines build suffix-maximum arrays and then walk
qualifying sources or pd-anchor chains forward.  `check.py` instead fixes the
candidate witness `447` first and evaluates the definitions by quadratic,
pairwise all-future comparisons: pd is checked against every later score and
each Phi anchor against every later in-window pd value.  It never imports the
author's classes, suffix arrays, chain walker, or mutation flags.  The
different algorithmic primitive isolates the witness from a suffix-scan or
chain-enumeration bug.

The direct scope probe obtains

```text
K=23, anchors=[4,9,15,23], p=15, p'=k*=r_t=23,
x_(r_t)=767, D_t=8, Q_t=1, h_t=1, J_t=7.
```

Using only the hypotheses repeated locally in (D), the tuple would ask for

```text
1 >= ((13^24*2^39)/(40^24))^7,
```

which is false because `13^24*2^39 > 40^24`. However, `p'` was introduced in
(B) as a target satisfying the same deep hypotheses, and this witness has
depth 8 with `K=23<30`; it is excluded on that inherited reading. The harness
therefore records the dual scope reading and does not call seed 447 a
counterexample. For an eligible cascade, applying (A) again at `p'=r_t`
forces `ceil(Q_t/5)=D_t`, hence `J_t=0` and the toll survives.

`mutate_author.py` plants separate red mutations in (A), (B), (C), (D),
pd-chain (i)--(v), and the aggregate PASS gate. Finally it changes the pd
script's computed floor-mutation count from
`546` to `0`; that result remains aggregate-green, exhibiting that the page's
advertised four-control firing sentence is not a gate.

The page's advertised tight case is outside its own hypotheses as well:
`x_(r_t)=13` forces `D_t=v2(14)=1`, whereas `Q_t>0` forces
`h_t=ceil(Q_t/5)>=1`, so `J_t=D_t-h_t<=0`, never `1`.

## Frozen author evidence

```sh
PIN=aca633b3f2da7d2e677e98f97ccf10bf3372f157
ROOT=.fractal/main.collatz.g1.verify_mint_recycle
FROZEN="$ROOT/tmp/undercut_frozen"
mkdir -p "$FROZEN"
git archive "$PIN" \
  math/spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary \
  | tar -x -C "$FROZEN"
EVIDENCE="$FROZEN/math/spine_potential/L527_g1_tower_kill/leads/undercut_clearance_dictionary/evidence"
cd "$EVIDENCE"
python3 independent_converge_check.py
python3 pd_block_chain.py
python3 main.py
```

The mutation runner copies the frozen input to a fresh temporary directory
for each case; it never changes the frozen bytes.  A 120-second fail-loud cap
applies separately to every mutated run.
