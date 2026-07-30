# Lot 2 L571 verifier harness

This is a fresh-context, exact-arithmetic attack harness for frozen L571 at
`f372071c8d662b6387106d16d5453362d52dcf81`.  All verifier legs use only
Python integers, sets, and `fractions.Fraction`; they use no floating point,
sampling, author-module import, or unbounded search.

## Bootstrap

Run from the worktree root:

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
python3 -m venv "$NODE/tmp/venv"
"$NODE/tmp/venv/bin/pip" install \
  'typer==0.27.0' 'plasma-wiki==1.2.0'
mkdir -p "$NODE/tmp/artifact"
git archive f372071c8d662b6387106d16d5453362d52dcf81 \
  math/wall/wallb/d4_d5/L571_affine_collapse_repair \
  math/g0_cycles/L167_marf_no_decrease_certificate \
  tools \
  | tar -x -C "$NODE/tmp/artifact"
```

The two third-party pins are needed only by the frozen author drivers through
the frozen `tools/` package.  The three independent verifier legs are
standard-library-only.

## Independent legs

### Affine collapse and family bijections

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
"$NODE/tmp/venv/bin/python" \
  "$NODE/harness/lot2_l571/affine_attack.py" \
  --depth 24 --radius 4095 --lift-depth 12
```

This attacks clauses (i) and (iv) over all six \((q,c)\), positive and
negative odd starts, and the \(k=0\) boundary.  It is structurally disjoint
from the author route: the author forward-scans every residue class and then
collects words; this leg constructs each word's class by incremental 2-adic
lifting and separately evolves the odd Syracuse aggregation.  The differing
primitive removes full-residue enumeration order and author-helper bug
classes.

Failing inputs: corrupting the affine carry recurrence makes an identity fail;
replacing the anchor denominator \(q-2\) by \(q+2\) makes a lifted all-ones
class disagree.  Both mutations are executed and must be reported as detected.

### Exclusion sub-ledger, non-eating, and twin transport

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
"$NODE/tmp/venv/bin/python" \
  "$NODE/harness/lot2_l571/ledger_attack.py" \
  --representative 1 7 --representative 2 8 --representative 4 10 \
  --max-layer-depth 12
```

This materializes the family sets directly from their valuation and
divisibility definitions over complete periods.  It checks exact layer
densities, three common-period censuses, all 72 full-grid/deep-offset rational
totals, CRT shares recovered from the actual classes, and twin negation.

Failing inputs: the old parameter price \(1/256\) in place of the compound
member price \(1/512\), boundary residue 171 in place of 170, or deletion of
the compound family from the five-family total.  All three mutations are
executed and must be detected.

### L167 citation-fit / tuned-observable attack

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
ART="$NODE/tmp/artifact"
"$NODE/tmp/venv/bin/python" \
  "$NODE/harness/lot2_l571/citation_fit_attack.py" \
  --l571-index \
    "$ART/math/wall/wallb/d4_d5/L571_affine_collapse_repair/_index.md" \
  --l571-proof \
    "$ART/math/wall/wallb/d4_d5/L571_affine_collapse_repair/_proof.md" \
  --l167-proof \
    "$ART/math/g0_cycles/L167_marf_no_decrease_certificate/_proof.md" \
  --max-k 12 --t-count 4 --w-count 64
```

This is the load-bearing refutation leg.  It independently constructs 3,072
standard JUMP_X1 windows and proves that the legal, window-tuned L167
observable \(u_K(x)=x+2^K\) changes the recession direction from pure
\(e_{x+1}\) to \(e_{x+1}-e_{u_K}\).  It then checks the frozen citation
boundary: L167 itself says C3 is lost and a per-form augmented family is
required, whereas L571's off-exceptional-set survival argument treats only its
standard four families and the \(K=1\) compound family.  This is structurally
disjoint from both author drivers: neither author driver constructs or checks
the missing augmentation's survival outside an arbitrary density-zero set.

Failing inputs: a synthetic L571 proof text that explicitly supplies an
AP-tail survival discharge for the \(x+2^K\) augmented family makes the gap
detector fail; a synthetic restriction to U_PRIMARY removes the general scope;
changing the tuned form to \(x+2^K+1\) destroys the exact \(-(K+t)\)
increment.  All three controls are executed and must be detected.

## Frozen author baselines

These reruns are baselines, not independent legs:

```sh
NODE=.fractal/main.collatz.g2p.verify_g2p_pool1
ART="$NODE/tmp/artifact"
PYTHONPATH="$ART/tools" "$NODE/tmp/venv/bin/python" \
  "$ART/math/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/main.py"
PYTHONPATH="$ART/tools" "$NODE/tmp/venv/bin/python" \
  "$ART/math/g0_cycles/L167_marf_no_decrease_certificate/evidence/main.py"
```

The first prints 12 checks.  The second prints 23 checks, including the
32/32 fixed certificate count and the tuned-observable *exclusion*; it does
not construct the prose-required per-form augmentation.
