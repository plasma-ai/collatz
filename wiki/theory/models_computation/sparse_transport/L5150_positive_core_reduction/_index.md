---
name: theory/models_computation/sparse_transport/L5150_positive_core_reduction
title: "L5150: positive source reduction with bounded occupation error"
desc: "Exact mergers reduce the full summable source to the single-halving core with a bounded signed coboundary and a positive envelope."
tags: []
sources: []
id: L5150
statement: "For X={(j,v): j>=1, v>=1, gcd(v,6)=1} minus o=(1,1), let pi(n)=(k+s,v) when n+1=2^k 3^s v with n positive odd and gcd(v,6)=1. Let Q(j,v)=pi(oddpart(3^j v-1)), let L be its pushforward on X killed at o, set a(j,v)=2^(-j)v^(-2), and write w_N(g)=sum_{0<=t<N} L^t g. Partition X into A={j=1}, B={j>=2, 3^j v=1 mod 4}, and D={j>=2, 3^j v=3 mod 4}, and set f=a_A+a_B/2. There exist explicitly constructed b_D in ell1 supported on D and H in ell1(X) such that a_D<=b_D<=27a_D, a-b_D=(I-L)H, and ||H||_1<=120||f||_1. Consequently, for every integer N>=1, ||w_N(a_D)||_2<=||w_N(a)||_2<=27||w_N(a_D)||_2+240||f||_1."
status: proved
tier: 0
lean: Collatz.L5150.claim
depends_on: []
created: 2026-10-26T12:31:46Z
updated: 2026-11-06T20:43:05Z
---

# L5150: positive source reduction with bounded occupation error

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_proof|_proof]]: Decreasing integer source ranks, exact unequal-time mergers, full incoming tails, and a convergent coboundary series.

***

The [proof](_proof.md) constructs the positive source and its signed
coboundary by exact mergers of positive integers. All incoming binary
valuation tails are included. The error is bounded independently of time,
so the theorem reduces the desired sublinear energy estimate to the
explicit core D.

Here a_S denotes the restriction of a to S. Occupation from a_D still
follows the full Q orbit, including subsequent visits outside D.
The contraction used in the proof belongs to an auxiliary source
reassignment map; it is not a contraction for Q or its induced core map.

The proof and finite exact checks are author-recorded. The declaration
named in the `lean:` field, `Collatz.L5150.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card is author-recorded (tier 0). There is no independent review or
claim of convergence.

## Roadmap

The reduction is proved. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|remaining core occupation estimate]]
is equivalent to convergence and remains open.
[[theory/models_computation/sparse_transport/L5151_core_return_clock/_index|L5151]]
provides a clock for repeated normalization and shows why its source
cannot be bounded by a fixed multiple of a_D after every return.

## Verification

From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|evidence description]]
states the exact finite grids, collision identities, controls and runtime.
The infinite-source assertion rests on the full geometric-tail proof,
not extrapolation of the finite checks.
