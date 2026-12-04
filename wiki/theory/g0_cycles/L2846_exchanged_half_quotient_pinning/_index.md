---
name: theory/g0_cycles/L2846_exchanged_half_quotient_pinning
desc: "Canonical endpoint bounds pin the two half quotients to one quotient and a bounded digit, while retaining the zero case."
tags: []
sources: []
id: L2846
statement: |
  Let e,f be positive t-letter words of totals a+h,a-h, with
  h>=0, A=3^t, T=2^a>A, q=2^h, P=qT, Q=T/q and D=T-A.
  Let r,s be their least positive odd itinerary residues for 3x+1,
  and R,V their endpoints. For positive ordinary paths write
  x=r+2Pk, X=R+2Ak, y=s+2Ql, Y=V+2Al. If X=y and Y=x,
  then j=l-qk is an integer with 0<=j<q,
  R-s=2Dk+2Qj, V-r=2Dqk-2Aj, and Dk+Qj<A.
  Writing kappa=qk+l gives k=floor(kappa/(2q)) and
  kappa mod (2q)<q. Conversely, the two displayed equations with
  nonnegative k and l=qk+j give X=y and Y=x.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:17:12Z
updated: 2026-10-27T18:17:12Z
---

# theory/g0_cycles/L2846_exchanged_half_quotient_pinning

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2846_exchanged_half_quotient_pinning/_proof|_proof]]: Canonical endpoint bounds pin the two half quotients to one quotient and a bounded digit, while retaining the zero case.

***

Canonical endpoint bounds pin the two half quotients to one quotient and a bounded digit, while retaining the zero case.

**Standing.** Complete author-recorded proof, tier 0.
No independent review or formal verification is claimed. The
[argument](_proof.md) supplies the exact statement's warrant.
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/_index|The inverse-digit sketch]] explains the role and
retains the open ordinary-source-to-target implication. Its
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/evidence/_index|exact executable evidence]] reconstructs the
witnesses, complete control cells and explicitly bounded tests.

## Roadmap

No obligation remains for the quotient identities. The zero quotient and zero digit remain allowed; excluding that unit source case or producing a legal ordinary half target is open.
