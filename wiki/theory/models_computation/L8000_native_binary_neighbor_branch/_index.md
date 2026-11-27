---
name: theory/models_computation/L8000_native_binary_neighbor_branch
title: "L8000: native binary-neighbor branch"
desc: "An exact overlong seam branch with its integer parameter domain, actual word and full intermediate height."
tags: []
sources: []
id: L8000
statement: "Let m>=3 be odd, c in {1,-1}, and let positive odd integers x_0,...,x_(n-1), n>=2, form a native mx+c cycle with positive exponents a_1,...,a_n. Put E=sum a_i, D=2^E-m^n, Q=2^(E-a_n), q=E-a_n, and suppose x_0+c>0 and v=v2(x_0+c)<q. For every positive integer s with Ds+c divisible by 2^E, the actual odd word W=(a_1,...,a_(n-2),a_(n-1)+a_n,v) sends x_0+Qs to x_star+Q_star s_star, where x_star=(x_0+c)/2^v, Q_star=Q/2^v and s_star=(m^n s-c)/2^E is a positive integer. This congruence is necessary and sufficient for that word together with integer target-family membership. For c=1 the endpoint and parameter decrease strictly; for c=-1 the parameter increases strictly. The complete intermediate maximum, including each unhalved odd production, is the maximum of the explicit prefix affine functions given in the proof. No target-cycle closure or subsequent return is asserted."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:56:05Z
---

# L8000: native binary-neighbor branch

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8000_native_binary_neighbor_branch/_proof|_proof]]: Exact valuations, the integer parameter domain and the whole-height envelope.

***

The statement above gives a native branch for one ordinary integer. In
particular it combines an exact congruence domain with the height of the entire
excursion. The smaller anchor need not lie on any cycle.

**Standing.** Author-recorded tier 0. The complete elementary argument is in
[[theory/models_computation/L8000_native_binary_neighbor_branch/_proof|the branch proof]].
There is no independent review, formal verification or imported theorem.

## Verification

Read the proof, and run from the repository root:

    uv run --no-sync python wiki/research/models_computation/native_seam_return/evidence/main.py

The finite controls and exact witnesses supplement the proof; they do not
establish a universal future return. The shared
[[research/models_computation/native_seam_return/evidence/_index|evidence page gives its coverage and limits]].

## Roadmap

The stated local branch has no remaining author-proof obligation.
[[research/models_computation/native_seam_return/_index|The whole-cycle sketch]]
identifies the missing integer cycle decoder and terminal-transfer argument.
