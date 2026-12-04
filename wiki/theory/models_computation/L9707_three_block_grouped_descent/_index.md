---
name: theory/models_computation/L9707_three_block_grouped_descent
title: "L9707: grouped 12/123 sources admit conditional ordinary descents"
desc: "Uniform, one-switch and paired-group maps preserve type, decrease every production and recover ordinary closure under explicit gates."
tags: []
sources: []
id: L9707
statement: "Let a mixed positive ordinary nonterminal cycle over A=12 and B=123 have type (n,E), D=2^E-3^n, greatest macro cut X and complete maximum M=(9X+5)/2. Each of the following substitutions gives a positive rational same-type cycle with strictly smaller complete maximum, and an ordinary nonterminal cycle whenever its cut H(x) is integral at one source cut. (i) H=(37x+3)/26, A to 21, B to 222, Mprime=(37M-40)/39. (ii) For h>=2 dividing every A-run, 0<=i<h, Delta=9^h-8^h, S=9^(h-1-i)8^i, lambda=37(3Delta+S)/(104Delta), H=lambda(x-23/37)+1, replace A^h by A^i 21 A^(h-i-1) and B by 222. Require lambda<=9/8 if i<h-1 or lambda<=81/64 if i=h-1; the exact maxima are respectively 4H(X) and (32H(X)-28)/9. (iii) For r>=2 with 2r dividing every A-run, p=9^r, q=8^r, a=p/q, lambda=37(7p+9q)/(312(p+q)), H=lambda(x-23/37)+1, replace A^(2r) by (1 A^(r-1) 1)(22 A^(r-1)) and B by 222. The exact maximum is max((6/a)(H(X)+5)-28,4H(X)). Sufficient ordinary gates in (i)--(iii) are gcd(D,13)=1, gcd(D,13Delta)=1 and gcd(D,13(p+q))=1 respectively. In (ii), h=3 mod12 with i=h-1 or h=10 mod12 with i=h-2 allows gcd(D,Delta)=1 instead; in (iii), r=3 mod12 allows gcd(D,p+q)=1 instead."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:12:01Z
---

# L9707: grouped 12/123 sources admit conditional ordinary descents

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9707_three_block_grouped_descent/_proof|_proof]]: Uniform, one-switch and paired-group maps preserve type, decrease every production and recover ordinary closure under explicit gates.

***

The [[theory/models_computation/L9707_three_block_grouped_descent/_proof|proof gives the full argument with its hypotheses]].
This is author-recorded tier 0, without independent or formal verification.

Digit strings denote positive exponents in application order:
$F_{uv}=F_v\circ F_u$, where $F_a(x)=(3x+1)/2^a$.
The type of a word is its odd-step count and exponent sum $(n,E)$.
Ordinary labels are positive odd integers and every exponent is the exact
valuation of $3x+1$. Complete height is $M=\max_j(3x_j+1)$.

## Verification

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/three_block/evidence/_index|The shared executable evidence]] checks the
exact identities, production forms and finite certificates used by this
argument. Its rational and finite-path fixtures are not ordinary cycles.
The proof supplies every passage from a finite check to an unbounded claim.

## Roadmap

This claim is complete at its stated scope.
[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/three_block/_index|The ordinary-source coverage sketch]] separates its
consequence from the unresolved universal descent toward L526.
