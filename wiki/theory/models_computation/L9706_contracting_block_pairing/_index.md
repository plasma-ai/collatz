---
name: theory/models_computation/L9706_contracting_block_pairing
title: "L9706: contracting-block pairing descends above an ordinary native threshold"
desc: "Three larger macro alphabets admit a same-type constructor whose complete height is controlled by actual native input congruences."
tags: []
sources: []
id: L9706
statement: "Put P=12122, Q=1212122, U=P^2Q, V=PQ and R=UV^s for s in {0,1,2}. Write F_R(x)=a x+alpha, F_V(x)=b x+beta, c_R=alpha/(1-a), c_V=-1662005/7153 and T(x)=(16x-4)/3, where b=531441/524288. Let a positive ordinary nonterminal R/V source have type (n,E), D=2^E-3^n and maximum M. Suppose every maximal R-run is divisible by 2ell for some ell>=1, and gcd(D,K)=1 for K=3^((17+12s)ell)+2^((27+19s)ell). Set A=a^ell, lambda=(Ab+1)/(b(A+1)), rho=Ab lambda and B_ell=c_V+b(1-A^2)(c_R-c_V)/(1-bA^2). Write W=R^ell=ZV. Leaving V unchanged and replacing each WW by WVZ yields a positive ordinary nonterminal same-type target with exact maximum max(lambda M+(1-lambda)T(c_V), rho M+(1-rho)T(B_ell))<M."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:14:00Z
updated: 2026-10-28T22:29:40Z
---

# L9706: contracting-block pairing descends above an ordinary native threshold

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9706_contracting_block_pairing/_proof|_proof]]: Three larger macro alphabets admit a same-type constructor whose complete height is controlled by actual native input congruences.

***

The [[theory/models_computation/L9706_contracting_block_pairing/_proof|proof gives the complete construction and all-production bound]].
This is author-recorded tier 0, without independent or formal verification.
The statement constructs a smaller cycle from a source in its specified
language. Consequently a globally least-height hypothetical nonterminal
ordinary cycle cannot belong to that language under the stated conditions.
It does not exclude arbitrary sources outside those conditions.

## Conventions

Digit strings denote positive exponents in application order, so
$F_{uv}=F_v\circ F_u$. The type of a word is its odd-step count
and exponent sum $(n,E)$. Ordinary means positive odd integer labels with
every exponent equal to the exact valuation of $3x+1$. Complete height
is $M=\max_j(3x_j+1)$, including every unhalved production.

## Verification

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/evidence/_index|The exact executable evidence]]
reconstructs the identities, coefficient inequalities, native residues and
specified rational controls. The prose proof supplies the unbounded
quantifiers and the conditional recovery of ordinary integrality.

## Roadmap

The three-alphabet theorem is complete with its grouping and coprimality conditions. Fully resonant quotients and a universal source selector remain unresolved.
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/_index|The source-coverage sketch]] states the remaining
obligations toward a universal descent.
