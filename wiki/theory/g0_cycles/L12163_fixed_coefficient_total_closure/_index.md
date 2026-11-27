---
name: theory/g0_cycles/L12163_fixed_coefficient_total_closure
desc: "One fixed coefficient and total closure over every nonnegative block label force the physical two-sheet target, even with infinite states and unbounded power-three denominators."
tags: []
sources: []
id: L12163
statement: |
  Let g=1004872583, gamma in Z[1/3], and S be a nonempty set
  of rational numbers delta with v2(delta)=0. For every delta in S and
  every integer l>=0, assume there are delta' in S and a positive
  exponent word w of length 21+l and clock 36+l satisfying
  rho(w)=gamma*2^l*g+2^(36+l)*delta'-3^(21+l)*delta.
  Then gamma=53*2^26/3^13 and S contains
  delta_A=-50264659/3^13 and delta_B=-40698721/3^13.
  Every label swaps these two corrections by the physical words in the proof.
  Every periodic correction path lies in the finite subset of S of reduced
  denominator dividing 3^13. There are arbitrarily large odd J for
  which the abstract order 4^(J-1),(4+1398020), with totals
  t=25J+1398020 and a=40J+1398020, has 3^t<2^a and no periodic
  correction path in any such S.
  These orders are not asserted to be ordinary sources. The conclusion
  does not rule out partial graphs, source-dependent coefficients with
  only the transitions required by that source, or coefficients varying
  along the path.
status: proved
tier: 0
depends_on: [L11060]
created: 2026-10-29T09:05:00Z
updated: 2026-10-29T09:12:34Z
---

# theory/g0_cycles/L12163_fixed_coefficient_total_closure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12163_fixed_coefficient_total_closure/_proof|_proof]]: A complete paired-shadow carry reduction classifies total closure with a fixed coefficient and identifies its physical odd-seam obstruction.

[[theory/g0_cycles/L12163_fixed_coefficient_total_closure/evidence/_index|evidence/]]: Complete carry paths, shadow counterexamples, symbolic physical words and replay of the constant-four graph premise.

[[theory/g0_cycles/L12163_fixed_coefficient_total_closure/inverse_tree|inverse_tree]]: Exact restricted-lattice inverse enumeration, with reduced denominator depth and a complete finite first-hit reduction.

[[theory/g0_cycles/L12163_fixed_coefficient_total_closure/shadows|shadows]]: Correct valuation range, eventual suffix identity and the overflow case, with exact local counterexamples to stronger shadow assertions.

***

The [_proof.md](_proof.md) reduces unbounded denominator depths to
a finite carry calculation without imposing a depth cutoff. The
[shadow lemma](shadows.md) retains the necessary valuation qualification
and the case in which a block ends inside an exponent-one run.

**Dependency roles.**
[[theory/g0_cycles/L11060_anticycle_conductor_resonance/_index|L11060 supplies the literal source template and its forcing-251 physical control]].
[[research/g0_cycles/full_u_weighted_selection/resonant_selection|The resonant-selection argument supplies the complete constant-four graph and its cycle interval]].
Its executable graph is replayed by this owner's default evidence driver.
The [inverse-tree reduction](inverse_tree.md) gives an alternative exhaustive
formulation on the restricted denominator lattice; it is not a denominator
cutoff in the present proof.

**Standing.** Author-recorded proof, tier 0. No independent review or
solution of the complete ordinary half-target implication is claimed.

**Area frame.**
[[theory/g0_cycles/_index|The cycle chapter supplies the least-period descent context]].
[[research/g0_cycles/full_u_weighted_selection/actual_order_selection|The selection sketch distinguishes the full ordinary implication from these literal-template results]].

## How to verify

Read the proof and shadow lemma, then run from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L12163_fixed_coefficient_total_closure/evidence/main.py

The [evidence index](evidence/_index.md) states the complete domains and
retained controls. The result classifies a sufficient design, not all
ordinary target selection. In particular,
[[theory/g0_cycles/L11064_signed_inverse_macro_targets/_index|L11064 supplies selected returning patterns with a different coefficient and partial transitions]].

## Roadmap

The stated total-closure classification is closed at author standing. Source-conditioned partial transitions and moving coefficients remain open in the linked selection sketch.
