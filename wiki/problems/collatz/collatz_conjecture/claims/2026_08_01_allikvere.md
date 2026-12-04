---
name: problems/collatz/collatz_conjecture/claims/2026_08_01_allikvere
title: Allikvere, at least x^0.9145 starts reach each target
desc: |
  Allikvere's Theorem 1.1 (Zenodo deposit, August 2026): the linear program
  of Krasikov and Lagarias is feasible at level 20 with lambda = 377/200,
  so pi_a(x) >= x^0.9145 for every positive target a not divisible by 3 and
  all large x, by Krasikov and Lagarias's Theorems 2.2 and 6.1 and a
  deposited certificate. Unrefereed; the certificate is not rerun here;
  partial.
authors:
- Jaan Allikvere
status: claimed
claim: proved
scope: partial
published: 2026-08-01
submitted: null
links:
- url: https://doi.org/10.5281/zenodo.21728793
  kind: preprint
  date: 2026-08-01
created: 2026-12-03T10:49:35Z
updated: 2026-12-03T10:49:35Z
---

***

**Claim.** For the shortcut map T(n) = n/2 for even n and (3n + 1)/2 for
odd n on the positive integers, and a positive integer a not divisible by
3, let pi_a(x) count the integers 1 ≤ n ≤ x whose T-orbit reaches a (p. 1
of the paper). Allikvere states (Theorem 1.1, pp. 1–2) that for each such
a, pi_a(x) ≥ x^{0.9145} for all sufficiently large x ≥ x_0(a); more
precisely, that the linear program L^NT_20(lambda) of Krasikov and Lagarias
is feasible at lambda = 377/200, so that the conclusion holds with any
exponent below log_2(377/200) = 0.9145645…. The paper reduces the theorem
(Proposition 2.2, p. 3) to that feasibility through
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|Krasikov and Lagarias's Theorem 2.2]]
and the argument of
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|their Theorem 6.1]].
The feasible point is one explicit positive vector with 3^19 =
1,162,261,467 principal variables, found by a power iteration and then
checked row by row: the abstract says that, with certified rational lower
bounds for the two irrational coefficients of the program, all the
inequalities hold with a uniform relative margin above 1.8 · 10^{−4}.

**Covers.** For every positive target a not divisible by 3, at least
x^{0.9145} starts up to x reach a once x is large: this would raise the
exponent 0.84 of
[[problems/collatz/collatz_conjecture/claims/2002_04_30_krasikov_lagarias|the Krasikov–Lagarias claim page, the highest accepted exponent of this kind]],
with the same unspecified threshold x_0(a). The bound is sublinear, so it
is not a density statement about
[[problems/collatz/collatz_conjecture/_index|the Collatz conjecture problem]],
and it settles no single orbit. Two other deposits of the same summer claim
larger exponents by the same program:
[[problems/collatz/collatz_conjecture/claims/2026_07_28_muller|Müller's, deposited four days earlier, at level 25 and for the target 1 with explicit constants]],
which this paper does not cite, and
[[problems/collatz/collatz_conjecture/claims/2026_08_29_ni_yang|Ni and Yang's, at level 23, which cites this deposit and gives it priority at level 20]].
A linear count for the target 1 is
[[problems/collatz/collatz_conjecture/claims/2026_09_05_mazur|Mazur's positive-density claim page, accepted on formalized evidence and later than this deposit]].

**Depends on.** Nothing in this wiki. The claim rests on Krasikov and
Lagarias's Theorems 2.2 and 6.1, refereed theorems that the library
records at claims-checked depth, and on the certificate deposited with the
paper, which is not rerun here.

**Dating.** The page is dated by the Zenodo record,
doi:10.5281/zenodo.21728793, whose publication date is 2026-08-01; the
record's metadata, read 2026-12-03, give its creation as 2026-07-31,
23:15 UTC. The record is typed as a dataset under CC BY 4.0 and holds the
paper (9 pages), the certificate vector (9.3 GB), two verifiers, the
search programs, control certificates at the levels 11 and 12, logs and a
manifest. This is another work than
[[problems/collatz/collatz_conjecture/claims/2026_07_13_allikvere|the same author's preprint on natural density, which has its own claim page]].

**Standing.** Unrefereed. The paper's disclosure (pp. 8–9) says that
generative AI tools were used for drafting, editing, literature search and
code generation, and that the author verified every mathematical statement,
citation and reported computational result. Nothing in this corpus rests
on the claim.

**Read depth.** Read in the deposited PDF on 2026-12-03: the abstract, the
introduction with Theorem 1.1 (pp. 1–2), and the acknowledgments and
disclosure (pp. 8–9); the statements of Theorem 2.1, Proposition 2.2 and
Lemma 3.1 were located and not read clause by clause. No proof is checked,
the certificate was not downloaded, and no verifier is run. This page
records the claim as printed and nothing about the certificate.
