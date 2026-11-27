---
name: theory/models_computation/sparse_transport/L8067_balanced_difference_source_transfer
title: "L8067: Balanced differencing preserves the source-height obligation"
desc: "Balanced differencing preserves the source-height obligation."
tags: []
sources: []
id: "L8067"
statement: "Let A=3^40, B=2^63, D=3^19, C=8D+2^33 and H=A-B. On an actual positive balanced-pair path B y_(n+1)=A y_n+C+D epsilon_n, epsilon_n in {0,1}, the integers W_n=(y_(n+1)-y_n)/D are positive for n>=1 and satisfy B W_(n+1)=A W_n+epsilon_(n+1)-epsilon_n. An infinite path has a real xi>0 with |W_n-xi(A/B)^n|<1/A and no eventually periodic epsilon tail. Its binary series E and difference series F obey X F=(1-X)E-epsilon_0. Their actual 2-adic targets beta=-A(Hy+C)/(DH) and beta_F=-AW are related by (1-q)beta-epsilon_0=q beta_F, q=B/A. Every integer approximation form transfers in both directions with at most one degree and fixed norm factors; for the forward transfer the cleared integers obey I_F=(H/t)I_E, where t is the reduced denominator of beta and t divides H. Thus differencing alone removes neither evaluated cancellation nor original-source height."
status: "proved"
tier: 0
depends_on: ["L8064"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T17:43:34Z
---

# L8067: Balanced differencing preserves the source-height obligation

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8067_balanced_difference_source_transfer/_proof|_proof]]: Balanced differencing preserves the source-height obligation.

***

Let A=3^40, B=2^63, D=3^19, C=8D+2^33 and H=A-B. On an actual positive balanced-pair path B y_(n+1)=A y_n+C+D epsilon_n, epsilon_n in {0,1}, the integers W_n=(y_(n+1)-y_n)/D are positive for n>=1 and satisfy B W_(n+1)=A W_n+epsilon_(n+1)-epsilon_n. An infinite path has a real xi>0 with |W_n-xi(A/B)^n|<1/A and no eventually periodic epsilon tail. Its binary series E and difference series F obey X F=(1-X)E-epsilon_0. Their actual 2-adic targets beta=-A(Hy+C)/(DH) and beta_F=-AW are related by (1-q)beta-epsilon_0=q beta_F, q=B/A. Every integer approximation form transfers in both directions with at most one degree and fixed norm factors; for the forward transfer the cleared integers obey I_F=(H/t)I_E, where t is the reduced denominator of beta and t divides H. Thus differencing alone removes neither evaluated cancellation nor original-source height.

## Conventions and scope

The index in each infinite-series assertion is shifted to a section where W is integral. Real and 2-adic limits are separate. The original n, R=n+1, m=(3n+11)/4 and positive weight 4/R^2 are unchanged.

**Dependency roles.** [[theory/models_computation/sparse_transport/L8064_balanced_pair_finite_height_bound/_index|L8064 supplies the actual balanced-pair recurrence and source guards]].

## Standing and verification

The proof is complete at author-recorded tier 0. No independent review or formal verification is asserted. The [proof](_proof.md) states the full scope. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/selection/_index|The exact evidence reconstructs the sources, polynomial forms and control witnesses]].

## Roadmap

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_selection|The selection sketch keeps the quantitative source estimate and full positive exit occupation open]]. No further step is required for this stated lemma.
