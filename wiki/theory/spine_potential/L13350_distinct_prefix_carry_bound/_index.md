---
name: theory/spine_potential/L13350_distinct_prefix_carry_bound
desc: "On a distinct shortcut orbit prefix the odd-step carry factor satisfies E_t^6<=6(t+1), bounding each state by its coefficient times a slowly growing factor."
tags: []
sources: []
id: L13350
statement: |
  For the positive shortcut map T(x)=x/2 for even x and (3x+1)/2 for odd x on the positive integers, and m>=1, put x_j=T^j(m), let o_t(m) be the number of odd states among x_0,...,x_(t-1), lambda_t(m)=3^o_t(m)/2^t and E_t(m)=product_(j<t, x_j odd)(1+1/(3x_j)). Then x_t=m lambda_t(m)E_t(m) for every t>=0. If x_0,...,x_t are distinct, then E_t(m)^6<=6(t+1), and hence x_t<=m lambda_t(m)[6(t+1)]^(1/6). No bound is asserted for a prefix that repeats.
status: proved
tier: 0
lean: Collatz.L13350.claim
depends_on: []
created: 2026-10-31T20:24:32Z
updated: 2026-11-10T01:57:08Z
---

# theory/spine_potential/L13350_distinct_prefix_carry_bound

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13350_distinct_prefix_carry_bound/_proof|_proof]]: On a distinct shortcut orbit prefix the odd-step carry factor satisfies E_t^6<=6(t+1), bounding each state by its coefficient times a slowly growing factor. Complete argument and scope.

***

The [proof](_proof.md) sorts the distinct odd states of the prefix and telescopes their carry factors against consecutive odd integers. It uses the exact positive carry and distinct positive integers; it does not apply to a dense sequence of real or 2-adic states. The same argument is a step in the proof of [[theory/spine_potential/L8946_subcritical_maximum_consumer/_index|the subcritical maximum consumer]].

## Roadmap

The bound is proved, and nothing remains open at its stated scope. Its consumers turn coefficient bounds into the orbit-height bounds of the [[research/spine_potential/late_source_green/excursion_bounds|excursion implications]].

## Verification

Author-recorded, tier 0. The proof is analytic. The [[research/spine_potential/late_source_green/packet_envelope/evidence/_index|exact evidence]] checks the polynomial identity of the proof for x<10000 and the bound on the distinct prefixes of its finite control orbits; these checks do not prove the universal statement. The declaration named in the `lean:` field, `Collatz.L13350.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and no independent review is asserted, so the card stays author-recorded (tier 0).
