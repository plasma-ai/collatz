---
name: theory/models_computation/L8432_cyclic_mean_integrality
desc: "A closed equal-type carry schedule pays precisely the determinant-coprime part of an actual-source weighted mean denominator."
tags: []
sources: []
id: L8432
statement: "Let q be positive and odd, and let X be a positive ordinary integer cycle of T_q(x)=x/2 for even x and (3x+q)/2 for odd x, of period N and odd count K. Fix actual source shifts d_i, positive integer weights a_i, L=sum a_i, and r>=1. Partition rN clocks into segments on which all source tracks and a prescribed output word have equal length and odd count, with L*c_output=sum a_i*c_input on each segment. Then the formal output closes at y=sum a_i*x_(t+d_i)/L. Its reduced denominator divides gcd(L,2^(rN)-3^(rK)). If this gcd is one, every output row is an ordinary positive integer with the prescribed physical parity, the original q, and a closed word of type (rN,rK). In particular every denominator supported on 2 and 3 is paid. Occurrence and interior height bounds are not asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:23:24Z
updated: 2026-10-28T08:23:24Z
---

# theory/models_computation/L8432_cyclic_mean_integrality

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8432_cyclic_mean_integrality/_proof|_proof]]: Affine induction, a denominator intersection, and the first wrong parity prove original-offset integer closure.

[[theory/models_computation/L8432_cyclic_mean_integrality/evidence/_index|evidence/]]: Public exact checks of actual-source carry means, all stated peak coefficients, complete cyclic witnesses, and finite counterexamples.

***

## Roadmap

The [proof](_proof.md) uses the closure of one ordinary source cycle,
not independent residue representatives. No mathematical obligation
remains for this conditional statement. Existence of the required
schedule and its strict height caps remain open in the
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/_index|whole-cycle surgery sketch]].

## Evidence and standing

Author-recorded, tier 0. No independent review or solution of L526 is
claimed. The [evidence](evidence/_index.md) reconstructs exact closed
examples and a residual denominator-five failure. The unbounded result
uses the written proof.
