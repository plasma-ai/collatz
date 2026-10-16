---
name: erdos_1958_remarks_theory_diophantine_approximation
title: "Erdős–Szüsz–Turán (1958): Remarks on the theory of diophantine approximation"
desc: |
  The measure of the a in (0, 1) with a solution of |a - x/y| <= A/y^2 with
  N <= y <= cN: positive lower bounds in the limit, the limit
  12 A log c / pi^2 for small A, a bound below 1 for large A and c, and a
  convergent denominator in [N, cN] on a set of measure at least
  (3/pi^2)(1 - 1/c^2). Metric context for the convergents of log2(3).
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Erdős–Szüsz–Turán (1958): Remarks on the theory of diophantine approximation

[[_index|..]]

[[erdos_1958_remarks_theory_diophantine_approximation/erdos_1958_remarks_theory_diophantine_approximation.pdf|erdos_1958_remarks_theory_diophantine_approximation.pdf]]: ...

***

P. Erdős, P. Szüsz, P. Turán: Remarks on the theory of diophantine
approximation, Colloq. Math. 6 (1958), 119--126 (MR 21 #1290; Zentralblatt
87, 43).

The authors study the localization problem for |a - x/y| <= A/y^2 with 0 < a < 1
and coprime integers x, y with y > 1, asking for the measure of the set S(N,A,c)
of those a for which the inequality is solvable with N <= y <= cN. Contrary to
the guess that the constraint forces measure zero, Theorem I gives lim inf
|S(N,A,c)| >= (3/pi^2)(1 - 1/c^2) min(1, 2A) for A > 0 and c > 1, and Theorem II
sharpens this to (3/pi^2)(5/4 - 2/c^2) for A >= 1 and c >= 2. Theorem III
establishes that for 0 < A < c/(1+c^2) the limit exists and equals f(A,c) = 12 A
log c / pi^2, while Theorem IV shows |S(N,A,c)| < 1 - 1/(40 A^4 c^4 pi) for A >
10 and c > 10 and all large N (p. 120), so the limit, if it exists, is below 1.
Whether f(A,c) exists for all A > 0 and c > 1 is posed as Problem I (P 241), and
Problem II (P 242) asks the analogous question for R(N,c), the set of a whose
regular continued fraction has a denominator q_v in [N, cN], with Theorem I at A
= 1/2 giving the first step.

Source: <https://users.renyi.hu/~p_erdos/1958-15.pdf>. The file's text layer
carries no copyright or license line; the journal's record offers the PDF under
the download link "Free download under CC-BY license" and names no version or
URL for it
(https://www.impan.pl/en/publishing-house/journals-and-series/colloquium-mathematicum/all/6/1/112202/remarks-on-the-theory-of-diophantine-approximation,
read 2026-10-02): the Creative Commons Attribution license, with no version
stated.

**Results.**

- Theorem I: For A > 0 and c > 1, lim inf_{N to infinity} |S(N,A,c)| >=
  (3/pi^2)(1 - 1/c^2) min(1, 2A) (p. 120; Theorems I and II are printed with
  lim, read as lim inf since the limit is not known to exist).
- Theorem II: For A >= 1 and c >= 2, lim inf_{N to infinity} |S(N,A,c)| >=
  (3/pi^2)(5/4 - 2/c^2).
- Theorem III: For 0 < A < c/(1+c^2) the limit f(A,c) = lim |S(N,A,c)| exists
  and equals 12 A log c / pi^2.
- Theorem IV: For A > 10 and c > 10 and all sufficiently large N, |S(N,A,c)| <
  1 - 1/(40 A^4 c^4 pi), so f(A,c) < 1 if it exists.
- Problem I (P 241): Does lim_{N to infinity} |S(N,A,c)| exist for all A > 0 and
  c > 1, and if so what is its explicit form?
- Problem II (P 242): For R(N,c) the set of a in (0,1) whose regular continued
  fraction has a denominator q_v in [N, cN], does lim |R(N,c)| = Phi(c) exist,
  and what is it?

## Bears on

**Bears on.** Context only, not a consumed result. The corpus reads
$\log_23$ through its continued-fraction convergents:
[[../wiki/theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|L441]]
works on the certified ladder of its first ten convergents $h/q$, and
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/three_gap_rotation_port/_index|L526's closed three-gap rotation port]]
records that no published three-gap or bounded-remainder theorem covers the
band-renormalized class it would need. This paper is metric. Its theorems
measure the set of $a$ with a good approximation $x/y$, $N\le y\le cN$, and
its Corollary, Theorem I at $A=1/2$, gives a convergent denominator in
$[N,cN]$ on a set of measure at least $(3/\pi^2)(1-1/c^2)$ in the limit: at
most a generic baseline for how often a window of denominators holds a
convergent. It says nothing about a single number such as $\log_23$. No lead
or claim consumes it, and no verdict changes.
