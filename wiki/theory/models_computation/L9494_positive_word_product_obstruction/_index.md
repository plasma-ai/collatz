---
name: theory/models_computation/L9494_positive_word_product_obstruction
title: "Positive word products cannot pay the unit edges"
desc: "A local positive-separator estimate and literal affine digit windows exclude an entire matrix class."
tags: []
sources: []
id: "L9494"
statement: "For every radix b=2^a*3^c with integers a,c>=1, no full canonical LSB-first readout h(n)=o*M_last*...*M_first*v with nonnegative integer digit matrices and vectors, and with a strictly positive product for some nonempty digit word, satisfies h(n)-h(T(n))>=n mod 2 on every n>1 not divisible by 3. In base six such a readout cannot even satisfy h(n)-h((243n+287)/128)>=1 on every positive unit n=91 mod128. T is the shortcut 3n+1 map halted at 1."
status: "proved"
tier: 0
depends_on: ["L9491"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T14:43:32Z
---

# Positive word products cannot pay the unit edges

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9494_positive_word_product_obstruction/_proof|_proof]]: A local lower bound avoids nonlocal gaps between missing separators.

[[theory/models_computation/L9494_positive_word_product_obstruction/evidence/_index|evidence/]]: Exact affine identities and bulk counts calibrate the analytic proof.

***

**Statement.** For every radix b=2^a*3^c with integers a,c>=1, no full canonical LSB-first readout h(n)=o*M_last*...*M_first*v with nonnegative integer digit matrices and vectors, and with a strictly positive product for some nonempty digit word, satisfies h(n)-h(T(n))>=n mod 2 on every n>1 not divisible by 3. In base six such a readout cannot even satisfy h(n)-h((243n+287)/128)>=1 on every positive unit n=91 mod128. T is the shortcut 3n+1 map halted at 1.

**Standing.** Author-recorded, tier 0. No independent adversarial review or formal verification is claimed.

The [proof](_proof.md) supplies the local separator lower bound and both literal affine families.

**Dependency roles.** [[theory/models_computation/L9491_mixed_radix_additive_obstruction/_index|L9491]] supplies only its explicit one-window arithmetic-progression count, specialized to the slopes in the proof. No residual sparse-matrix classification is used.

The [finite calibration](evidence/_index.md) checks affine identities and bulk counts, not the limiting argument.

## Roadmap

The stated result is closed at author standing; its explicitly excluded extensions remain open.

[The coupled register construction](../../../research/models_computation/base_six_costs/registers.md) explains which payment and cone obligations remain toward convergence.
