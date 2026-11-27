---
name: theory/g0_cycles/L11658_guarded_offset_failure_and_repair/_proof
desc: "Exact argument and scope of L11658."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11658_guarded_offset_failure_and_repair/_proof

***

The complete exponent-position lists in
`wiki/research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/assets/native83.json` specify the five source
words and the replacement word. A listed position has exponent 2; every
other position has exponent 1. All lists have length B-h and omit the last
position. Thus these are actual positive exponent words, not formal carry
variables. The [[research/g0_cycles/nonaffine_words/resonance_block_descent/evidence/_index|independent input replay]] recomputes
every assertion below from those lists, using exact integers and literal edges.

For u_j[s_j], put a=3^h, b=2^B and c_j=C(u_j). The full carry is

    sum_(j=0)^4 c_j a^(4-j)b^j 2^(s_0+...+s_(j-1)).

The retained source has c_j=(2,0,44,40,13) modulo 83. With D=2^A-3^K,
gcd(D,C(S))=83 and v83(D)=1. The replay checks every one of the 70
offset vectors against the complete integer carry. Each other vector has
target denominator exactly 83 at forcing d=D/83. Only S admits.
All 29530 literal source phases are distinct positive odd integers and
min(X)>218d. Even the universal carry lower bound (3^K-2^K)/D exceeds 24.

For the repair, the actual replacement u_0 has carry 6 modulo 83. With
offsets (0,1,0,1,2), its complete carry has gcd exactly 83 with D.
The replay obtains all target phases by exact recurrence, checks closure,
oddness, all valuations, distinctness, min(Y)>218d and max(Y)<max(X).
It counts 2863 changed exponents and computes their shortest cyclic
containing interval by deleting the largest gap, giving length 17719.

The counts have gcd 2 and S has an original equal half at anchor 1862.
The cancelled 83 divides the minus half-factor; the plus half-factor remains
uncancelled. Hence this is a guarded native counterexample, not an ordinary
counterexample to use of both complete half cancellations.

The construction of the obstruction is also transparent at the residue level.
The source carry-zero hyperplane in F_83^5 has dimension four. Each of the
69 other offset rows cuts a proper hyperplane within it: its coefficient
vector is not proportional to the source row, as unequal prefix-offset
powers among 1,2,4,8,16 are distinct modulo 83. A union of 69 proper
hyperplanes cannot cover 83^4 points. This explains how to seek residue
vectors; it alone does not prove word realization or full conductor. The
retained actual words, full gcd and complete recurrence check supply those
missing requirements for this one witness.

The [[theory/g0_cycles/L11657_five_block_conductor_descent/_index|equal-word rule]]
cannot replace word equality by equal counts. This counterexample shows
that even adaptive offsets with the words fixed are insufficient in the
native domain. Its nonlocal repair remains a conditional example. A
uniform ordinary rule for realizing a new block carry while controlling
rank is open.
