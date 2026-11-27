---
name: theory/g0_cycles/L2463_balanced_return_profiles
desc: "Balanced rational return cycles satisfy specified size bounds while an exact swap excludes ordinary integrality."
tags: []
sources: []
id: L2463
statement: |
  For A=110 and B=11100, coprime mechanical A/B words with
  S<R<2S and positive conductor have rational macro-coordinate cycles
  U=(x+5)/4 with valley ratio at most 9/8, full macro-boundary ratio
  less than 4/3, and U_min>(11/36)S/Lambda, where
  Lambda=(3R+5S)ln2-(2R+3S)ln3. Infinitely many such primitive
  words have U_min tending to infinity. Sufficiently large lower
  convergents satisfy the specified simple-run and repeated-simple-pair
  pin size inequalities and the L2921 arithmetic minimum upper bound.
  Nevertheless their numerator N and conductor Delta satisfy
  gcd(N,Delta)|11, so none is an ordinary positive cycle. This
  distinguishes those size inputs from exact ordinary divisibility;
  it does not rule out every inverse-cell or conductor-sensitive method.
status: proved
tier: 0
depends_on: ["L2921"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:14:42Z
---

# theory/g0_cycles/L2463_balanced_return_profiles

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2463_balanced_return_profiles/_proof|_proof]]: Complete author argument with its exact hypotheses, dependencies and controls.

[[theory/g0_cycles/L2463_balanced_return_profiles/evidence/_index|evidence/]]: Deterministic exact evidence for the stated domain, with no cached-success premise.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states
the complete argument and its limits. The [evidence](evidence/_index.md)
recomputes the declared exact checks. No independent review, Lean
verification or solution of L526 is claimed.

**Dependency roles.** [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
supplies only its arithmetic sector estimate when bounding these
rational minima. Their m>=33 is obtained directly from the profile
construction; its finite ordinary descent argument is not applied to
rational points. The band, unboundedness and swap calculations are
proved here.

The [[research/g0_cycles/integral_return_folding/closure_and_landing|closed-source
sketch]] uses the result only at its stated scope and retains the
missing ordinary-source coverage.

## Roadmap

The stated result has no remaining obligation at author standing.
The whole-source supplier remains open in the linked research account.
