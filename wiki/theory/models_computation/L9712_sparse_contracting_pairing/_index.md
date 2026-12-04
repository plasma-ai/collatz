---
name: theory/models_computation/L9712_sparse_contracting_pairing
title: "L9712: Pairing contracting sparse blocks"
desc: "Let P=(12)^7 123, Q=(12)^8 123, R=P^3 Q and V=P^2 Q."
tags: []
sources: []
id: "L9712"
statement: "Let P=(12)^7 123, Q=(12)^8 123, R=P^3 Q and V=P^2 Q. Write F_R=ax+alpha, F_V=bx+beta, c_R=alpha/(1-a), c_V=beta/(1-b), T(x)=(32x-4)/3. For ell>=1 set A0=a^ell, K=3^(70ell)+2^(111ell), lambda=(A0 b+1)/(b(A0+1)), rho=A0 b lambda and B_ell=c_V+b(1-A0^2)(c_R-c_V)/(1-b A0^2). Every positive ordinary nonterminal cyclic R/V source with each R-run divisible by 2ell and gcd(D,K)=1 admits a positive ordinary nonterminal same-type target: write W=R^ell=ZV, replace WW by WVZ and leave V unchanged. Its exact complete maximum is max(lambda M+(1-lambda)T(c_V),rho M+(1-rho)T(B_ell))<M."
status: "proved"
tier: 0
depends_on: ["L9711"]
created: 2026-10-29T03:30:00Z
updated: 2026-10-29T03:51:12Z
---

# L9712: Pairing contracting sparse blocks

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9712_sparse_contracting_pairing/_proof|_proof]]: Pairing contracting sparse blocks.

***

The [[theory/models_computation/L9712_sparse_contracting_pairing/_proof|proof supplies the construction and its exact scope]].
This is author-recorded tier 0, without independent or formal verification.

## Statement and conventions

Let P=(12)^7 123, Q=(12)^8 123, R=P^3 Q and V=P^2 Q. Write F_R=ax+alpha, F_V=bx+beta, c_R=alpha/(1-a), c_V=beta/(1-b), T(x)=(32x-4)/3. For ell>=1 set A0=a^ell, K=3^(70ell)+2^(111ell), lambda=(A0 b+1)/(b(A0+1)), rho=A0 b lambda and B_ell=c_V+b(1-A0^2)(c_R-c_V)/(1-b A0^2). Every positive ordinary nonterminal cyclic R/V source with each R-run divisible by 2ell and gcd(D,K)=1 admits a positive ordinary nonterminal same-type target: write W=R^ell=ZV, replace WW by WVZ and leave V unchanged. Its exact complete maximum is max(lambda M+(1-lambda)T(c_V),rho M+(1-rho)T(B_ell))<M.

Digit strings are exponent words in application order, so $F_{uv}=F_v\circ F_u$.
The type is the odd-step count and exponent sum $(n,E)$, with conductor
$D=2^E-3^n$. Ordinary labels are positive odd integers with exact native
valuations. Complete height is $M=\max_j(3x_j+1)$, including every
unhalved production. Repetition of the terminal word has $E=2n$.

## Verification

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/evidence/_index|The executable evidence]] reconstructs all
fixed word identities and production inequalities with exact arithmetic.
The prose proof supplies the unbounded quantifiers. Rational fixtures
are calibrations, not asserted ordinary cycles.

## Roadmap

The statement is complete at its stated hypotheses.
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/_index|The source-coverage argument]] identifies the remaining
ordinary parsing and resonant quotient obligations. No general exclusion
of nonterminal ordinary cycles follows from this restricted statement.
