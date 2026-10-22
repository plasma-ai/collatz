---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence
desc: |
  Exact positive-word controls, affine and canonical-window duals,
  typed matrix and signed-envelope depth-one certificates, and
  inverse-surgery controls. No solver is needed by the checker;
  no depth-two or all-depth SAT exclusion is certified.
tags: []
sources: []
created: 2026-10-21T06:46:04Z
updated: 2026-10-21T06:46:04Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/main.py|main.py]]: ...

***

The driver supports the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|residue-rank
SAT sketch]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/main.py
```

Default and `--quick` perform the same checks. Dependencies are
the Python standard library and the shared `tools` package. The
driver writes no files and runs in a few seconds. Every failed
obligation exits nonzero, also under `python -O`.

The checked scope is:

- All 33 and 65 generated rules at `B=1,2`: exact affine projection,
  incoming and internal labels, the exact positive left boundary,
  the terminal right guard and its two omitted incoming residues.
- Every valid mixed word of length at most four, 781 at each
  bound. All 1216 and 1254 literal rule applications are checked
  for projection and preserved labels. Depth-one applications also
  check the lexicographic rank; finite auxiliary preparation checks
  the actual next guarded shortcut step from every such word.
- Binary representations of every integer 1 through 512 at
  `B=1,2,3`, including one and forbidden terminal residues, and
  the positive `3x-1` / negative `3x+1` sign controls.
- The `110` positive family returning to a fixed residue with
  larger value, at `k=3,...,12`, `m=1,...,8`. The proof of the
  polynomial-rank obstruction is analytic, not an extrapolation
  of these finite controls.
- The exact rational identity in the L919 claim folder, at
  `evidence/assets/affine_prefix_dual.json`.
  The generator `util/affine_cost.py` constructs all 207 weak
  inequalities in 80 variables from the 65 rules. The asset's
  127 rule-row names must be exactly the complete set, and its
  69 nonzero nonnegative multipliers must cancel the negative of
  their sum coefficient by coefficient. An altered multiplier
  supplies a failing control. The asset was discovered by rational
  linear feasibility; the checker requires no solver or discovery
  log. This finite identity, together with the written reduction,
  proves the stated obstruction for all real coefficients in the
  specified additive affine-prefix class.
- All capped terminal-zero words at horizons `(B,r)` equal to
  `(2,1)`, `(2,2)`, `(2,3)`, `(3,1)`, `(3,2)`, `(4,1)`, a total
  of 652 words. Their gains are compared exactly with the unique
  maximum and their rational predecessors tested at actual large
  integer cylinders. Whole-survivor power-of-two completions are
  checked at `B=2`, `r=1,2,3`. The written inverse argument gives
  the statement for every `B>=2,r>=1`.
- Every local sufficient inequality for the scalar typed coercive
  certificate at `B=1` and the two-coordinate typed strict-left
  certificate. Both rank formulas are checked on the 781 mixed
  words of length at most four; all 1216 depth-one applications
  weakly decrease the scalar bound. Binary coercivity is checked
  for `n=1,...,512`. The local algebra and L922's written proof
  give the infinite conditional implication. The actual `3 -> 5`
  step rejects extending the scalar formula to `B=2`. Erasing the
  right charges or dropping binary growth gives failing controls.
- L921's `evidence/assets/terminal_affine_dual.json`: all 223 rows
  in 96 variables are reconstructed, the target set is checked
  against all 43 required rows, and 74 nonzero nonnegative rational
  weights cancel their sum exactly. Altered weights and omitted
  targets fail. The indicator of not being in residue seven is
  checked as an admissible rank with a strict `14 -> 7` drop,
  preventing the stronger, false conclusion of full invariance.
- L923's two canonical-window identities: the complete transition
  and terminal profiles for nine and 25 actual depth-two steps,
  respectively, at memory three and four. Every multiplier sign
  and every coefficient is checked. The written proof covers the
  smaller memory sizes and the powers-of-two coercivity failure.
  Changing a multiplier fails replay.
- L924's complete signed-envelope certificate at `B=K=1`, `S=d=2`.
  The checker reconstructs the entire six-state odd carry graph and
  both even graphs, checks every policy and rational potential
  inequality, and enforces the binary-length baseline. These finite
  graph conditions have the all-length implication proved in L924.
  Separate controls check the explicit rank formula through 4096,
  exact odd outputs below 2048, and the low-prefix graphs at
  `B=1,2,3`. Each component's failure when used alone is checked.
  Changed potentials, a missing reachable state, an erased baseline
  and a noncanonical zero final bit are rejected.

The code in `util/rewrites.py` is the literal rule specification
and local application engine. `util/affine_cost.py` constructs
linear forms independently of the retained multipliers;
`util/terminal_cost.py` adds the actual terminal charge and checks
L921's dual; `util/typed_bounds.py` composes the typed natural maps
and checks their local conditions. `util/binary_window.py` rebuilds
the signed-window identities, and `util/transducer.py` reconstructs
the exact carry graphs and replays signed-envelope certificates.
All assets are read by their repository-relative paths. There is no
hash condition or cached success used as a premise.

These are author checks. No external solver certificate from the
held source has been reconstructed, and no independently verified
standing is asserted. The driver proves neither depth-two
termination nor the full bounded-depth divergence exclusion.
