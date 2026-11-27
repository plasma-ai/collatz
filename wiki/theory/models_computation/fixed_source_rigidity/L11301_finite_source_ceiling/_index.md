---
name: theory/models_computation/fixed_source_rigidity/L11301_finite_source_ceiling
title: "L11301: finite ordinary-source ceilings from signed contact chains"
desc: "Hadamard forcing on a finite interval of orders and the constructed boundary signs give explicit finite source ceilings."
tags: []
sources: []
id: "L11301"
statement: "Let p>q>=2 be coprime integers, c=p-q and q y_(i+1)=p y_i+c e_i with positive ordinary integer states and binary digits. Put rho=p/q, beta=q/p, B(k)=(k+1)^((k+1)/2)/2^k, and M=d^2 B(d-1)(Y+1)rho^(d+1), for integers b>d>=1 and real Y>=1. If B(k)(Y+1)rho^(k+1)p/c<q^k for k=d,b and [(p+q)M+c]beta^(b+1-d)<c, then no such path with 1<=y_s<=Y reaches endpoint s+2b+1. Certified choices (p,q,Y,d,b) are (9,8,10^3,8,173), (243,128,10^840,1596,13693), and (2187,2048,10^125782,120576,14121039)."
status: "proved"
tier: 0
depends_on: ["L11295"]
created: "2026-10-29T16:00:00Z"
updated: 2026-10-29T16:12:35Z
---

# L11301: finite ordinary-source ceilings from signed contact chains

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11301_finite_source_ceiling/_proof|_proof]]: Hadamard forcing on a finite interval of orders and the constructed boundary signs give explicit finite source ceilings.

***

**Standing.** Author-recorded proof, tier 0. The uniform fixed-source
rigidity theorem remains open; no independent examination is claimed.

[[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|Same-source window divisibility]]
is the arithmetic input. The proof gives its own finite contact-chain
and sign argument. It does not assume a minimum-recurrence height theorem
or an unproved nonzero value of the constructed source-zero pair.

## Roadmap

The [_proof.md](_proof.md) gives the complete argument and exact scope.
The [[research/models_computation/source_arithmetic_tools/rigidity/useful_rows/_index|useful-row sketch]] explains its role and the
remaining source-conditioned estimate.

## How to verify

Read the proof and, from the repository root, run:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/useful_rows/evidence/main.py

The [[research/models_computation/source_arithmetic_tools/rigidity/useful_rows/evidence/_index|evidence page]] specifies the finite
input domains, exact witnesses, arithmetic and reduced-check option.
The computation does not establish an unbounded height estimate.
