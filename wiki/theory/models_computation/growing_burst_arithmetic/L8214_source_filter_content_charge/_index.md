---
name: theory/models_computation/growing_burst_arithmetic/L8214_source_filter_content_charge
title: "L8214: The exact content charge for shortening a primitive source filter"
desc: "The exact content charge for shortening a primitive source filter."
tags: []
sources: []
id: "L8214"
statement: "Let p,q be positive coprime integers, R a nonzero integer, L>=1, r>=1 and N>=r+1. Let integer sequences v,d satisfy q v_(j+1)-p v_j=R d_j for 1<=j<=N. On coordinates j=1,...,N+1 let V be the rational span of W_s=(d_(j+s)), 0<=s<L, and Lambda=V^perp intersect Z^(N+1). Suppose v(Lambda)=G Z, G>0. Let an integer vector w satisfy pi(w)=M pi(v)/G, M nonzero integer, where pi is orthogonal projection onto V^perp. Suppose integer polynomials B,C satisfy B(S)w=C(S)d on 1<=j<=N+1-r, with B nonzero, deg B<=r and deg C<=L+r-1. Assume W_0,...,W_(L+r) are independent on 1<=j<=N-r. Then B=(qX-p)D for a nonzero integer D. If a=content(D)>0, d_D=deg D and h=deg C, then h>=d_D and G/gcd(G,R q^(h-d_D)) divides aM. All sequences and windows are defined through their displayed indices."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T23:15:00Z"
updated: 2026-10-28T23:26:11Z
---

# L8214: The exact content charge for shortening a primitive source filter

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8214_source_filter_content_charge/_proof|_proof]]: Complete argument at the stated finite scope.

***

Let p,q be positive coprime integers, R a nonzero integer, L>=1, r>=1 and N>=r+1. Let integer sequences v,d satisfy q v_(j+1)-p v_j=R d_j for 1<=j<=N. On coordinates j=1,...,N+1 let V be the rational span of W_s=(d_(j+s)), 0<=s<L, and Lambda=V^perp intersect Z^(N+1). Suppose v(Lambda)=G Z, G>0. Let an integer vector w satisfy pi(w)=M pi(v)/G, M nonzero integer, where pi is orthogonal projection onto V^perp. Suppose integer polynomials B,C satisfy B(S)w=C(S)d on 1<=j<=N+1-r, with B nonzero, deg B<=r and deg C<=L+r-1. Assume W_0,...,W_(L+r) are independent on 1<=j<=N-r. Then B=(qX-p)D for a nonzero integer D. If a=content(D)>0, d_D=deg D and h=deg C, then h>=d_D and G/gcd(G,R q^(h-d_D)) divides aM. All sequences and windows are defined through their displayed indices.

This is author-recorded, tier 0. The [proof](_proof.md)
has no independent review or Lean warrant.



## How to verify

Read the complete argument and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/evidence/_index|exact finite
replay of source lifts, original banks, jet indices and counterexamples]].
Finite checks do not supply an unbounded source estimate.

## Roadmap

The stated proved result has no remaining obligation at author standing.
The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/_index|source-direction sketch]] retains the missing useful-row
construction and the full native Gamma estimate.
