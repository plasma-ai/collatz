---
name: theory/g0_cycles/L11799_forcing_43_return_dictionary
desc: "L11799: Exact forcing-43 dictionary for the missing-43 return class."
id: "L11799"
statement: "For a>=0 put P_a(X)=[3^(a+4)(X+1)+2^(a+1)]/2^(a+8), H(X)=(40X-3)/43, and let Q_a be the unit odd word 1^(a+3),5. Then H P_a=Q_a H. For a complete padding word, positive odd integer canonical anchors X_i with 43 not dividing 40X_i-3 correspond bijectively to positive integer 3x+43 cycles of the concatenated Q_a shape whose block starts are 37 modulo80 and whose values are 43-units, through w_i=40X_i-3. Every intermediate odd-word division is exact. Each integer canonical anchor satisfies X_i=50 modulo81 and hence X_i>=131, and every phase of the forcing-43 word is2 modulo15. To identify the original missing-43 physical cycle class, its odd number of returns, full physical minimum, distinctness and least-period assumptions must additionally be retained."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:56:08Z
---

# theory/g0_cycles/L11799_forcing_43_return_dictionary

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11799_forcing_43_return_dictionary/_proof|_proof]]: Exact forcing-43 dictionary for the missing-43 return class.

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
