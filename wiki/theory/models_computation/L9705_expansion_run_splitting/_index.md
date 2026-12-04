---
name: theory/models_computation/L9705_expansion_run_splitting
title: "L9705: unequal splitting of expansion runs gives conditional ordinary descent"
desc: "A common run divisor supplies exact height contraction and a reduced homogeneous geometric-sum denominator."
tags: []
sources: []
id: L9705
statement: "Put P=12122, Q=1212122, A=12, a=243/256, p=2187, q=2048 and C=1684/13. Let a positive ordinary nonterminal cyclic P/Q source have type (n,E), conductor D=2^E-3^n and complete maximum M. Suppose h>=2 divides every maximal Q-run length and choose 1<=i<h. Set r=h-i, K_j=(p^j-q^j)/(p-q), J=K_h/K_gcd(h,i), tau=q^i K_r/K_h and mu=a+(1-a)tau. If gcd(D,J)=1, leaving P unchanged and replacing each Q^h by Q^i P Q^(r-1) A yields a positive ordinary nonterminal target of the same type, with exact maximum C+mu(M-C)<M. The construction has cut map H(x)=x+q^i K_r(13x-319)/(243 K_h)."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:14:00Z
updated: 2026-10-28T22:29:40Z
---

# L9705: unequal splitting of expansion runs gives conditional ordinary descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9705_expansion_run_splitting/_proof|_proof]]: A common run divisor supplies exact height contraction and a reduced homogeneous geometric-sum denominator.

***

The [[theory/models_computation/L9705_expansion_run_splitting/_proof|proof gives the complete construction and all-production bound]].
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

The theorem is complete under its grouping and coprimality hypotheses. Fully resonant sources and incompatible run lengths remain open.
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/_index|The source-coverage sketch]] states the remaining
obligations toward a universal descent.
