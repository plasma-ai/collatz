# Lot 4 / L563 independent attack harness

This directory audits the frozen L563 artifact at commit
`f372071c8d662b6387106d16d5453362d52dcf81`.  Run from the worktree root.
Every search bound is explicit on the command line.

## Bootstrap

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
PIN=f372071c8d662b6387106d16d5453362d52dcf81
ART="$NODE/tmp/artifact_l563_20.4_fresh"
rm -rf "$ART"
mkdir -p "$ART"
git archive "$PIN" math/wall/wallk/L563_mirror_calculus_package \
  | tar -x -C "$ART"
python3 -m venv "$NODE/tmp/venv_l563_20.4"
PY="$NODE/tmp/venv_l563_20.4/bin/python"
CLAIM="$ART/math/wall/wallk/L563_mirror_calculus_package"
git show main.collatz.g2p:math/lemmas.md \
  > "$NODE/tmp/execute/live_lemmas_parent_l563.md"
```

The `rm -rf` target above is the one exact node-scratch extraction directory,
not a tracked path.  The execute pass archived any predecessor rather than
adopting it.

## Exact arithmetic

All verdict-bearing assertions use Python integers and `fractions.Fraction`.
There are no floating-point, `Decimal`, tolerance, NumPy, SymPy, or third-party
assertions.  Logarithmic inequalities are cleared to integer powers:
`2^A <= 2^c 3^i`, `2^(A+1) >= r 2^T`, or giant-integer comparisons between
rational powers.  `transfer_attack.py` uses deterministic pseudorandom large
words only to choose integer inputs; seed 563 is fixed and no probabilistic
inference is made.

## Rerun commands

```sh
"$PY" "$NODE/harness/lot4_l563/transfer_attack.py" \
  --binary-depth 14 --wide-depth 7 --max-letter 6 --large-cases 256

nice -n 5 "$PY" "$NODE/harness/lot4_l563/tail_attack.py" \
  --binary-depth 20 --wide-depth 7 --max-letter 6

"$PY" "$NODE/harness/lot4_l563/departure_attack.py" \
  --bits 26 --max-run 7 --measure-cutoff 64

nice -n 5 "$PY" "$NODE/harness/lot4_l563/gibbs_attack.py"

( cd "$CLAIM/evidence" && "$OLDPWD/$PY" main.py ) \
  > "$NODE/tmp/execute/author_l563_full_rerun.out"

"$PY" "$NODE/harness/lot4_l563/scope_attack.py" \
  --card "$CLAIM/_index.md" --proof "$CLAIM/_proof.md" \
  --evidence-card "$CLAIM/evidence/_index.md" \
  --main "$CLAIM/evidence/main.py" \
  --core "$CLAIM/evidence/util/mirror_core.py" \
  --gibbs "$CLAIM/evidence/util/gibbs_certificate.py" \
  --sbc-lead "$CLAIM/leads/sbc_criterion_reconstruction/_index.md" \
  --node "$NODE/NODE.md" \
  --author-output "$NODE/tmp/execute/author_l563_full_rerun.out" \
  --ledger "$NODE/tmp/execute/live_lemmas_parent_l563.md"
```

The scope leg expects the full author output named above; the preceding
subshell command generates it.

## Structural disjointness

- The frozen follower leg enumerates every odd start in a modulus for each
  small word, and the frozen SI/EP legs then evaluate plus-side carry formulae.
  `transfer_attack.py` instead solves one modular follower, simulates the
  Syracuse blocks forward for both signs, scans only smaller starts on a
  separate minimality grid, and reconstructs backward with the signed
  congruence.  This exposes a sign branch the frozen SI/EP routines never enter.
- The frozen NK leg counts a flat integer interval.  `departure_attack.py`
  partitions Haar measure into valuation and normalized-odd-part cylinders,
  then derives finite-ring counts algebraically.  Interval endpoint bugs and
  cylinder-partition bugs are different classes.
- The frozen Gibbs leg uses rational logarithm/exponential series with tail
  remainders.  `gibbs_attack.py` uses four dyadic algebraic root enclosures,
  each certified by a single integer-power inequality, and a separately
  certified explicit probability vector.  The two routes share neither an
  approximation series nor an optimization primitive.
- `tail_attack.py` is an additional direct exhaustive stress leg; it is not
  claimed as the required disjoint leg.

## Failing inputs and mutation controls

- `transfer_attack.py`: the claim itself fails at `c=-1,w=(1)`:
  `A=1,c_w=-1,r=x_end=1,Q=-2,gamma=1`.  The printed plus telescope gives
  zero and the signless peel returns `(2)`.  Further controls corrupt the
  follower carry sign and halve the tight Q bound at `w=(3)`.
- `tail_attack.py`: deleting the tail bound's main term fails at
  `tau=1,T=0` (count 2 versus 1); the binary-strength constant fails on the
  wider word `(4)` at `c_0=3` (`Q=14>12`); changing the specialization's
  factor 2 changes its exact rational right side.
- `departure_attack.py`: `j=0` makes the printed probability formula equal
  4; conditioning on `x=11 mod 32` makes the class pure L; retaining only
  odd part `1 mod 8` is class-sensitive and changes the law.  Conversely,
  retaining odd part in `{1,3} mod 8` is the genuine counterexample to the
  frozen no-refinement consequence: it halves every `(k,class)` cylinder.
- `gibbs_attack.py`: decrementing any of the four dyadic enclosure numerators
  fails its integer comparison; decrementing any log ceiling fails; duplicating
  G makes the partition bound exceed one.  The explicit rational vector has
  ratio above `0.35919`, so lowering the claimed bound to that value fails.
- `scope_attack.py`: adding the plus-side fence and signed peel numerator,
  weakening “no refinement” to the two displayed refinements, and adding
  `j>=1` each makes the corresponding defect detector go red.
