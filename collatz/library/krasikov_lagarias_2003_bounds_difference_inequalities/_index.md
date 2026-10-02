---
name: library/krasikov_lagarias_2003_bounds_difference_inequalities
desc: |
  Krasikov-Lagarias: the held 2002 preprint of the 2003 paper, with
  Theorems 6.1 and 2.2, Table 2 numerical data, and explicit reading
  limits for the printed LP definitions and consumer translations.
tags: []
sources: []
license: reserved
created: 2026-07-23T19:53:05Z
updated: 2026-09-11T03:56:46Z
---

# library/krasikov_lagarias_2003_bounds_difference_inequalities

[[library/_index|..]]

[[library/krasikov_lagarias_2003_bounds_difference_inequalities/evidence/_index|evidence/]]: Retained source-fidelity evidence and its exact review subjects.

[[library/krasikov_lagarias_2003_bounds_difference_inequalities/krasikov_lagarias_2003_bounds_difference_inequalities.pdf|krasikov_lagarias_2003_bounds_difference_inequalities.pdf]]: ...

[[library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|table_2]]: Table 2 of the held 2002 preprint: the k = 11 numerical data and
printed gamma ladder used by L83, L148 and L149. Computation
attribution and supremum notation are explicit; the decimals
are not exact feasible-point or optimality certificates.

[[library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|theorem_2_2]]: Theorem 2.2 of the held 2002 preprint: a feasible LNT_k(lambda)
solution gives a normalized exponential bound for phi_k^m on the
paper's m = 2 mod 3 classes. Printed definition and LP index
conflicts remain explicit; proofs and numerical feasibility are unverified.

[[library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|theorem_6_1]]: Krasikov-Lagarias Theorem 6.1: every positive target not divisible by three
has at least x^0.84 shortcut-map predecessors below x for all sufficiently
large x. The target-dependent threshold is unspecified; the statement is
checked, and the source proof is not verified here.

***

## Source

[[library/krasikov_lagarias_2003_bounds_difference_inequalities/krasikov_lagarias_2003_bounds_difference_inequalities.pdf|krasikov_lagarias_2003_bounds_difference_inequalities.pdf]] is the canonical held source.

The title page identifies this copy as **arXiv:math/0205002v1 [math.NT],
April 30, 2002**, by Ilia Krasikov and Jeffrey C. Lagarias. The PDF has 21
file pages. The public version reference is
[arXiv:math/0205002v1](https://arxiv.org/abs/math/0205002v1).
The Acta Arithmetica citation below identifies the journal publication;
the journal edition has not been compared with this holding, so its
pagination and any corrections are not substituted for the preprint's.

Held as
[krasikov_lagarias_2003_bounds_difference_inequalities.pdf](krasikov_lagarias_2003_bounds_difference_inequalities.pdf):
219,192 bytes, SHA-256
`e85284de1f3a71257fd5d7af3669139093214a9b7252ba6df909115e79db5af2`. The arXiv
record for arXiv:math/0205002, a 2002 submission, carries no license field
(arXiv's assumed 1991-2003 license applies); every right stays reserved. Its
metadata names GPL Ghostscript 10.01.2 as producer and carries a November 26,
2024 creation/modification timestamp. These are properties of the held PDF
object, not a later mathematical version or evidence that its bytes equal an
original arXiv download. The source filename and bytes are preserved.

The following locations have been inspected on this copy's page images.
File-page numbers are one-based; the title page has no visible printed
page numeral. Location coverage does not certify the source proofs.

| Material | Printed page | PDF file page |
| --- | --- | --- |
| Title, version/date, and shortcut-map convention | Unnumbered title page | 1 |
| LP parameter and exponent context | 2 | 2 |
| Counting functions, phi functions, residue-class set (2.2), and difference system (2.3)–(2.6) | 3 | 3 |
| Linear program (2.7)–(2.14) | 4 | 4 |
| Principal/auxiliary variables, (2.15), and Theorem 2.2, (2.16)–(2.17) | 5 | 5 |
| Theorem 2.2 proof roadmap, before Section 3 | 6 | 6 |
| Theorem 2.2 proof location and named dependencies only | 15 | 15 |
| Theorem 6.1, Table 2, and computation attribution | 16 | 16 |
| Definition of the supremum lambda_k and Table 2 notation context | 17 | 17 |

This is a bounded statement/definition and provenance reading of nine
pages, not a read of the complete paper. The preprint contains inconsistent
indices in the phi definition on page 3 and the auxiliary-variable
constraints on pages 4–5; those require an explicit textual qualification
when extracting Theorem 2.2. No proof or LP feasibility computation is
verified by this location inventory.

## Extracted results and uses

Ilia Krasikov and Jeffrey C. Lagarias, *Bounds for the 3x+1 Problem using
Difference Inequalities*, arXiv:math/0205002v1 (April 30, 2002), is the
held 21-page preprint. The existing bibliographic record identifies the
journal publication as *Acta Arithmetica* 109 (2003), 237–258. The paper
uses functional difference inequalities and associated linear programs
to obtain lower bounds for shortcut-map predecessor counts.

- [[library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|Theorem 6.1]]
  states the asymptotic `x^0.84` bound for each positive target not
  divisible by three, including even targets and cycle targets. The
  threshold depends on the target and is unspecified.
- [[library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|Theorem 2.2]]
  gives an exponential lower bound from a feasible solution of the
  paper's LP. Its direct class domain is `m in [3^k]`, meaning
  `m = 2 mod 3`; phi excludes cycle targets. Literal definitions,
  inconsistent printed indices and contextual readings are separated
  on that canonical page.
- [[library/krasikov_lagarias_2003_bounds_difference_inequalities/table_2|Table 2]]
  records the `k = 11` numerical data and the printed gamma ladder
  used for consumer comparisons, with computation attribution and
  qualifications on finite decimals and supremum notation.

[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83's
asymptotic size floor]] consumes Theorem 6.1 and a scale-free translation
of Theorem 2.2 with Table 2's `k = 11` data. The former retains its
unspecified target-dependent threshold; the latter retains its
cycle exclusion and numeric-LP grade. The source's direct Theorem 2.2
domain does not itself cover every non-cycle target not divisible by
three. L83's
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_proof|source-use discussion]]
describes the application target as `2 mod 3`; neither that target
construction nor a broader residue-class bridge is verified here.

[[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]] and
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]] use Table 2's
gamma digits as consistency data, not proof dependencies. The canonical
table page identifies the printed numbers without promoting numerical
agreement to an exact supremum identity. The
[[research/g2_divergence/b1/asymptotic_size_floor_l83/doors/exact_lp_certification/_index|exact-LP certification door]]
retains the open obligation to supply exact feasible-point support for
an effective floor. No such certificate or LP solve accompanies this
extraction.

## Reading status and retained scope

**Claims checked:** Theorem 6.1's statement and map convention on file
pages 16 and 1; Table 2's caption, `k = 11` row, reported gamma column
and computation attribution on page 16, with the specified notation on
pages 16–17. Those result pages state the exact comparison scope.
**Partially covered:** Theorem 2.2's printed conditional statement and
its literal definitions/LP text on pages 3–5 have been read clause by
clause, but the conflicting indices prevent presenting a fully
reconciled LP specification as checked. The contextual readings are
explicitly labeled, and the general-target consumer bridge remains
separate. No source proof, numerical feasible point or optimality
claim has been verified.

The earlier source record attributed claims-checked coverage of
Theorem 6.1, the scale-free import of Theorem 2.2 and the Table 2
`k = 11` constants to
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_proof|L83's source-use discussion]]
and the literature-interface audit described in
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83's standing account]].
That recorded warrant retains its original subject and scope. This page
claims neither independent coverage of these extracted pages nor a
resolution of their printed-definition qualifications from that record.
L83's claim tier is not a source proof-verification status.

Theorem 2.2's proof location and named dependencies were inspected on
page 15, with the roadmap on pages 5–6; the source proof was not audited.
Theorems 3.2, 4.1 and 5.1 are dependency pointers, not additional
statement extractions. Other source pages, the journal edition, any
external erratum, and unnamed consumers are outside this reading
coverage.

The [[library/krasikov_lagarias_2003_bounds_difference_inequalities/evidence/verify/theorem_2_2_table_2/_index|retained scoped source-fidelity review]]
records PASS for revision `95db850ba522b82f5a312fe7f118a54029f2c40c`. That pin
excludes this filing link and later metadata; the verdict grants no source or
consumer proof, numerical or LP certificate, or tier award.
