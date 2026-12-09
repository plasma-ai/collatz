---
name: theory/models_computation/fixed_source_rigidity/L11291_native_odd_quotient_height
title: "L11291: eventual paid odd-quotient height at a native source"
desc: "The open source-conditioned upper bound after cofinal useful forms, full conductor, rational lifts and complete original content have been made explicit."
tags: []
sources: []
id: L11291
statement: "For each (p,q,c0) in {(9,8,0),(243,128,106),(2187,2048,0)}, suppose one positive ordinary integer u0 has an infinite positive integral path q*u_(j+1)=p*u_j+c0+e_j, e_j in {0,1}. Set y_j=(p-q)*u_j+c0 and choose its original N and chart (a,b,h) from (1,5,2),(115,251,36),(139,2363,128), respectively, so y0=(a*N+b)/h, with N>0. There exist C(N)>0 and epsilon(N)>0 such that for every fixed s>=0 there are unbounded orders d with odd digit Hankel determinant and mu_(N,s,d)<=C(N)*2^((s+2d)*v2(q)+v2(h))*exp(-epsilon(N)*d), where mu is the exact norm minimum of L11288. This is a conditional native scalar-language height statement; additional entry guards may restrict its hypothesis for an orbit consumer. No effective order spacing or implication to all other orbit classes is included."
status: open
depends_on: ["L11287", "L11288"]
created: 2026-10-29T07:00:00Z
updated: 2026-12-09T06:46:49Z
---

# L11291: eventual paid odd-quotient height at a native source

[[theory/models_computation/fixed_source_rigidity/_index|..]]

***

**Standing.** Open. No asymptotic estimate or independent standing is claimed.

## How to verify

Read the exact formulation and conditional consumer below.
The finite checks run from the repository root:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --quotient-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|evidence page specifies the checked finite domains]]. Finite checks supply no eventual source bound.

## Roadmap

The assertion would contradict [[theory/models_computation/fixed_source_rigidity/L11288_paid_odd_quotient_norm/_index|L11288's exact floor mu>=2^K]] at any fixed s and unbounded d. Conversely absence of all the stated native scalar sources makes it vacuous. It therefore retains the hardness of those language exclusions; it is not an independently confirmed weaker keystone. The [[theory/models_computation/fixed_source_rigidity/L11287_unit_contact_conductor/_index|cofinal selector supplies the eligible orders and full primitive conductor]], not this norm estimate. L11284 is the alternative module-remainder height statement on the native u domain. An all-y extension without native cosets would be a stronger comparison and is not part of either filed claim. For a full-conjecture consumer restrict to actual guarded native histories and retain admissible generation, original-source credit and occurrence. No implication from C to an unguarded broader system is asserted. The [[research/models_computation/source_arithmetic_tools/rigidity/quotient_height|editable height sketch states the tested repairs and next coefficient problem]].
