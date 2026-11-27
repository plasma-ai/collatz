---
name: theory/models_computation/sparse_transport/L5199_renewal_forest_source_diagonal
title: "L5199: Renewal phases retain exactly the original source diagonal"
desc: "An exact renewal forest removes unequal-time mergers and bounds every nonleast source lift; the least-source occupation remains open."
tags: []
sources: []
id: "L5199"
statement: "On the source family of L5198, consecutive renewal phases have a partial bijection F(8^r u)=(3^(2r+1)u+1)/8 from D={8^r u:r>=2,u>0,u=5 mod8,3 does not divide u} onto E={y>0:v3(8y-1) is odd and at least 5}. Original entry markers have even v3(8z-1), and their complete stopped Q paths are pairwise disjoint at all times. Every finite word w=(r_0,...,r_k), r_i>=2, has exactly the original progression n_w+Delta_w*l, l>=0, where Delta_w=3*2^(89+3 sum r_i+3k) and 0<n_w<Delta_w. All r_i>=9 make the whole prescribed word unpaid. For the original weights alpha_n=4/(n+1)^2, stopped occupation has energy sum_n alpha_n^2 min(N,tau_n). With R_w=n_w+1 and p=1,2, its source survival mass satisfies 0<=S_k^(p)-4^p sum_w R_w^(-2p)<=C_p s_p theta_p^k, with the explicit constants in Conventions. The sum weighted by r_k+1 is finite for the nonleast terms. The normalized phase energy limit equals lim_k 16 sum_w R_w^(-4), which remains unestimated."
status: "proved"
tier: 0
depends_on: ["L5150", "L5198"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T13:09:58Z
---

# L5199: Renewal phases retain exactly the original source diagonal

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5199_renewal_forest_source_diagonal/_proof|_proof]]: Two-sided valuation decoding, arbitrary finite source words and uniform summation of all nonleast source lifts.

***

On the source family of L5198, consecutive renewal phases have a partial bijection F(8^r u)=(3^(2r+1)u+1)/8 from D={8^r u:r>=2,u>0,u=5 mod8,3 does not divide u} onto E={y>0:v3(8y-1) is odd and at least 5}. Original entry markers have even v3(8z-1), and their complete stopped Q paths are pairwise disjoint at all times. Every finite word w=(r_0,...,r_k), r_i>=2, has exactly the original progression n_w+Delta_w*l, l>=0, where Delta_w=3*2^(89+3 sum r_i+3k) and 0<n_w<Delta_w. All r_i>=9 make the whole prescribed word unpaid. For the original weights alpha_n=4/(n+1)^2, stopped occupation has energy sum_n alpha_n^2 min(N,tau_n). With R_w=n_w+1 and p=1,2, its source survival mass satisfies 0<=S_k^(p)-4^p sum_w R_w^(-2p)<=C_p s_p theta_p^k, with the explicit constants in Conventions. The sum weighted by r_k+1 is finite for the nonleast terms. The normalized phase energy limit equals lim_k 16 sum_w R_w^(-4), which remains unestimated.

## Conventions and scope

Use the exact positive sources and unchanged n,R,m of L5198.
The initial state at Q clock 23 is 9*8^r0*t0-5. A renewal is permitted
precisely when 9^r*t+1=8^(s+1)w with s>=2 and w=5 mod8;
the next parameter is t'=3w. Stop at the completed-chain exit when this
guard fails. tau_n counts the Q states occupied before the outgoing exit
edge, possibly infinity. S_k^(p) is the sum of alpha_n^p over originals
with at least k renewals; w ranges over all reserve words of length k+1.
For p=1,2 set D0=3*2^89, q_p=8^(-2p), s_p=q_p^2/(1-q_p),
theta_p=q_p*s_p and C_p=4^p*(2p/(2p-1))*D0^(-2p).
The total nonleast contribution weighted by r_k+1 is at most
C_p*q_p^2*(3-2q_p)/((1-q_p)^2*(1-theta_p)).

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the faithful quotient and positive source weight]];
[[theory/models_computation/sparse_transport/L5198_primitive_short_chain_grouping/_index|L5198 supplies the coupled original family and complete short chains]].

No extinction assertion is included. One fixed original staying in this
forest forever retains linear energy. The guard complement and all other
original sources retain their positive mass.

## Standing and verification

The [proof](_proof.md) is author-recorded at tier 0. No independent review,
formal verification or whole-conjecture conclusion is asserted. The
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/renewals/_index|exact source and renewal evidence]]
retains the witnesses, prefix certificate and finite replay inputs. Run:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/renewals/main.py
```

The asymptotic statements follow from the written proof, not extrapolation
from finite tests.

## Roadmap

The stated result is complete at author standing. Its use and the unproved
positive residual terms are given in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/renewal_transport|the renewal occupation construction]].
The full positive-source occupation estimate remains open.
