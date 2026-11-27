---
name: theory/g0_cycles/L11800_borrowed_clock_previous_label
desc: "L11800: No nonconstant localized previous-label charts cover all five labels with arbitrary borrowed clocks."
id: "L11800"
statement: "Put P_a(X)=[3^(a+4)(X+1)+2^(a+1)]/2^(a+8) for a in{0,1,2,3,4}. There exist nonconstant affine charts h_a(X)=lambda_a X+mu_a with lambda_a,mu_a in Z[1/6] and lambda_a nonzero, and finite binary words B_pa for every ordered pair(p,a), such that h_a P_a=T_Bpa h_p identically. Here T_0(x)=x/2 and T_1(x)=(3x+1)/2, words are in temporal order, empty words and arbitrary initial or final even steps are allowed, and there is no bound on chart coefficients, word lengths or odd-step allocations."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:56:08Z
---

# theory/g0_cycles/L11800_borrowed_clock_previous_label

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11800_borrowed_clock_previous_label/_refutation|_refutation]]: No nonconstant localized previous-label charts cover all five labels with arbitrary borrowed clocks.

***

The [refutation](_refutation.md) gives the exact argument and its limits.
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
