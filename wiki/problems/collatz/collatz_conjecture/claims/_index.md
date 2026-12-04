---
name: problems/collatz/collatz_conjecture/claims
title: Claims on the Collatz conjecture
desc: |
  Claims from outside the project about the Collatz conjecture:
  stopping-time and density results, and a pending full-proof preprint.
  Each page distinguishes the claimed scope from accepted evidence.
tags: []
sources: []
created: 2026-10-07T05:20:48Z
updated: 2026-12-03T10:51:19Z
---

# Claims on the Collatz conjecture

[[problems/collatz/collatz_conjecture/_index|..]]

[[problems/collatz/collatz_conjecture/claims/1976_01_01_terras|1976_01_01_terras]]: Terras's 1976 theorems (Acta Arith.) that the natural density of starts
whose shortcut-map stopping time is at least k exists for every k and tends
to zero: almost every start has an iterate below itself. Refereed; partial;
an outside Lean formalization of the density-one consequence, not built here.

[[problems/collatz/collatz_conjecture/claims/1977_07_01_everett|1977_07_01_everett]]: Everett's 1977 Theorem 2 (Adv. Math.) that the positive integers with some
shortcut-map iterate below themselves have natural density one, on the
finite parity-vector bijection of Theorem 1. Refereed; partial.

[[problems/collatz/collatz_conjecture/claims/1988_12_12_krasikov|1988_12_12_krasikov]]: Krasikov's 1989 Theorem 1 (Internat. J. Math. Math. Sci.) that the number
of starts up to x whose shortcut-map trajectory reaches 1 exceeds c x^{3/7},
by difference inequalities on residue classes modulo 9. Refereed; partial.

[[problems/collatz/collatz_conjecture/claims/1995_01_01_applegate_lagarias|1995_01_01_applegate_lagarias]]: Applegate–Lagarias's 1995 Theorem 1.1 (Math. Comp., part II) that for each
target a not divisible by 3 the signed starts of size at most x whose
shortcut-map orbit reaches a number at least c_a x^0.81. Refereed; partial.

[[problems/collatz/collatz_conjecture/claims/2002_04_30_krasikov_lagarias|2002_04_30_krasikov_lagarias]]: Krasikov–Lagarias's Theorem 6.1 (Acta Arith. 2003; arXiv 2002) that every
positive target not divisible by 3 has at least x^0.84 shortcut-map
predecessors up to x for all large x. Refereed; partial; preprint read.

[[problems/collatz/collatz_conjecture/claims/2019_09_08_tao|2019_09_08_tao]]: Tao's Theorem 1.3 (Forum Math. Pi 2022; arXiv 2019) that for every function
f tending to infinity the orbit minimum satisfies Col_min(N) < f(N) for
almost all N in logarithmic density. Refereed; partial; arXiv v7 read;
two outside Lean formalizations, not built here.

[[problems/collatz/collatz_conjecture/claims/2025_10_27_cain|2025_10_27_cain]]: Cain's Figshare preprint claims convergence of every positive Collatz
orbit through finite ascents and unavoidable strong descents.
Metadata and abstract read; proof unexamined and no acceptance recorded.

[[problems/collatz/collatz_conjecture/claims/2026_07_13_allikvere|2026_07_13_allikvere]]: Allikvere's Theorem 1.2 (Zenodo, version 1) that for every f tending to
infinity Col_min(N) < f(N) on a set of natural density one; version 2 adds
Corollary 1.4, a witness within fewer than 12 ln N ordinary steps for large
N, and Theorem 1.3, a timed fixed-target rate
O((log N_0)^(-1/29) + x^(-1/2000)). Unrefereed; partial.

[[problems/collatz/collatz_conjecture/claims/2026_07_21_mazur|2026_07_21_mazur]]: Mazur's Theorem 1.1 (ProofAtlas, version 2) that for every f tending to
infinity, natural density one of starts have an ordinary iterate below f(N)
within C_Coll log N steps, C_Coll < 436. Unrefereed, unbuilt here; partial.

[[problems/collatz/collatz_conjecture/claims/2026_07_28_muller|2026_07_28_muller]]: Müller's Theorem 2.3 (Zenodo preprint, July 2026): the linear program of
Krasikov and Lagarias is feasible at level 25 with lambda = 1915297/10^6,
so pi_1(x) >= 1.591e-6 x^0.93756... for every x >= 5, by Krasikov and
Lagarias's Theorem 2.2 and a deposited certificate. Unrefereed; the
certificate is not rerun here; partial.

[[problems/collatz/collatz_conjecture/claims/2026_08_01_allikvere|2026_08_01_allikvere]]: Allikvere's Theorem 1.1 (Zenodo deposit, August 2026): the linear program
of Krasikov and Lagarias is feasible at level 20 with lambda = 377/200,
so pi_a(x) >= x^0.9145 for every positive target a not divisible by 3 and
all large x, by Krasikov and Lagarias's Theorems 2.2 and 6.1 and a
deposited certificate. Unrefereed; the certificate is not rerun here;
partial.

[[problems/collatz/collatz_conjecture/claims/2026_08_14_shaik|2026_08_14_shaik]]: Shaik's Theorem 1.1 and Corollary 1.2 (Zenodo 4.0.2; Hexagon): for all U,
R tending to infinity, natural density one of n have T^k(n) = Col^l(n) <
(log n)^A_FP U(n), A_FP ~ 9.9911, with l = (3/log(4/3)) log n +
O(sqrt(log n log log n)) and both orbits below n R(n). Not an arbitrary
threshold. Unrefereed, unbuilt here; partial.

[[problems/collatz/collatz_conjecture/claims/2026_08_29_ni_yang|2026_08_29_ni_yang]]: Ni and Yang's Theorem 1.4 (Zenodo preprint, August 2026): the linear
program of Krasikov and Lagarias is feasible at level 23 with
lambda = 2^(9295/10000), so pi_a(x) >= x^0.9294 for every positive target
a not divisible by 3 and all large x, by Krasikov and Lagarias's Theorem
2.2 and a certificate checked in integer arithmetic. Unrefereed; the
certificate is not rerun here; partial.

[[problems/collatz/collatz_conjecture/claims/2026_09_05_mazur|2026_09_05_mazur]]: Mazur's Theorem 1.1 (ProofAtlas, version 2) that with a fixed explicit c > 0
and cutoff X0 at least cX starts below every X >= X0 reach 1 within
(523/50) log n ordinary steps. Formalized as L715; unrefereed; partial.

[[problems/collatz/collatz_conjecture/claims/2026_09_06_mazur|2026_09_06_mazur]]: Mazur's Theorem 1.1 (ProofAtlas, manuscript 1.0) that each positive target
not divisible by 3 has at least c_a X ordinary-map predecessors below every
large X, so the starts not reaching 1, if any, have positive lower density.
Unrefereed, unbuilt here; partial.

[[problems/collatz/collatz_conjecture/claims/2026_09_15_al_jammas_kolpakov_luo|2026_09_15_al_jammas_kolpakov_luo]]: Theorem 1.1 and Corollary 1.2 of al-Jammas, Kolpakov and Luo (HAL,
version 1; SSRN): the N whose Collatz orbit stays above 2M have upper
natural density at most C_A (log M)^(-A) + C_A M^(-c') for every A > 0, so
orbmin(N) < f(N) on a set of natural density one for every f tending to
infinity; no time bound. Unrefereed; partial.

[[problems/collatz/collatz_conjecture/claims/2026_09_21_shaik|2026_09_21_shaik]]: Shaik's Theorems I.1 and I.2 (Zenodo 1.0.0; Hexagon revised draft): for
every c > 3/log(4/3) the starts reaching 1 within c log x ordinary steps
have lower natural density at least one computable c_* > 0, and each target
not divisible by 3 has an effective constant. Unrefereed, unbuilt here;
partial.

[[problems/collatz/collatz_conjecture/claims/2026_09_27_nashida|2026_09_27_nashida]]: Nashida's Theorem 1.1 (Zenodo, revision r8) that for all N0 >= 1 and X >= 0
at most K N0^(-c') X starts N <= X have an ordinary orbit staying above N0,
c' = c_B/(160 ln 2) about 3.5e-6, K ineffective; so natural density one fall
below every f tending to infinity. Unrefereed, unbuilt here; partial.

[[problems/collatz/collatz_conjecture/claims/2026_09_28_el_jaouhari|2026_09_28_el_jaouhari]]: El Jaouhari's Theorem A (Zenodo, version 1) that pi_a(x) >= c_a x for every
real x >= |a| and every integer a not divisible by 3, the Applegate–Lagarias
Conjecture A: Mazur's predecessor density for positive targets, a new 3x - 1
analogue for negative ones. Unrefereed, unbuilt here; partial.

[[problems/collatz/collatz_conjecture/claims/2026_10_14_lau|2026_10_14_lau]]: Lau's Corollary 1.2 and Theorem 1.3 (Hexagon, version 2): for every N at
least floor(N/D_A) odd n < N, D_A = 2^(2^(2^163)), reach 1 within
floor(10.46 log n) ordinary steps, and each target t not divisible by 3 has
the effective constant t^(-25/11)/D_A. Unrefereed; built here once,
outside the corpus's Lean tree; partial.

***

Each page records one claimant's result about
[[problems/collatz/collatz_conjecture/_index|the Collatz conjecture]], its postings, its scope and the acceptance
evidence it rests on; the problem page's standing is derived from these pages.
