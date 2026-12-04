---
name: theory/models_computation/unit_return_trace/L8156_minimum_split_count
title: "Exact word counts by the unique walk minimum"
desc: "Exact word counts by the unique walk minimum."
id: "L8156"
statement: "For s=log_2(3), let N(n,d) count positive-integer exponent words of length n whose walk increments s-a have range at most d. Let F(n,d) count such walks starting at zero and confined to [0,d], and R(n,d) the walks with increments a-s confined to [0,d]. Then N(n,d)=sum_(p=0)^n R(p,d)F(n-p,d). If M(n,d) is the maximum confined count over the initial height, it is submultiplicative. For 1<=d<2 and n=kL+j, 0<=j<L, N(n,d)<=2(n+1) M(L,d)^k M(j,d). Exact certified evaluations at d=21/20 and 11/10, L=1200, give respectively M(L,d)=18446744073709551616 and 5316911983139663491615228241121378304."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# Exact word counts by the unique walk minimum

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8156_minimum_split_count/_proof|_proof]]: Exact argument, finite certificates, and scope.

***

For s=log_2(3), let N(n,d) count positive-integer exponent words of length n whose walk increments s-a have range at most d. Let F(n,d) count such walks starting at zero and confined to [0,d], and R(n,d) the walks with increments a-s confined to [0,d]. Then N(n,d)=sum_(p=0)^n R(p,d)F(n-p,d). If M(n,d) is the maximum confined count over the initial height, it is submultiplicative. For 1<=d<2 and n=kL+j, 0<=j<L, N(n,d)<=2(n+1) M(L,d)^k M(j,d). Exact certified evaluations at d=21/20 and 11/10, L=1200, give respectively M(L,d)=18446744073709551616 and 5316911983139663491615228241121378304.

The exact recurrence and block bound replace a prefix product that does not hold in general. No limiting-entropy equality is claimed.

## Evidence and standing

Author-recorded tier 0. [[theory/models_computation/unit_return_trace/L8156_minimum_split_count/_proof|The proof gives the argument and its exact hypotheses]].
[[research/models_computation/unit_return_trace/height_carry/evidence/_index|The shared evidence reconstructs the finite certificates and exact controls]].
No independent review or Lean warrant is asserted. Any use of the effective
irrationality measure retains the published-source qualification stated on L328.

## Roadmap

The stated result is complete at author level.
[[research/models_computation/unit_return_trace/height_carry/_index|The complete cycle-exclusion sketch marks the remaining wide-word and signed-boundary gap]].
