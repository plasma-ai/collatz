---
name: theory/models_computation/L9717_isolated_expansion_peak_descent
title: "L9717: Boundary descent on an isolated-expansion alphabet"
desc: "Fresh states on A=P^2Q,B=PQ give an exact entry criterion and gate-free descent at expanding runs of length at least fifty-seven."
tags: []
sources: []
id: L9717
statement: "Put P=12122, Q=1212122, A=P^2Q, B=PQ, T(x)=(16x-4)/3, c=595002959/5077565, L=16628004660076039 and d=15617223649253376. Every positive ordinary nonterminal mixed cyclic A/B source admits a positive ordinary nonterminal same-type target from states H=(Lx+37416555208575395)/d and G=(Lx+20227532542445987)/d and rows H:A/12212121221212212->H, H:B/121121212132->G, G:A/12311212121212212->H, G:B/121221212212->G. For greatest source cut X and greatest B-run entrance Z, its complete height is strictly below M=T(X) if and only if (LZ+68105205899674019)/1444408272617472<T(X). A B-run of length at least 57 at a greatest entrance suffices and gives M_target<=T(c)+(16628004660076039/16677181699666569)(M-T(c))<M without a conductor gate."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T07:48:47Z
updated: 2026-10-29T07:48:47Z
---

# L9717: Boundary descent on an isolated-expansion alphabet

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9717_isolated_expansion_peak_descent/_proof|_proof]]: Fresh states on A=P^2Q,B=PQ give an exact entry criterion and gate-free descent at expanding runs of length at least fifty-seven.

***

The [[theory/models_computation/L9717_isolated_expansion_peak_descent/_proof|proof gives the construction, every height charge, and its exact scope]].
This is author-recorded tier 0, without independent or formal verification.

## Statement and conventions

Put P=12122, Q=1212122, A=P^2Q, B=PQ, T(x)=(16x-4)/3, c=595002959/5077565, L=16628004660076039 and d=15617223649253376. Every positive ordinary nonterminal mixed cyclic A/B source admits a positive ordinary nonterminal same-type target from states H=(Lx+37416555208575395)/d and G=(Lx+20227532542445987)/d and rows H:A/12212121221212212->H, H:B/121121212132->G, G:A/12311212121212212->H, G:B/121221212212->G. For greatest source cut X and greatest B-run entrance Z, its complete height is strictly below M=T(X) if and only if (LZ+68105205899674019)/1444408272617472<T(X). A B-run of length at least 57 at a greatest entrance suffices and gives M_target<=T(c)+(16628004660076039/16677181699666569)(M-T(c))<M without a conductor gate.

Digit strings are positive exponent words in application order. Complete
height includes every unhalved production 3x+1. Rational fixtures are
calibrations, not ordinary countercycles. A smaller target excludes the
source hypotheses for a globally least ordinary nonterminal cycle; it
does not independently exclude every source in the language.

## Verification and remaining gap

[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/evidence/_index|The exact executable evidence]] reconstructs the
finite word identities and coefficient comparisons. The prose supplies
the unbounded quantifiers. [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/peak_profiles/_index|The source-coverage sketch]]
keeps universal ordinary coverage open.

## Roadmap

The stated constructor criterion is complete at author standing. Universal
ordinary source coverage, and with it L526, remains open.
