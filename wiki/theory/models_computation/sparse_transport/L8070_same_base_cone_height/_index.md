---
name: theory/models_computation/sparse_transport/L8070_same_base_cone_height
title: "L8070: Positive-cone existence alone does not control coefficient height"
desc: "Positive-cone existence alone does not control coefficient height."
tags: []
sources: []
id: "L8070"
statement: "For A=3^40,B=2^63,q=B/A, set h_0=1, d_j=(-A h_j) mod B and h_(j+1)=(A h_j+d_j)/B. Then h_j are strictly increasing positive integers, d_j in {0,...,B-1}, and E(q)=-A in Q_2 for E=sum d_j X^j. Every positive-sign integer form QE-P of degree d and formal order J satisfies ||P||_1+||Q||_1>=B^J/A^(d+1), although positive forms exist at arbitrarily large orders. For d<=8,J=13 the full contact space has evaluation image P(q)=-A Q(q), so its positive-sign region is empty. An explicit rational fit is Q=1-X-X^2+X^4 and P=(2B-A)-(A-B)X-BX^2+(A-B)X^3. This is a larger-alphabet arithmetic control, not a binary Collatz original."
status: "proved"
tier: 0
depends_on: ["L8069"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T17:43:34Z
---

# L8070: Positive-cone existence alone does not control coefficient height

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8070_same_base_cone_height/_proof|_proof]]: Positive-cone existence alone does not control coefficient height.

***

For A=3^40,B=2^63,q=B/A, set h_0=1, d_j=(-A h_j) mod B and h_(j+1)=(A h_j+d_j)/B. Then h_j are strictly increasing positive integers, d_j in {0,...,B-1}, and E(q)=-A in Q_2 for E=sum d_j X^j. Every positive-sign integer form QE-P of degree d and formal order J satisfies ||P||_1+||Q||_1>=B^J/A^(d+1), although positive forms exist at arbitrarily large orders. For d<=8,J=13 the full contact space has evaluation image P(q)=-A Q(q), so its positive-sign region is empty. An explicit rational fit is Q=1-X-X^2+X^4 and P=(2B-A)-(A-B)X-BX^2+(A-B)X^3. This is a larger-alphabet arithmetic control, not a binary Collatz original.

**Dependency roles.** [[theory/models_computation/sparse_transport/L8069_positive_contact_cone/_index|L8069 supplies qualitative positive-cone existence and the signed integer height inequality]].

## Standing and verification

The proof is complete at author-recorded tier 0. No independent review or formal verification is asserted. The [proof](_proof.md) states the full scope. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/selection/_index|The exact evidence reconstructs the sources, polynomial forms and control witnesses]].

## Roadmap

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_selection|The selection sketch keeps the quantitative source estimate and full positive exit occupation open]]. No further step is required for this stated lemma.
