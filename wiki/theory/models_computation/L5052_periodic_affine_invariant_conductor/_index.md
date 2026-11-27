---
name: theory/models_computation/L5052_periodic_affine_invariant_conductor
desc: The least eventual period of an affine shortcut invariant is odd, coprime to its multiplier, and divides its odd offset.
tags: []
sources: []
id: L5052
statement: |
  Let a>=3 be odd and c be an odd integer. Let A be a set and let
  f:Z_{>0}->A be ultimately periodic, with least eventual period q.
  Assume f(2n)=f(n) for every n>=1 and
  f(2n+1)=f(an+(a+c)/2) for all sufficiently large integers n
  (so the argument on the right is positive). Then gcd(q,2a)=1,
  q divides c, and q is a period of f on all positive integers.
  In particular c in {-1,1} forces f to be constant.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:45:18Z
updated: 2026-10-26T06:45:18Z
---

# theory/models_computation/L5052_periodic_affine_invariant_conductor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5052_periodic_affine_invariant_conductor/_proof|_proof]]: Minimal-period reduction and an affine commutator prove the period divisibility, with the rational finite-alphabet corollary.

***

## Statement and significance

The literal odd offset controls the possible period of an invariant
sequence. At offsets $+1$ and $-1$ every ultimately periodic invariant is
constant, for any odd multiplier $a\geq3$.

The [proof](_proof.md) removes factors of $2a$ from the least eventual
period, then compares the two affine compositions on the residue ring.
Their difference supplies translation by $c/2$.

For a finite-valued complex sequence, a rational generating function
implies eventual periodicity by its finite-state linear recurrence.
Consequently a rational Boolean invariant with $c=\pm1$ and $f(1)=0$
vanishes. This consumer applies equally to the $3x-1$ and $5x+1$ basin
controls, whose nonzero indicators are therefore nonrational.

The offset hypothesis has content: for $a=3,c=5$, the indicator of the
positive multiples of $5$ is invariant and has generating function
$z^5/(1-z^5)$ and value zero at $1$.

## Standing and verification

Author-recorded proof, tier 0. The proof supplies the whole stated result
and the finite-alphabet rationality corollary; no independent review or
Lean warrant is claimed. The finite residue calculation is symbolic for
arbitrary $q$, rather than a period census.

**Area frame.** The [[theory/models_computation/_index|models and computation
chapter]] places this theorem among exact finite representations of
integer dynamics. The [[research/basin_section_rigidity/_index|section
rigidity sketch]] consumes it after simultaneous-base rationality.

## Roadmap

The theorem has no remaining author proof gap. It supplies a consumer,
not the missing regularity of an arbitrary invariant Boolean sequence.
