---
name: theory/models_computation/L9498_paired_block_valuation_resets
title: "Unbounded resets of the paired block valuation ranks"
desc: "Individual block ranks exist, but literal switching edges defeat the combined-counter repair."
tags: []
sources: []
id: "L9498"
statement: "Let F_c(n)=(243n+c)/128 for c in {251,287}, on its positive integer domain, and V_c(n)=115n+c. On each c-edge nu2(V_c) drops by seven. For distinct c,cprime in {251,287} and any integer R>=7, there are positive unit sources n=1 mod3 with y=F_c(n) also a unit and in the cprime domain, whose ordered valuation pairs for (V_c,V_cprime) change from (9,2) to (2,R). No nonnegative linear combination of nu2(V_251), nu2(V_287), their maximum and minimum, binary length and a constant drops by at least one on every allowed unit block edge."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T14:43:32Z
---

# Unbounded resets of the paired block valuation ranks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9498_paired_block_valuation_resets/_proof|_proof]]: Congruences produce positive unit sources with arbitrary switching reset height.

[[theory/models_computation/L9498_paired_block_valuation_resets/evidence/_index|evidence/]]: Full-parity controls for the switching family and finite two-block cylinders.

***

**Statement.** Let F_c(n)=(243n+c)/128 for c in {251,287}, on its positive integer domain, and V_c(n)=115n+c. On each c-edge nu2(V_c) drops by seven. For distinct c,cprime in {251,287} and any integer R>=7, there are positive unit sources n=1 mod3 with y=F_c(n) also a unit and in the cprime domain, whose ordered valuation pairs for (V_c,V_cprime) change from (9,2) to (2,R). No nonnegative linear combination of nu2(V_251), nu2(V_287), their maximum and minimum, binary length and a constant drops by at least one on every allowed unit block edge.

**Standing.** Author-recorded, tier 0. No independent adversarial review or formal verification is claimed.

The [proof](_proof.md) gives a uniform positive-integer construction and a two-edge dual. The [exact controls](evidence/_index.md) replay full parity guards. This is a scoped obstruction for [[theory/models_computation/L9497_binary_block_integer_exclusion/_index|the open GE_bin target]], not an exclusion of its infinite inputs.

## Roadmap

The stated result is closed at author standing; its explicitly excluded extensions remain open.

[The coupled register construction](../../../research/models_computation/base_six_costs/registers.md) explains which payment and cone obligations remain toward convergence.
