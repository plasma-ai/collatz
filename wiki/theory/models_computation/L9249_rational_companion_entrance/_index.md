---
name: theory/models_computation/L9249_rational_companion_entrance
title: "Finite ordinary entrance of rational companions"
desc: "Rational companions with odd numerator above one enter the ordinary integers in finite time, with explicit height, clock and original-price bounds."
tags: []
sources: []
id: "L9249"
statement: "Let A>1 be odd, 3 not dividing A, and D>=1. Extend the S branches to rational x with denominator a power of 3 by their 2-adic guards. From x=A/3^D-1 the first ordinary value is a nonnegative integer M reached after exactly D o-or-u letters, at binary count b_D<=D(B+4), B=ceil(log2(max(A,3^D))). Its affine numerator C_D is a nonnegative integer and M+1=(A+C_D)/2^b_D<=max(A/2^D,(3/2)^D). For h>=2 even,u positive odd,r+1=2^h*u,H=h+2,A=(9^(r+1)-1)/2^(H+1),n=12*8^r-3, every ceil(r/4)<=D<=5r gives M<8^r-1<n. If a literal tail from Z=3^H*A-1 of counts(a,b) and numerator C has an alternative word with counts(a+H+D,b) and the same C, then its priced ordinary entrance M<n gives an actual capture. No occurrence of such an alternative word is asserted."
status: "proved"
tier: 0
depends_on: ["L9233"]
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:51Z
---

# Finite ordinary entrance of rational companions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9249_rational_companion_entrance/_proof|_proof]]: Rational companions with odd numerator above one enter the ordinary integers in finite time, with explicit height, clock and original-price bounds.

***

Only the first ordinary integer \(M\), with its later ordinary trajectory,
is a donor. The rational prehistory is never treated as an original positive
integer. The [[theory/models_computation/L9233_exact_cofactor_centers/_index|actual
cofactor identity]] supplies the normalized specialization and ordinary
original \(n\). The bound is on its ordinary index price, not on a
canonical inverse-head ratio.

The exclusion \(A>1\) matters: for odd numerator one, exactly \(D=1,2\)
reach the fixed rational \(-2/3\). The stronger bound \(M\le A\) is
false at \(A=5,D=33\), where \(M=10,b_D=57\).


**Standing.** Author-recorded proof, tier 0. No independent review or formal
verification is claimed. Finite executable checks do not certify the
infinite argument or universal convergence.

## How to verify

Read [_proof.md](_proof.md). The
[[research/cofactor_approximation/donor_extensions/evidence/_index|donor-extension evidence]] replays the stated
finite examples and identities, using actual cofactor residues and exact
affine equalities. From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/donor_extensions/evidence/main.py
```

## Roadmap

Entrance and price are proved at author scope. [[research/cofactor_approximation/donor_extensions/rational_entries|The exact-price selection problem]] remains open; the uniformly cheap band fails the complete small-parameter formal-occurrence tests.
