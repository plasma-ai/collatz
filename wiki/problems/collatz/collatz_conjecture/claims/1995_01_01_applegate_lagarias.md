---
name: problems/collatz/collatz_conjecture/claims/1995_01_01_applegate_lagarias
title: Applegate and Lagarias, at least x^0.81 starts reach each target
desc: |
  Applegate–Lagarias's 1995 Theorem 1.1 (Math. Comp., part II) that for each
  target a not divisible by 3 the signed starts of size at most x whose
  shortcut-map orbit reaches a number at least c_a x^0.81. Refereed; partial.
authors:
- David Applegate
- Jeffrey C. Lagarias
status: accepted
claim: proved
scope: partial
evidence:
- refereed
published: 1995-01
submitted: null
links:
- url: https://doi.org/10.1090/S0025-5718-1995-1270613-2
  kind: paper
- url: https://doi.org/10.1090/S0025-5718-1995-1270612-0
  kind: paper
created: 2026-10-07T05:06:38Z
updated: 2026-11-25T07:24:21Z
---

***

**Claim.** For the shortcut map T on the integers, T(n) = (3n + 1)/2 for odd
n and n/2 for even n (display (1.1), p. 427 of part II), and an integer
target a, let pi_a(x) count the integers n with |n| ≤ x whose T-orbit reaches
a at some iterate r ≥ 0 (display (1.2)); the count is over integers of
either sign, as printed. Applegate and Lagarias prove (Theorem 1.1, p. 428)
that for each integer a not divisible by 3 there is a constant c_a > 0 with
pi_a(x) ≥ c_a x^{0.81} for all x ≥ a, the exponent printed as .81; the
abstract (p. 427) states the bound as pi_a(x) ≥ x^{0.81} for sufficiently
large x. For the target a = 1 this bounds from below the number of starts
whose orbit reaches 1. The proof is a linear program on the Krasikov
inequalities, the level-k difference systems on the residue classes modulo
3^k, together with an explicit feasible solution the paper says is too long
to write out conveniently; Table 4.1 (p. 436) lists the optimized
approximations through level 9, ending at 0.816831, which the result page
does not identify with the theorem's exponent. In the same issue, part I
proves by a tree search (Theorem 1.2, p. 413) the weaker bound
pi_a(x) ≥ c_a x^{0.65} for all x ≥ |a|, with the same count and target
restriction.
[[../library/applegate_lagarias_1995_density_bounds_2/table_4_1|The part II
result page records Theorem 1.1 with the counting convention (1.1)–(1.2),
the no-truncation program and Table 4.1's printed values]];
[[../library/applegate_lagarias_1995_density_bounds_1/theorem_1_2|the part I
result page records Theorem 1.2 with its signed count, target restriction
and threshold]].

**Covers.** For every target a not divisible by 3, a lower bound of order
x^{0.81} on the number of signed starts of size at most x whose shortcut-map
orbit reaches a; for a = 1, the signed starts reaching 1, with an exponent
above the 3/7 of
[[problems/collatz/collatz_conjecture/claims/1988_12_12_krasikov|Krasikov's
claim page, whose difference inequalities the method generalizes]] for
positive starts and above the 0.65 of part I. The bound is sublinear, so it
is not a density statement about
[[problems/collatz/collatz_conjecture/_index|the Collatz conjecture problem]];
it settles no single orbit, its constant is not made effective, and the
result page does not reduce the signed count to positive starts.
[[problems/collatz/collatz_conjecture/claims/2002_04_30_krasikov_lagarias|The
Krasikov–Lagarias claim page records the later exponent 0.84 for positive
targets]]. Part I poses the linear bound as Conjecture A (p. 411): for each a
not divisible by 3 a constant c_a > 0 with π_a(x) ≥ c_a x for all x ≥ |a|;
[[problems/collatz/collatz_conjecture/claims/2026_09_28_el_jaouhari|El
Jaouhari's claim page records an unrefereed claimed proof of it, resting on
Mazur's predecessor-density claim for positive targets and on a new 3x − 1
analogue for negative ones]].

**Depends on.** Nothing in this wiki; the result is the paper's own theorem.

**Dating.** Both cards record the issue the articles print, Math. Comp. 64,
no. 209, January 1995; the Crossref records of both DOIs, read 2026-10-07,
give only the year 1995. The page is dated by the printed issue month, the
day in the page name is a placeholder, and one page covers both papers
because they appear in the same issue by the same authors.

**Acceptance.** Refereed: Math. Comp. 64 (1995), no. 209, 427–438 (part II)
and 411–426 (part I).

**Read depth.** The part II card records claims checked for Table 4.1 and
the listed statement clauses, on the page images of the journal PDF:
the abstract and displays (1.1)–(1.3) (p. 427), Theorem 1.1 and the
proof-location paragraph after it (p. 428), the conventions of Proposition
2.1 (p. 429) and of (2.9c) (p. 430), the exponent convention (3.1) (p. 432),
and Table 4.1 with its program (p. 436), with a retained scoped
source-statement review recording a pass as of 2026-09-11. The part I card
records claims checked for Theorem 1.2 and definitions (1.1)–(1.2) (pp. 411
and 413), with a retained review recording a pass. Neither proof, the
linear-program solution, the tabulated values' feasibility nor any
effective constant is verified. This page claims the two theorems as
printed; it does not claim the Table 4.1 exponents as theorems, a count of
positive starts, or a computable constant.
