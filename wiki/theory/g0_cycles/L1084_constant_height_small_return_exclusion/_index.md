---
name: theory/g0_cycles/L1084_constant_height_small_return_exclusion
desc: "At every constant height, returns between crossing seeds strictly decrease an ordinary positive integer source value; a cycle must leave that seed range."
tags: []
sources: []
id: L1084
statement: |
  Let w=(e_0,...,e_(2t-1)) be a word of positive integers of total 2a,
  with D=2^a-3^t>0. Define E_j=sum_(i<j)e_i and
  rho(w)=sum_(j<2t)3^(2t-1-j)2^E_j, and suppose every
  x_i=rho(rotation_i(w))/((2^a-3^t)(2^a+3^t)) is a positive integer.
  Put h_i=sum_(j<t)e_(i+j)-a and suppose |h_i|=H>0 for every i.
  Set b=3^v_3(2^H-1), c=(2^H-1)/b,
  U_i=2^(-min(h_i,0))(x_i-2^h_i*x_(i+t)),
  W_i=sign(h_i)*U_i/b.
  Then at some height-sign change h_(i+1)=-h_i,
  the output W_(i+1) is positive and 3W_(i+1)>=c.
status: proved
tier: 0
lean: Collatz.L1084.claim
depends_on: [L1069]
created: 2026-10-25T02:39:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L1084_constant_height_small_return_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_proof|_proof]]: A uniform gain bound from the two exceptional small-numerator prefixes, followed by strict decrease of an actual positive integer source value.

***

The [proof](_proof.md) gives a uniform, strict decrease for an ordinary
source value between consecutive reversals whose outputs are positive
crossing seeds. It has no height or period cutoff.

**Dependency role.**
[[theory/g0_cycles/L1069_half_arc_conductor_split/_index|The exact half-conductor coordinates]]
give integral differences, the two recurrences and the inverse source values.
The proof supplies the additional exponent-word estimate and uses positivity
and ordinary integrality of the reconstructed source value explicitly.

**Standing and remaining gap.** Author-recorded, tier 0. The declaration
named in the `lean:` field, `Collatz.L1084.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide); the Lean proof uses the coordinates of
L1069. No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the card stays
author-recorded (tier 0). This does not exclude
a source with a large positive reversal output, and it does not apply to
changing height magnitudes. It repairs
[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_index|the height-31 difference-only counterexample]]
by retaining the sum coordinate. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|uniform reconstruction sketch]]
still has those two coverage gaps and the separate coprime supplier gap.

## Roadmap

The stated constant-height small-return decrease is closed at author standing (tier 0), with `Collatz.L1084.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Close the large-reversal-output, changing-height, and coprime-supplier gaps recorded in [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|the uniform reconstruction sketch]].
