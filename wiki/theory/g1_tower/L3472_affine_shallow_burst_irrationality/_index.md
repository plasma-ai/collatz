---
name: theory/g1_tower/L3472_affine_shallow_burst_irrationality
desc: Two simultaneous Gaussian cancellations exclude rational banks for an affine family with unbounded shallow bursts and tending present-dominated depths.
tags: []
sources: []
id: L3472
statement: |
  Fix integers B>=7, C>=0 and D>=1, and put A=2B+1. Consider the
  shortcut parity tape obtained by concatenating, for b=0,1,2,...,
  the blocks 1^(Ab+D) 0 (110)^(Bb+C). Enumerate its odd-run depths
  as d_j; every intervening even gap is one. Put S_0=T_0=0,
  S_(j+1)=S_j+d_j, T_(j+1)=T_j+1+d_(j+1), and
  rho=-sum_(j>=0) 2^T_j/3^S_(j+1) in Q_2. Then rho is
  irrational. The tape is positional H1: its present-dominated
  depths tend to infinity, while the number of depth-two runs
  between successive deep runs tends to infinity. Its nonnegative
  real reset source converges. No rational original bank realizes
  this entire tape or an eventual tail of this form. This is a
  calibrated class exclusion, not L527. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T21:49:45Z
---

# theory/g1_tower/L3472_affine_shallow_burst_irrationality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3472_affine_shallow_burst_irrationality/_proof|_proof]]: A fixed shallow-run filter gives two partial-theta components whose simultaneous Gaussian remainder has a positive quadratic precision surplus.

[[theory/g1_tower/L3472_affine_shallow_burst_irrationality/evidence/_index|evidence/]]: Exact finite source, cancellation, valuation and denominator checks for four shallow-burst parameter triples.

***

**Standing.** Author-recorded, tier 0. The complete proof is in
[_proof.md](_proof.md). Exact finite checks test the source conversion,
the simultaneous cancellation, denominator clearing and unique least
dyadic error term. They are not independent verification.

**Significance.** The shallow blocks have unbounded length, and their
limiting deep-time proportion tends to the H1 boundary $2/5$ as $B$
increases. A fixed filter removes each repeated shallow block. Two
partial-theta components remain; cancelling both supplies an ordinary
height bound strictly below the dyadic precision.

**Scope.** Positional H1 uses the remaining length of the current
one-run as its depth, with depth zero at a zero. Present domination is
defined by the same discounted depth maximum as in
[[theory/spine_potential/L527_g1_tower_kill/_index|L527's tending-depth target]].
No infinite integer realization is assumed in defining the tape or its
compatible dyadic bank. The argument excludes every fixed rational bank.
It gives no supplier for arbitrary shallow blocks or arbitrary H1.

The finite-product identity is rederived for two components. L3432 is
the scalar Gaussian comparison, not an imported premise.
The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/shallow_block_filter|source-filter sketch]] records the exact cost of returning filtered
rows to the original bank and the remaining generalization.

**How to verify.** From the repository root, run
`uv run --no-sync python wiki/theory/g1_tower/L3472_affine_shallow_burst_irrationality/evidence/main.py`.
The proof covers all stated parameters; the entry point checks its
identities on a stated finite parameter grid.

## Roadmap

The calibrated irrationality statement is proved at author standing.
Arbitrary-H1 filtering and cancellation remain open on the linked
research page and are not part of this theorem.
