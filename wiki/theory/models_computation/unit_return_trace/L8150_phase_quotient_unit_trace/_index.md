---
name: theory/models_computation/unit_return_trace/L8150_phase_quotient_unit_trace
title: "A moving unit phase restores quotient commutation"
desc: "A moving unit phase restores quotient commutation."
id: "L8150"
statement: "Let G=Z/DZ with D>=1 coprime to 2m, m odd, and let O be the orbit of u in G under division by 2 and m. On Z[O times G], put F_a(p,g)=(a^(-1)p,a^(-1)g) for a=2,m and U(p,g)=(p,g+p). Then U commutes with both F_a and induces a chain map of their length-two Koszul complex. Its degree-zero trace is D if u=0 and zero otherwise; its full alternating trace is zero."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# A moving unit phase restores quotient commutation

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8150_phase_quotient_unit_trace/_proof|_proof]]: Exact argument, hypotheses, and limitations.

***

Let G=Z/DZ with D>=1 coprime to 2m, m odd, and let O be the orbit of u in G under division by 2 and m. On Z[O times G], put F_a(p,g)=(a^(-1)p,a^(-1)g) for a=2,m and U(p,g)=(p,g+p). Then U commutes with both F_a and induces a chain map of their length-two Koszul complex. Its degree-zero trace is D if u=0 and zero otherwise; its full alternating trace is zero.

For the actual original-unit lattice classes of the terminal, 19/5,
5/7, and two production-five fixtures, the degree-zero traces are
1,0,0,3,3. This successful phase repair takes place in a finite quotient;
it does not identify a literal relative trace carrying ordinary height.

## Evidence and standing

Author-recorded tier 0. [_proof.md](_proof.md) gives the argument
and its scope; no independent review or Lean warrant is asserted.
[[research/models_computation/unit_return_trace/word_boundaries/evidence/_index|The shared executable evidence reconstructs the exact inputs and states the finite coverage]].

## Roadmap

The stated argument is complete at author level.
[[research/models_computation/unit_return_trace/word_boundaries/_index|The complete cycle-exclusion sketch keeps the remaining lattice and literal-height compatibility gaps explicit]].
