---
name: theory/g2_divergence/L4724_all_length_carry_targets
title: Improving carry tails have a source-height bound and exact finite negatives
desc: A full-price tail lies below n plus five; complete ordinary histories and a symbolic carry ray decide all tail lengths at sources 27 and 39.
tags: []
sources: []
id: L4724
statement: >-
  For positive odd n, let A(n) consist of integer states (s,K) with
   s=0,K=0 or s>=1 and positive odd K<5*2^s, for which y=2^s*n+K
   has a positive integral inverse tail of r>=1 odd steps, total exponent
   E, with 3^r>2^(s+E). Every tail source m satisfies 0<m<n+5.
   The complete sets are A(27)={(1,7),(2,13),(3,17),(3,35),(4,47)}
   and A(39)={(2,5),(2,11),(2,19),(3,7),(3,13),(5,119)}.
   For either source these sets are disjoint from every B_w of L4715,
   for every finite F word w and every excess cap S.
status: proved
tier: 0
depends_on: [L4715]
created: 2026-10-28T07:18:17Z
updated: 2026-12-04T02:12:50Z
---

# Improving carry tails have a source-height bound and exact finite negatives

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded argument and exact finite checks,
tier 0. No independent verification or solution of L528 is claimed.

## Height bound and complete ordinary enumeration

The inverse tail has m=(2^E(2^s n+K)-D)/3^r with D>0. Its strict
price inequality and K<5*2^s give 0<m<n+5. Every inverse odd step
to an odd endpoint gives an odd predecessor, so enumerating all odd
m<n+5 suffices. Follow each forward odd orbit to its first repeat,
retaining its accumulated multiplier. At each visited odd endpoint x,
include every s>=0 with 2^s below that multiplier and
K=x-2^s n satisfying the state restrictions. This includes every
tail with that endpoint. A repeated cycle of multiplier below one
can only lower later prices at its previously visited endpoints.

The evidence completes all sixteen histories for n=27 and all
twenty-two for n=39, with respectively 147 and 230 odd steps. Every
encountered cycle has multiplier below one. Thus it computes the two
stated sets for all tail lengths, without a conjecture about other
positive orbits. Each listed target is reached by a segment from 27.

## All-cap closure

Use the exact unique forward maps D2,D3 derived in the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/occurrence|occurrence proof]]. Define R_s=(s,5*2^s-1) for s>=1.
Substitution gives D2(R_s)=R_(s+1), with alternate exponents (1,1),
while D3 is undefined. For s>=2, the latter's three candidate
exponents are one but its final K violates the whole-block bound;
for s=1 the final zero-excess parity fails. No R_s reaches zero.

Starting from either stated target set, the exact uncapped D closure
contains 29 explicitly processed states and two entries into this
symbolic family. The evidence computes every transition, proves
closure with that family, and verifies that zero is absent. Its
work guards reject incomplete closures; they do not certify negatives.
This proves that no finite D word reaches zero and hence that no B_w,
at any cap, meets the target set. The finite states and full edges
are regenerated in the evidence output; no omitted infinite ray is
represented by a numerical cutoff.

## Scope and controls

Sources 27 and 39 have finite actual F prefixes; they do not satisfy
positive divergence and H2. The result refutes a source-only universal
bank-and-tail promise, not L528 or its actual divergent-H2 supplier.
The positive control n=1275 has targets (1,1),(1,5),(3,5) and accepts
on word 22, yielding the ordinary ancestor 447 with its full price.
The n+5 bound and these graphs are ternary statements. Their formulas
alone exclude neither signed cycles nor quinary divergence.

## Roadmap

These particular all-length negative certificates are complete.
For a general n the height bound leaves finitely many ordinary sources
whose infinite histories may be unknown. Occurrence under the target's
infinite hypotheses, or a persistent useful companion, remains open.

## Evidence

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/evidence/_index|portable source-phase driver]]
recomputes the declared finite checks and controls. Its owning page gives
the command and exact domains. These checks do not extend the scope of
the proof to an unproved infinite supplier.
