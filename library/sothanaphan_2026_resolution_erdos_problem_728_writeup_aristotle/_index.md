---
name: sothanaphan_2026_resolution_erdos_problem_728_writeup_aristotle
title: "Sothanaphan (2026): Resolution of Erdős Problem #728: a writeup of Aristotle's Lean proof"
desc: |
  Writeup of a Lean proof: Kummer's theorem makes nu_p(C(2m,m)) the carry
  count of m + m in base p, and a residue-class and Chernoff count finds
  carry-rich, spike-free m, giving a!b! | n!(a+b-n)! with a+b-n of order
  log n and a density-one valuation gap. Carry-statistics context for the
  Kummer carry ledger of L541; not consumed.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-16T00:44:01Z
---

# Sothanaphan (2026): Resolution of Erdős Problem #728: a writeup of Aristotle's Lean proof

[[_index|..]]

[[sothanaphan_2026_resolution_erdos_problem_728_writeup_aristotle/sothanaphan_2026_resolution_erdos_problem_728_writeup_aristotle.pdf|sothanaphan_2026_resolution_erdos_problem_728_writeup_aristotle.pdf]]: ...

[[sothanaphan_2026_resolution_erdos_problem_728_writeup_aristotle/source_digest|source_digest]]: Records selected statements, formal-source provenance, and verification
scope for the retained Sothanaphan preprint.

[[sothanaphan_2026_resolution_erdos_problem_728_writeup_aristotle/theorem_1|theorem_1]]: For fixed 0 < C_1 < C_2 and 0 < epsilon < 1/2 there are infinitely many
triples (a, b, n) with epsilon n <= a, b <= (1 - epsilon) n,
a!b! | n!(a+b-n)! and C_1 log n < a+b-n < C_2 log n.

[[sothanaphan_2026_resolution_erdos_problem_728_writeup_aristotle/theorem_2|theorem_2]]: For absolute c_1, c_2 > 0 the set of m for which nu_p(C(2m,m)) -
nu_p(C(m+k,m)) >= c_2 (log m / log p) [p <= 2k] for every prime p and every
0 <= k <= exp(c_1 sqrt(log m)) has density 1; the appendix derives three
divisibility consequences from it.

***

Nat Sothanaphan, *Resolution of Erdős Problem #728: a writeup of Aristotle's
Lean proof*. arXiv preprint (2026), version 5 (submitted 2026-01-26; PDF dated
2026-01-27), arXiv:2601.07421v5. The arXiv record
(https://arxiv.org/abs/2601.07421, read 2026-10-02) names the Creative Commons
Attribution 4.0 license.

The paper gives a human-readable account of a reported Lean proof. Its Theorem 1
gives a logarithmic gap window for the factorial divisibility
a!b! | n!(a+b-n)!, while Appendix Theorem 2 and the following deductions carry
the same valuation method to a density-one set of m and to the primes dividing
the denominator of (2m)!/(m!(m+k)!). A later appendix gives an effective
wider-prime-range theorem, two density-one corollaries, and the sharp constant
for the interval-product corollary. The exact selected statements, method map,
and printed-page locators are recorded in [the source digest](source_digest.md).

**Formal source.** The paper cites
[Erdos728b.lean](https://github.com/plby/lean-proofs/blob/main/src/v4.24.0/ErdosProblems/Erdos728b.lean),
accessed by the paper on 2026-01-27, as the formal source corresponding to its
writeup.

**Reported verification.** Sothanaphan reports that GPT-5.2 Pro and Harmonic's
Aristotle produced the formal proof, that Kevin Barreto operated the system,
that Boris Alexeev reran Aristotle to simplify it into the cited Lean file, and
that the author translated and revised the exposition. These roles and the
paper's claims are reported provenance; they are not a local build result.

**Local verification.** The retained PDF is the arXiv v5 file, as its arXiv
stamp and title page show. Rendered physical pp. 2 and 5–20 were inspected for
the selected statements, method map, effective bounds, and source identity.
Read status: claims checked for the consumed statements, Theorem 1 (p. 2) on
[[sothanaphan_2026_resolution_erdos_problem_728_writeup_aristotle/theorem_1|theorem_1]]
and Theorem 2 with its deductions (pp. 13–14) on
[[sothanaphan_2026_resolution_erdos_problem_728_writeup_aristotle/theorem_2|theorem_2]];
their proofs were not checked step by step.

**Source artifact.** [arXiv:2601.07421v5](https://arxiv.org/abs/2601.07421v5),
submitted 2026-01-26 and dated 2026-01-27.

## Bears on

**Bears on.** The claim
[[../wiki/theory/g2_divergence/L541_saturation_ledger_and_dfa/_index|L541]]
proves the exact Kummer carry ledger of the Collatz odd steps,
s_2(x_{i+1}) = 2s_2(x_i) + 1 - t_i - c_i, with c_i the binary carries of
2x_i + (x_i + 1), and leaves open a Cesaro bound on those carries along an
orbit. This paper works the same Kummer identity, the carries of m + m in base
p, statistically: Lemmas 6-14 count the failures by residue classes and a
Chernoff bound to find, in each interval [M, 2M], an m that is carry-rich at
every prime p <= 2k and free of high prime-power spikes among m + 1, ...,
m + k, and the effective appendix adds a two-state Markov-chain estimate for
carry propagation (Lemma 15). That is a possible technique for carry
statistics, and the Lean file the paper writes up is a reference for
formalizing a Kummer-carry argument (reported, not built here); the source is
context, not a consumed result. Its counts run over the integers of an
interval, the doubling m + m and the primes p <= 2k, not over the points of a
Collatz orbit or the addition 2x + (x + 1), and it says nothing about the open
clauses of L541.
