---
name: theory/g1_tower/L10760_one_flip_paid_space
desc: The complete one-flip prefix leaves a positive three-map allowance for a large short contact space, conditional on actual-clock separation.
tags: []
sources: []
id: L10760
statement: |
  Use the complete formal source starting with blocks (8,3),(8,3),(8,2)
  and, at each stage k>=1, the centrally flipped character signs of L10758
  at T=4^k-1 and depth d=k+8, with gap pairs (2,3) and (3,2).
  For C=20, b=2k+21, n=(T+1)/2+b<T and kappa=2b+2, the integer contact
  kernel contains j=kappa-20 independent pairs. For each pair whose original-bank
  coefficient form is nonzero, complete primitive division gives a guaranteed
  valuation-minus-log-height at least
  [(8-5log2(3))/3-1/42] kT+o(kT). The bracket exceeds 1/840.
  This bound alone does not assert either nonzero coefficients or a nonzero value on the bank.
  If the full common residual cross factor of these pairs is nonzero at
  w=2^(2d+9)/3^(2d+2) for cofinally many k, the compatible source is
  irrational. The same conclusion follows if at most20 exact local root
  repairs have total degree cost o(T) and total logarithmic relation cost
  o(kT). Both offset signs have this conditional conclusion. At multiplier5
  the corresponding pre-lattice leading allowance (8-5log2(5))/3 is negative.
  No actual-clock separation premise or arbitrary-H1 supplier is proved.
status: proved
tier: 0
depends_on: [L10758, L10759]
created: 2026-10-29T00:20:00Z
updated: 2026-10-29T00:31:43Z
---

# theory/g1_tower/L10760_one_flip_paid_space

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10760_one_flip_paid_space/_proof|_proof]]: Exact prefix counts and successive minima give a positive conditional margin without discarding the integer bank root.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
retains the full prefix, denominators, quotient norm and coefficient gcd.
The irrationality conclusion is conditional on the stated missing
separation or paid-repair premise. L527 remains open.

**Dependency roles.** [[theory/g1_tower/L10758_one_flip_contact_border/_index|L10758 supplies full contact rank]];
[[theory/g1_tower/L10759_bounded_contact_defect/_index|L10759 gives the degree20 common defect and the exact root-repair alternative]].

**How to verify.** Read the accounting proof and run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/evidence/main.py`
from the repository root. The finite controls do not supply the cofinal premise.

## Roadmap

The conditional size implication is closed at author scope. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/_index|short-space root and reduced relation-height problem remains open]],
followed separately by acquisition of such pairs for arbitrary H1.
