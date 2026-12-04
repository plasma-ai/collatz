---
name: theory/models_computation/L9708_compatible_transient_descent
title: "L9708: compatible transient returns give an infinite closed descent grammar"
desc: "Explicit mixed-word bridges recur with balanced counts and a bounded production envelope, extending a conditional ordinary 12/123 language."
tags: []
sources: []
id: L9708
statement: "Let A=12, B=123 and H(x)=(9213x+4201)/9928. Define R=BBAABBBABBBBAAA, S=BBBABABBB, V=BBBABABBAAAAABABA, E0=B A B^6, L=R A A B S, P_k=E0 L^k R for k>=0, and Q=B A A B V. Suppose a positive ordinary nonterminal source cycle of type (n,E) is cyclically parsed into A^6, B, Q and P_k with arbitrary nonnegative k. The explicit target words in the proof close at H, preserve the full type, are positive and have every unhalved production strictly below the source complete maximum. They form an ordinary nonterminal target if H(x) is integral at one parsed cut; equivalently that cut has x=1141 mod1241. In particular gcd(2^E-3^n,1241)=1 suffices. P_k and Q preserve types (62+71k,117+132k) and (52,93), respectively. No assertion of this parse or gate for every ordinary source is made."
status: proved
tier: 0
depends_on: ["L9707"]
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:12:01Z
---

# L9708: compatible transient returns give an infinite closed descent grammar

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9708_compatible_transient_descent/_proof|_proof]]: Explicit mixed-word bridges recur with balanced counts and a bounded production envelope, extending a conditional ordinary 12/123 language.

***

The [[theory/models_computation/L9708_compatible_transient_descent/_proof|proof gives the full argument with its hypotheses]].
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
