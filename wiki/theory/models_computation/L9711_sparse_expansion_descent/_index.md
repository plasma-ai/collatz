---
name: theory/models_computation/L9711_sparse_expansion_descent
title: "L9711: Sparse expansion-run descent"
desc: "Let A=12, P=A^7 123, Q=A^8 123, a=3^17/2^27, p=3^19, q=2^30, c=410819791/5077565, C=(32c-4)/3 and K_j=(p^j-q^j)/(p-q)."
tags: []
sources: []
id: "L9711"
statement: "Let A=12, P=A^7 123, Q=A^8 123, a=3^17/2^27, p=3^19, q=2^30, c=410819791/5077565, C=(32c-4)/3 and K_j=(p^j-q^j)/(p-q). For any h>=2, 1<=i<h, every positive ordinary nonterminal cyclic P/Q source whose Q-run lengths are divisible by h and whose conductor D is coprime to J=K_h/K_gcd(h,i) admits a positive ordinary nonterminal same-type target: leave P unchanged and replace Q^h by Q^i P Q^(h-i-1) A. The cut map is H(x)=x+q^i K_(h-i)(5077565x-410819791)/(3^17 K_h), and the exact complete maximum is C+mu(M-C)<M, where mu=a+(1-a)q^i K_(h-i)/K_h."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T03:30:00Z
updated: 2026-10-29T03:51:12Z
---

# L9711: Sparse expansion-run descent

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9711_sparse_expansion_descent/_proof|_proof]]: Sparse expansion-run descent.

***

The [[theory/models_computation/L9711_sparse_expansion_descent/_proof|proof supplies the construction and its exact scope]].
This is author-recorded tier 0, without independent or formal verification.

## Statement and conventions

Let A=12, P=A^7 123, Q=A^8 123, a=3^17/2^27, p=3^19, q=2^30, c=410819791/5077565, C=(32c-4)/3 and K_j=(p^j-q^j)/(p-q). For any h>=2, 1<=i<h, every positive ordinary nonterminal cyclic P/Q source whose Q-run lengths are divisible by h and whose conductor D is coprime to J=K_h/K_gcd(h,i) admits a positive ordinary nonterminal same-type target: leave P unchanged and replace Q^h by Q^i P Q^(h-i-1) A. The cut map is H(x)=x+q^i K_(h-i)(5077565x-410819791)/(3^17 K_h), and the exact complete maximum is C+mu(M-C)<M, where mu=a+(1-a)q^i K_(h-i)/K_h.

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
