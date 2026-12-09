---
name: theory/g0_cycles/L2537_monotone_height_edit_closure
desc: "Ordered literal dictionaries admit a finite forced-edit rule finding the least target below a source height, with exact whole-conductor extensions."
tags: []
sources: []
id: L2537
statement: |
  Fix a cyclic source factorization u=u_1...u_N with D=2^A-3^K>0
  and maximum M. At unit i let t_(i,0),...,t_(i,L_i) be positive
  exponent words of the same length and exponent sum as u_i, ordered
  so that their affine forcing numerators rho_(i,j) strictly increase
  with j. For a choice vector c, form the complete closed target word
  v(c), and call it height-feasible when all its odd phases are <M.
  Starting from any vector a, repeatedly increase by one each coordinate
  whose current target unit has a phase >=M. If such a coordinate is
  already L_i, no height-feasible vector c>=a exists. Otherwise the
  procedure terminates at the componentwise least height-feasible
  vector c>=a. The procedure is finite and exact. From the least vector
  above zero, repeated one-coordinate increases followed by this closure
  reach every height-feasible vector. Filtering these vectors by
  gcd(D,rho_u)|rho_v retains the entire source conductor. For a primitive
  ordinary source, every retained nontrivial target has strictly smaller
  original rank (primitive odd period, maximum). Nonemptiness of the
  filtered set is not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2537_monotone_height_edit_closure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2537_monotone_height_edit_closure/_proof|_proof]]: Positive cyclic coefficients justify forced height edits; integer carries provide exact terminal and internal bounds.

[[theory/g0_cycles/L2537_monotone_height_edit_closure/evidence/_index|evidence/]]: Complete small height tests, exact forced edits and integer carry bounds, with full-G return witnesses at 91 and 497.

***

**Standing.** Author-recorded proof, tier 0. The
[_proof.md](_proof.md) proves the forced-edit rule and completeness
of its finite extension search. It does not assert a universal
conductor-preserving descent supplier.

For $B_s=(1^s,2,2)$, ordered rotations
$t_{s,c}=1^{s+1-c}3\,1^c$, $0\le c\le s+1$, give an actual
literal edit dictionary. The evidence retains two positive rational
sources with full gcds 91 and 497. The operation constructs targets
preserving these entire gcds and lowering the original maxima.
The binary restriction on the second source has over two million
full-conductor returns but none of lower original rank; a complete
forcing and period certificate proves this, rather than sampling.

**Verification.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L2537_monotone_height_edit_closure/evidence/main.py`.
The checker compares closure with complete small dictionaries,
replays the forced edits and their extensions, reconstructs every
literal edge, and verifies exact integer quotient and carry bounds.

## Remaining input

The operation uses one source's actual finite height, and its
extensions construct complete changed literal words. The further
claim that an ordinary source always has a conductor-preserving
height-feasible target remains unproved. The
[[research/g0_cycles/higher_support_literal_descent/joint_placements|joint-placement analysis]]
keeps that existence gap separate from the proved operation and from
arbitrary-source grammar coverage.

## Roadmap

The stated forced-edit closure rule is closed at author standing (tier 0; no independent review or Lean formalization). Proving that an ordinary source always admits a conductor-preserving height-feasible target and extending grammar coverage in [[research/g0_cycles/higher_support_literal_descent/joint_placements|the joint-placement analysis]] remain open.
