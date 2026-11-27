---
name: theory/models_computation/sparse_transport/L8068_equal_multiplier_digit_growth
title: "L8068: Two equal-multiplier words have unbounded normalized digit size"
desc: "Two equal-multiplier words have unbounded normalized digit size."
tags: []
sources: []
id: "L8068"
statement: "For k>=3 consider the two all-A closed reserve words with source reserves (9,7k-5,2,...,2) and (9,2,...,2,7k-5), each containing k-2 twos and with terminal reserve 9. In the exact mixed coordinate t their maps are 2^(30k)t'=3^(19k)t+d_e and 2^(30k)t'=3^(19k)t+d_l. Their translation difference is positive with v2(d_l-d_e)=9 and v3(d_l-d_e)=6. Setting K_k=(d_l-d_e)/(2^9*3^6) gives K_k/3^(19k) tending to infinity. Every finite concatenation is admitted by the complete positive-source constructor. The specified buffered four-block witnesses at k=48,64,96 additionally retain canonical rank at least their unchanged original R throughout the checked prefix and mixed trajectory, while K_k>3^(19k). No uniform occupation or extinction conclusion is asserted."
status: "proved"
tier: 0
depends_on: ["L8060"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T17:43:34Z
---

# L8068: Two equal-multiplier words have unbounded normalized digit size

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8068_equal_multiplier_digit_growth/_proof|_proof]]: Two equal-multiplier words have unbounded normalized digit size.

***

For k>=3 consider the two all-A closed reserve words with source reserves (9,7k-5,2,...,2) and (9,2,...,2,7k-5), each containing k-2 twos and with terminal reserve 9. In the exact mixed coordinate t their maps are 2^(30k)t'=3^(19k)t+d_e and 2^(30k)t'=3^(19k)t+d_l. Their translation difference is positive with v2(d_l-d_e)=9 and v3(d_l-d_e)=6. Setting K_k=(d_l-d_e)/(2^9*3^6) gives K_k/3^(19k) tending to infinity. Every finite concatenation is admitted by the complete positive-source constructor. The specified buffered four-block witnesses at k=48,64,96 additionally retain canonical rank at least their unchanged original R throughout the checked prefix and mixed trajectory, while K_k>3^(19k). No uniform occupation or extinction conclusion is asserted.

## Conventions and scope

All finite witnesses keep n,R=n+1,m=(3n+11)/4 and alpha_n=4/R^2. The unbounded digit-ratio theorem quantifies over the displayed blocks and their admitted finite words; its unpaid-window clause is only the three stated finite witnesses.

**Dependency roles.** [[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 supplies guarded A maps, complete original lifts and exact mixed paths]].

## Standing and verification

The proof is complete at author-recorded tier 0. No independent review or formal verification is asserted. The [proof](_proof.md) states the full scope. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/selection/_index|The exact evidence reconstructs the sources, polynomial forms and control witnesses]].

## Roadmap

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_selection|The selection sketch keeps the quantitative source estimate and full positive exit occupation open]]. No further step is required for this stated lemma.
