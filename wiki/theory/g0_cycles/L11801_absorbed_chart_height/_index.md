---
name: theory/g0_cycles/L11801_absorbed_chart_height
desc: "L11801: Absorbed chart height certificates are dominated by the source residue cylinder."
id: "L11801"
statement: "Let x>=5 be rational with odd denominator, let h(X)=(A X+B)/(2^b 3^m) with integers A>0,B and b,m>=0, and suppose h(r)>0 for every integer r>=5 and h(x) is 2-adically integral. Follow a binary unit Collatz prefix of t shortcut steps selected by the actual 2-adic parities of h(x), with O>=m odd steps. If its rational endpoint y satisfies0<y<1, then x is strictly less than the least integer r>=5 congruent to x modulo2^(t+b). In particular such a prefix contradicts x being an ordinary integer. More generally, after at least m odd steps a parity-valid prefix from h(X) at an ordinary integer X has an ordinary integer endpoint. This conclusion does not itself supply such a prefix uniformly over closed source words."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:56:08Z
---

# theory/g0_cycles/L11801_absorbed_chart_height

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11801_absorbed_chart_height/_proof|_proof]]: Absorbed chart height certificates are dominated by the source residue cylinder.

***

The [proof](_proof.md) gives the exact argument and its limits.
The [[theory/g0_cycles/_index|cycle chapter]] places this conditional method
within the positive-cycle problem. The
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/_index|cyclic shared-value transport sketch]]
explains the remaining global supplier and the roles of the controls.

**Standing.** Author-recorded, tier0. No independent review is claimed.

## How to verify

Read the argument and run the
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/evidence/_index|complete exact replay]]
from the repository root. The computation checks its stated finite domains;
it does not prove an infinite supplier or L526.

## Roadmap

The stated result is complete at author standing. Admission and compatible
closure for every remaining actual integer source remain open.
