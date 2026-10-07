---
name: yolcu_aaronson_heule_2021_automated_collatz/theorem_4_10
title: "Theorem 4.10: nonconvergent trajectories cannot avoid 2, 3, 4, 6 mod 8"
desc: |
  If there exists a nonconvergent Collatz trajectory, it cannot avoid the
  residue classes of 2, 3, 4, 6 modulo 8; proved by automated termination
  proofs of the restricted rewriting systems, with the classes 0, 1, 5, 7
  left open; arXiv v3 Theorem 4.10 (page 34), CADE Theorem 6.
tags: []
sources: []
created: 2026-09-09T17:59:59Z
updated: 2026-10-07T23:46:15Z
---

# Theorem 4.10: nonconvergent trajectories cannot avoid 2, 3, 4, 6 mod 8

[[yolcu_aaronson_heule_2021_automated_collatz/_index|Source digest]]

***

## Statement

Setting (arXiv §4.5, pages 32–35, the statements on page 34; CADE §4.5,
CADE copy page 13). The Collatz function is C(n) = n/2 for even n and
3n + 1 for odd n (arXiv §1); a trajectory is nonconvergent when it never
reaches 1. For m a power of 2 and k ∈ {0, …, m − 1} the question is
whether all nonconvergent Collatz trajectories contain some n ≡ k
(mod m); Figure 1 draws the transition graphs of the iterates mod 8 for
C, T and the function S on odd integers of §4.4, an acceleration of the
Collatz function that the print distinguishes from the Syracuse function
Syr. Each case is formulated as termination of a rewriting system: for
m = 8, C^{Even/8} = D_C^{Even/8} ∪ X simulates C and
T^{Odd/8} = D_T^{Odd/8} ∪ X simulates T, and termination of the eight
subsystems obtained from them is each equivalent to the question for the
corresponding residue class (arXiv page 34). Theorem 4.9 (page 34)
settles every class modulo 4.

**Theorem 4.10** (arXiv page 34). If there exists a nonconvergent Collatz
trajectory, it cannot avoid the residue classes of 2, 3, 4, 6 modulo 8.

**CADE Theorem 6** (CADE copy page 13), read separately, has the same
wording, introduced by "With this approach we found automated proofs for
several cases", and is followed by "It remains open whether the above
holds for the residue classes of 0, 1, 5, 7 modulo 8."

The arXiv text adds that Theorems 4.9 and 4.10 "are also not difficult to
prove by hand", that neither manual nor automated proofs are known for
0, 1, 5, 7, and poses Conjectures 4.11–4.14 (classes 1, 5, 7, and 5 or 7)
with a reward offered; footnote 12 notes that the case 0 follows from the
case 5 by Figure 1, and the text adds that the versions of Conjecture
4.14 with {1, 5} and {1, 7} are proved, manually and automatically.
The four classes are settled one at a time: each subsystem's
termination answers the question for its own residue class (page 34),
so the theorem says that a nonconvergent trajectory meets each of the
classes 2, 3, 4 and 6, not merely their union.

## Proof and use

**Read status: claims checked; proof not verified.** The statement, its
setting and the conjectures were read on the page images of arXiv page 34
and CADE copy page 13. The proofs are automated termination proofs of the
restricted systems (interpretations found by SAT), which are not
reproduced in either version and were not checked here.

In the corpus,
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/_index|L568's yah_termination_certificates route]]
cites this as "their Theorem 6", the CADE number, and reads it as a
machine-certified "every nonconvergent trajectory hits {2, 3, 4, 6} mod
8", adding its own gloss that the statement is free of infinitely-often
quantifiers by tail invariance; that gloss is the route's, not the
print's. Cautions: the print speaks of Collatz trajectories in the
paper's convention, the trajectories of C, whose even terms include the
values 3n + 1 that the shortcut map T skips; the reading for
T-trajectories, or the passage from "cannot avoid" to "hits infinitely
often", is the consumer's obligation.
