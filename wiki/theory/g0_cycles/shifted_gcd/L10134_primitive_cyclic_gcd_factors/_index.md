---
name: theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors
title: "L10134: Primitive cyclic sums with almost complete geometric cancellation"
desc: "Primitive literal cycles of minimum at least 49/20 have cyclic gcd logarithmic ratio tending to one; one unit defect removes their displayed structural factor."
tags: []
sources: []
id: "L10134"
statement: "Let P=(3,1,1), Q=(1,3,1), A=729, B=1024. For distinct coprime odd integers p,q>=3, m=pq, form the six-letter block at j by choosing P or Q in its first triple according as p divides j, and independently in its second triple according as q divides j. Put c_j=354+81*[p|j]+96*[q|j], D=B^m-A^m, N=sum_j A^(m-1-j)*B^j*c_j, L=lcm(B^p-A^p,B^q-A^q), F=D/L. This is a primitive positive rational literal-unit 3x+1 cycle of period 6pq, minimum at least 49/20, H=2, denominator d=D/gcd(D,N)>=5 and shifted gcd G=6. Moreover gcd(D,N)=F*gcd(L,N/F) and d<=L. Along consecutive odd p,q tending to infinity, log gcd(D,N)/log D tends to one. Toggling the first triple at one position gives Nprime=N plus or minus 81*A^(m-1-j)*B^j, with gcd(F,Nprime)=1 and D/gcd(D,Nprime)>=F>3. Thus no fixed positive power lower bound for d in terms of D holds uniformly on primitive cycles in the stated domain."
status: proved
tier: 0
depends_on: ["L2731"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:48:47Z
---

# L10134: Primitive cyclic sums with almost complete geometric cancellation

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors/_proof|_proof]]: Geometric factorization, primitive realization, and exact removal by a single unit defect.

[[theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors/evidence/_index|evidence/]]: Checks two-run parameters 1,2,5,11,31; schedule pairs (3,5),(5,7),(11,13),(31,33), with four single toggles each; denominator-5,13,47 controls; and actual common-coast transport for (3,5),(5,7). Complete physical rows, rational closure, minimum, primitivity and shifted gcd are checked on the unperturbed literal words; the toggle tests check exact numerator differences and gcd removal.

***

The [proof](_proof.md) retains the complete argument.

The symbols p,q in this construction are schedule periods, not the literal denominator. All displayed cycles satisfy G<=2d. The theorem refutes a stronger uniform power-saving supplier, not the shifted-gcd target. The proof also transports the structural factor to the explicit common-coast maps as rational controls below their ordinary height floor.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|The exact cyclic normalization]] identifies d, the common rational denominator and the shifted gcd from the full closing word.

**Standing.** Author-recorded, tier 0. No independent review or Lean warrant is asserted. The finite checks do not establish the infinite conclusion without the proof.

**How to verify.** Read the proof and run the [local evidence](evidence/_index.md) from the repository root.

## Roadmap

The stated result is complete at this standing. The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/cyclic_sum_factors|cyclic-divisor sketch]] retains the unresolved target and the scope of the repairs.
