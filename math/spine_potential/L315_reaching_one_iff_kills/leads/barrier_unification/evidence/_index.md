---
name: spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/evidence
desc: |
  Five exact-integer/Boolean legs: live-row fidelity for every row the
  lead cites (fifteen tier-pinned carrying rows, ten quoted
  rows); the two direction-law premises (the ghost ray's strict
  divergence from size 4, the three closed T_{-1} cycles with
  their exact tree census at the certified counting exponent);
  the corrected universal-companion truth table and concrete
  some-companion countermodel;
  the Type-M ceiling dichotomy over the enumerated offset range;
  and the surviving ray at each checked finite modulus.
tags: []
sources: []
created: 2026-07-30T06:50:39Z
updated: 2026-07-31T21:32:31Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/evidence

[[spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/evidence/main.py|main.py]]: The five-leg exact-integer/Boolean check: ledger row fidelity, the two
free-upgrade premises, the corrected direction-law truth table
and countermodel, the (Nd) balanced-branching dichotomy, and the
finite-modulus surviving ray. Stdlib only, no floats; exit 0
only when every check passes.

[[spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/evidence/run.log|run.log]]: A reference transcript of a full-bound repaired run; carries no evidentiary weight — re-run the script.

[[spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/evidence/verify/_index|verify/]]: Preserved second-cycle legs and two-surface candidate verdict record for BARRIER.

***

`main.py` checks, in Python integers only: (leg 1) every ledger row the lead
cites is present and `proved`, with the tier pinned on the fifteen carrying
rows and deliberately unpinned on the quoted rows (L328, L568, L580, and the
backward-package cluster L49, L96–L101), so a refutation fails the leg while
a promotion of a tier-0 row does not; (leg 1b) the typed table re-derives exactly
`M=2; R=2; C=5` and agrees with the machine-read declaration; (leg 2a)
        the L34 ghost sizes from 4 increase strictly, never attain 1, and satisfy the
exact bound `d_m·4^m >= 4·5^m`; (leg 2b) the three `T_{-1}` cycles of 1, 5, 17
are closed, their trees partition `[1, N]` exactly, and each cousin tree's
count passes the exact test `count^2500 >= N^1093`; (leg 2c) the two
universal direction-law forms agree on the complete two-atom truth table,
while the concrete valuations `M=(COL=0,Q=0)` and `N=(COL=1,Q=0)` verify that
one recorded companion can upgrade although `COL` does not entail `Q`;
(leg 3) all enumerated
(WD)+(Nd) mixed-offset systems have balanced parity branching while the named
(Nd)-failing system sends every odd value to an odd value yet violates Ax3 by
order N; (leg 4) the partial-exactness ray at each checked modulus `2^k` takes
odd steps only, satisfies `Ax5_k` and Ax2 at `C1 = 2^k + 1`, and increases
strictly. Legs 2b and 3 are finite-range censuses corroborating cited
statements, never density theorems; leg 4 checks a prefix of a construction
proved on the lead page.

Rerun (from the repository root; `--root` defaults to the working directory):

```sh
python3 \
  math/spine_potential/L315_reaching_one_iff_kills/leads/barrier_unification/evidence/main.py \
  --root "$PWD"
```

Expected sentinel (final line):

```text
PASS: live rows stand, both free-upgrade premises and the corrected direction-law countermodel hold exactly, the Type-M ceiling dichotomy holds on the enumerated range, and the ghost survives affine exactness at every checked finite modulus
```
