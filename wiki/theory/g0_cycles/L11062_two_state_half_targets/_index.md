---
name: theory/g0_cycles/L11062_two_state_half_targets
desc: "Two affine state systems supply ordinary half targets for every order of the twenty-one-edge anticycle with four, five or six fixed edges per block."
tags: []
sources: []
id: L11062
statement: |
  Form a cyclic half path from an odd number J>=1 of copies of the
  twenty-one-edge anticycle in L11060, each preceded by l_j fixed edges,
  with l_j in {4,5,6}. Put t=21J+sum_j l_j and a=36J+sum_j l_j,
  and assume 3^t<2^a. If the complete S recurrence has positive ordinary
  integer phases, then there is a positive exponent word v of length t
  and clock a with (2^a-3^t) dividing rho(v). Its closed unit cycle is
  positive, ordinary, odd and nonfixed, with primitive odd period at most t.
  Consequently no globally least nonfixed primitive positive ordinary unit
  cycle of odd period 2t has this half path. The target need not satisfy
  the original height box. Arbitrary fixed-edge counts and arbitrary
  physical-source decompositions are not covered.
status: proved
tier: 0
depends_on: [L11060]
created: 2026-10-29T03:57:39Z
updated: 2026-10-29T03:58:30Z
---

# theory/g0_cycles/L11062_two_state_half_targets

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11062_two_state_half_targets/_proof|_proof]]: The ordinary boundary lattice admits two exact affine state systems; a reset gives a periodic state path and hence an ordinary nonfixed half target.

[[theory/g0_cycles/L11062_two_state_half_targets/evidence/_index|evidence/]]: Exact positive target words, affine state equations, source lattice checks and rational closed controls for the two-state half-target construction.

***

The [_proof.md](_proof.md) constructs a periodic two-state path and then
an admitted ordinary target. One letter resets the state; this removes
the obstruction of an odd number of state swaps. The construction applies
to every ordering and every number of blocks in the stated alphabet.

**Dependency roles.**
[[theory/g0_cycles/L11060_anticycle_conductor_resonance/_index|L11060 supplies the literal anticycle and the odd-block exclusion of 53 from the source conductor]].
The target words and the new state equations are checked directly here.
The stationary-factor negative spectrum is context, not a premise.

**Standing.** Author-recorded proof, tier 0. Exact evidence checks the
target words, affine identities, the ordinary boundary lattice and closed
rational controls. It does not exhibit an ordinary nonfixed source or
claim independent verification.

**Area frame.**
[[theory/g0_cycles/_index|The cycle chapter frames this admitted least-period descent]].
The
[[research/g0_cycles/full_u_weighted_selection/target_admission|half-target sketch distinguishes ordinary target admission from the additional height box and from the general supplier]].

## How to verify

Read the proof and run from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L11062_two_state_half_targets/evidence/main.py

The [evidence index](evidence/_index.md) gives its finite scope.

## Roadmap

The stated alphabet has a complete author argument. The remaining
twenty-one-edge problem allows fixed-edge counts outside {4,5,6}; its
complete conductor and actual order still have to supply a periodic
target or a strict ordinary cut. Arbitrary-source coverage is separate.
