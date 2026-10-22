---
name: problems/collatz/collatz_conjecture/claims/2002_04_30_krasikov_lagarias
title: Krasikov and Lagarias, at least x^0.84 starts reach each target
desc: |
  Krasikov–Lagarias's Theorem 6.1 (Acta Arith. 2003; arXiv 2002) that every
  positive target not divisible by 3 has at least x^0.84 shortcut-map
  predecessors up to x for all large x. Refereed; partial; preprint read.
authors:
- Ilia Krasikov
- Jeffrey C. Lagarias
status: accepted
claim: proved
scope: partial
evidence:
- refereed
published: 2002-04-30
submitted: null
links:
- url: https://arxiv.org/abs/math/0205002v1
  kind: preprint
  date: 2002-04-30
- url: https://doi.org/10.4064/aa109-3-4
  kind: paper
created: 2026-10-07T05:06:38Z
updated: 2026-10-17T21:47:30Z
---

***

**Claim.** For the shortcut map T(n) = n/2 for even n and (3n + 1)/2 for odd
n on the positive integers, and a positive integer target a, let pi_a(x)
count the positive integers n ≤ x whose T-orbit reaches a at some iterate
j ≥ 0. Krasikov and Lagarias prove (Theorem 6.1, p. 16 of the preprint read)
that for every positive integer a not divisible by 3 there is a threshold
x_0(a) such that pi_a(x) ≥ x^{0.84} for every x ≥ x_0(a). The target carries
no parity or non-cycle restriction; the threshold depends on a and is not
specified. The proof applies Theorem 2.2 (p. 5), by which a feasible
solution of the paper's linear program LNT_k(lambda), for k ≥ 2 and
1 ≤ lambda ≤ 2, gives phi_k^m(y) ≥ Delta_1 c_k^m lambda^y for every class
m ≡ 2 (mod 3) modulo 3^k and every y ≥ 0, with Delta_1 = 1/(4 max c_k^m),
to a computer-found feasible solution at k = 11 and lambda = 1.7922310.
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|The
result page records Theorem 6.1 with its counting definition, target domain
and unspecified threshold]], and
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|the
Theorem 2.2 page records the conditional bound, the program and the
preprint's conflicting printed indices]].

**Covers.** For every positive target a not divisible by 3, at least x^{0.84}
starts up to x reach a once x is large; for a = 1, the starts whose
shortcut-map orbit reaches 1, raising the exponent 0.81 of
[[problems/collatz/collatz_conjecture/claims/1995_01_01_applegate_lagarias|the
Applegate–Lagarias claim page, whose linear program this paper's
difference-inequality method extends]]. The bound is sublinear, so it is not
a density statement about
[[problems/collatz/collatz_conjecture/_index|the Collatz conjecture problem]];
it settles no single orbit, and the statement gives its threshold neither
in computable form nor uniformly over targets. A linear count for the target
1 is
[[problems/collatz/collatz_conjecture/claims/2026_09_05_mazur|Mazur's
positive-density claim page, which does not extend to other targets]]; a
linear count for every target not divisible by 3, with an ineffective
threshold as here, is claimed on
[[problems/collatz/collatz_conjecture/claims/2026_09_06_mazur|Mazur's
predecessor-density claim page, an unrefereed preprint]].

**Depends on.** Nothing in this wiki; the result is the paper's own theorem.

**Dating.** The page is dated by the first posting, arXiv:math/0205002v1,
submitted 2002-04-30 (the arXiv API record, read 2026-10-07, and the date
on the preprint's title page); the refereed publication is Acta Arith. 109
(2003), no. 3, 237–258, whose Crossref record, read 2026-10-07, gives only
the year 2003.

**Acceptance.** Refereed: Acta Arith. 109 (2003), no. 3, 237–258. The copy
read is the 2002 preprint; the card records that the journal edition has not
been compared with it, so the published pagination and any corrections are
not recorded here.

**Read depth.** The card records claims checked, on the page images of the
preprint read, for Theorem 6.1's statement and the map convention (file
pp. 16 and 1) and for Table 2's k = 11 data (pp. 16–17); Theorem 2.2's
statement and the program text (pp. 3–5) are read clause by clause but
carry the preprint's conflicting indices, which the result page records
rather than resolves; a retained scoped source-fidelity review records a
pass as of 2026-09-11 for Theorem 2.2 and Table 2. No proof is verified, the
feasibility of the k = 11 solution is not checked, and the journal edition
is not compared. This page claims Theorem 6.1 as printed in the preprint
and nothing about the proof, the numerical certificate or the published
text.
