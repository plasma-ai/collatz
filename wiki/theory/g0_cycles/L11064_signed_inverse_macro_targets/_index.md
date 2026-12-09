---
name: theory/g0_cycles/L11064_signed_inverse_macro_targets
desc: "A signed inverse lattice supplies ordinary half targets for every concatenation of three returning block patterns, including a zero-fixed-edge block."
tags: []
sources: []
id: L11064
statement: |
  Form a cyclic half path from an odd number J of copies of the
  twenty-one-edge anticycle in L11060, each preceded by l_j>=0 fixed
  edges. Assume that, after a cyclic rotation, the list of fixed-edge
  counts is a concatenation of the patterns (5), (4,5), and (4,0,5,5).
  Put t=21J+sum_j l_j and a=36J+sum_j l_j, and assume 3^t<2^a.
  If the complete S recurrence has positive ordinary integer phases,
  there is a positive exponent word v of length t and clock a with
  (2^a-3^t) dividing rho(v). Its closed unit cycle is positive, ordinary,
  odd and nonfixed, with primitive odd period at most t. Consequently
  no globally least nonfixed primitive positive ordinary unit cycle of
  odd period 2t has this half path. This is a box-free target; arbitrary
  block orders and arbitrary physical-source decompositions are not covered.
status: proved
tier: 0
depends_on: [L11060]
created: 2026-10-29T05:25:07Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L11064_signed_inverse_macro_targets

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11064_signed_inverse_macro_targets/_proof|_proof]]: The ordinary inverse lattice without a lower bound on fixed-edge counts, and six exact words closing three target patterns.

[[theory/g0_cycles/L11064_signed_inverse_macro_targets/evidence/_index|evidence/]]: Six exact returning target words and checks of the signed inverse lattice, ordinary local admission, rational closure and native controls.

***

The [_proof.md](_proof.md) derives an ordinary inverse coordinate valid
for every nonnegative fixed-edge count. Its additive term changes sign
at four. Six exact target words give three returning paths through four
boundary states. Concatenating those paths pays the periodic seam in
any order of the stated patterns.

**Dependency roles.**
[[theory/g0_cycles/L11060_anticycle_conductor_resonance/_index|L11060 supplies the literal source template and excludes 53 from the conductor for odd block count]].
The inverse coordinate, its essential residue condition and the six
target identities are proved here. The negative stationary-factor
spectrum is not a premise.

**Standing.** Author-recorded proof, tier 0. The
[evidence](evidence/_index.md) checks the explicit words, signed source
transport, ordinary local target admission and closed rational controls.
It supplies neither an ordinary nonfixed source nor independent review.

**Area frame.**
[[theory/g0_cycles/_index|The cycle chapter frames least-period descent]].
[[research/g0_cycles/full_u_weighted_selection/target_admission|The admission sketch distinguishes an ordinary box-free target from an additional height box]].
[[theory/g0_cycles/L11063_inverse_lattice_resets/_index|The four-through-seven construction uses the stronger inverse lattice available when every count is at least four]].
Here the returning pattern $(4,0,5,5)$ uses a negative additive term
and is outside that alphabet. No assertion that arbitrary sources admit
either decomposition is made.

## How to verify

Read the proof and run from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L11064_signed_inverse_macro_targets/evidence/main.py

## Remaining selection problem

The signed inverse coordinate applies to every order of this literal
template. A periodic choice of target words for an arbitrary such order
remains open. The finite returning paths proved here are constructions,
not a universal finite-state hypothesis.

## Roadmap

The stated signed inverse coordinate and six returning block-pattern constructions are closed at author standing (tier 0; no independent review or Lean formalization). Selecting a periodic target word for an arbitrary order of the literal template in [[research/g0_cycles/full_u_weighted_selection/target_admission|the target-admission sketch]] remains open.
