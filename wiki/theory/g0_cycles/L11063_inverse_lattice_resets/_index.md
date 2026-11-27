---
name: theory/g0_cycles/L11063_inverse_lattice_resets
desc: "The ordinary inverse lattice supplies one affine reset system for every order of the twenty-one-edge template with four through seven fixed edges."
tags: []
sources: []
id: L11063
statement: |
  Form a cyclic half path from an odd number J>=1 of copies of the
  twenty-one-edge anticycle in L11060, each preceded by l_j fixed edges,
  with l_j in {4,5,6,7}. Put t=21J+sum_j l_j and a=36J+sum_j l_j,
  and assume 3^t<2^a. If the complete S recurrence has positive ordinary
  integer phases, there is a positive exponent word v of length t and
  clock a with (2^a-3^t) dividing rho(v). Its closed unit cycle is positive,
  ordinary, odd and nonfixed, with primitive odd period at most t.
  Consequently no globally least nonfixed primitive positive ordinary
  unit cycle of odd period 2t has this half path. This is a box-free target;
  arbitrary fixed-edge counts and arbitrary source decompositions are
  not covered.
status: proved
tier: 0
depends_on: [L11060]
created: 2026-10-29T04:58:58Z
updated: 2026-10-29T05:01:24Z
---

# theory/g0_cycles/L11063_inverse_lattice_resets

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11063_inverse_lattice_resets/_proof|_proof]]: An inverse three-adic lattice admits a complete two-state reset table; its periodic target pays ordinary admission before leastness.

[[theory/g0_cycles/L11063_inverse_lattice_resets/evidence/_index|evidence/]]: Exact words and executable checks for the inverse-lattice reset table, ordinary local transport, complete rational seams and native controls.

***

The [_proof.md](_proof.md) uses both the forward and inverse ordinary
boundary lattices. In the coordinate $V=(251N-16)/(16\cdot3^{25})$,
one positive affine coefficient admits two boundary states. A four-block
swaps them; each other allowed block resets both to the same state.
The construction therefore supplies a periodic target in every order,
with no bound on the number of blocks.

**Dependency roles.**
[[theory/g0_cycles/L11060_anticycle_conductor_resonance/_index|L11060 supplies the literal source template and the odd-block exclusion of 53 from the conductor]].
The inverse lattice, target words and reset equations are proved here.
The negative stationary-factor spectrum is context, not a premise.

**Standing.** Author-recorded proof, tier 0. The
[evidence](evidence/_index.md) checks the eight words, their exact affine
identities, ordinary local transport and rational closed controls. It
does not exhibit an ordinary nonfixed source or supply independent review.

**Area frame.**
[[theory/g0_cycles/_index|The cycle chapter frames the least-period descent]].
[[research/g0_cycles/full_u_weighted_selection/target_admission|The half-target sketch distinguishes admission from the additional height box]].
[[theory/g0_cycles/L11062_two_state_half_targets/_index|The forward-lattice construction supplies the alphabet {4,5,6}]].
Here the inverse lattice permits a different coefficient and also admits
seven-blocks. The pattern $(4,6,6,7,5)$ and every mixture of it with
four-blocks are included.

## How to verify

Read the proof and run from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L11063_inverse_lattice_resets/evidence/main.py

## Roadmap

The stated alphabet is complete. Arbitrary fixed-edge counts still
require an order-dependent periodic target or a strict ordinary cut.
The inverse coordinate and its residue condition remain valid whenever
all fixed-edge counts are at least four. They are a further ordinary
input for that problem, not a solution of its selection step.
