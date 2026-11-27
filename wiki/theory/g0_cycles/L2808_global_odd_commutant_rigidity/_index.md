---
name: theory/g0_cycles/L2808_global_odd_commutant_rigidity
desc: "Global positive integer odd commutants with nonexpansion and linear growth are identity or constant one; rational polynomials are rigid too."
tags: []
sources: []
id: L2808
statement: |
  Put O=1+2Z_2 and U(x)=(3x+1)/2^v_2(3x+1), defined off -1/3.
  Let f:O->O be 1-Lipschitz, map every positive odd integer to a
  positive odd integer, and satisfy f(U(n))=U(f(n)) for every such n.
  If f(n)<=Cn+B for fixed C,B>=0, then f is identity on O or constant
  one on O. In particular this holds for every finite synchronous
  binary Mealy map with those positivity and commutation properties.
  Separately, every F in Q[x] taking positive odd integers to positive
  odd integers and commuting with U on all of them is x or 1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:38:48Z
---

# theory/g0_cycles/L2808_global_odd_commutant_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2808_global_odd_commutant_rigidity/_proof|_proof]]: The 2-adic singularity, expanding integer inverse chains and polynomial coefficient identities give global rigidity.

***

**Standing.** Author-recorded proof, tier 0; no independent review or Lean
warrant. The [_proof.md](_proof.md) argument proves the singularity identity,
uses positive integer inverse chains, and treats the polynomial case separately.
It is not a classification of arbitrary non-affine operations.

**Scope.** Commutation is required on every positive odd integer. A map
commuting only on one supplied cycle need not commute on its infinite inverse
trees. Initial input delay also falls outside the synchronous nonexpansive
class. The
[[research/g0_cycles/nonaffine_words/integer_codes/_index|source-conditioned construction]]
uses both distinctions and retains an open target-selection obligation.

**Verification.** Read the complete written proof. The finite tests at
[[research/g0_cycles/nonaffine_words/integer_codes/evidence/_index|the evidence home]]
check inverse branch arithmetic and the polynomial counterexample, not the
universal theorem by enumeration.

## Roadmap

The stated global classes are classified at author standing. This does not
classify source-only maps or supply an ordinary cycle descent.
