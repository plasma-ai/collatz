---
name: problems/collatz/collatz_conjecture/claims/2026_09_15_al_jammas_kolpakov_luo
title: Al-Jammas, Kolpakov and Luo, natural density one of orbits fall below any divergent threshold
desc: |
  Theorem 1.1 and Corollary 1.2 of al-Jammas, Kolpakov and Luo (HAL,
  version 1; SSRN): the N whose Collatz orbit stays above 2M have upper
  natural density at most C_A (log M)^(-A) + C_A M^(-c') for every A > 0, so
  orbmin(N) < f(N) on a set of natural density one for every f tending to
  infinity; no time bound. Unrefereed; partial.
authors:
- Humam al-Jammas
- Alexander Kolpakov
- Luo Yi Den
status: claimed
claim: proved
scope: partial
published: 2026-09-15
submitted: null
links:
- url: https://doi.org/10.2139/ssrn.7434138
  kind: preprint
  date: 2026-09-15
- url: https://hal.science/hal-05716421v1
  kind: preprint
  date: 2026-09-17
created: 2026-11-25T05:15:13Z
updated: 2026-11-25T09:17:17Z
---

***

**Claim.** For the ordinary map Col = C, Col(N) = 3N + 1 for odd N and N/2
for even N, let orbmin(N) = min_{j≥0} Col^j(N), the start included, and let
d̄(E) = limsup_{X→∞} #(E ∩ [1, X])/X be the upper natural density of a set E
of positive integers (p. 2 of the HAL version); log is natural. Al-Jammas,
Kolpakov and Luo state (Theorem 1.1, p. 2) that there is an absolute
constant c′ > 0 such that for every A > 0 there is C_A < ∞ with

d̄{N : orbmin(N) > 2M} ≤ C_A (log M)^{−A} + C_A M^{−c′}

for all sufficiently large M. The threshold is 2M, twice M, not a power of
2. Corollary 1.2 (p. 3) draws the qualitative form: for every
f : ℕ → (0, ∞) with f(N) → ∞, the set {N : orbmin(N) < f(N)} has natural
density one, and so logarithmic density one. The proof runs through
Theorem 8.1 (p. 32), the same bound among odd integers for the odd u whose
Syracuse orbit, Syr(u) = (3u + 1)/2^{ν_2(3u+1)}, never comes down to 2M, and
passes to all integers through the odd part (p. 33). No time bound is
stated: the paper's block construction proves descent at one of its
selected block endpoints and, by its own remark, neither identifies the
first crossing of a level nor estimates its time (p. 4).
[[../library/al_jammas_kolpakov_luo_2026_ternary_residue_mixing/theorem_1_1|The
Theorem 1.1 page records the statement, its threshold and its rate]], and
[[../library/al_jammas_kolpakov_luo_2026_ternary_residue_mixing/corollary_1_2|the
Corollary 1.2 page the arbitrary-threshold form]].

**Covers.** Natural density one of starts whose orbit falls below any threshold
tending to infinity, with a rate for a fixed threshold N_0 = 2M: the exceptional
upper density is O_A((log N_0)^{−A}) for every A > 0, faster than every power of
1/log N_0. Against
[[problems/collatz/collatz_conjecture/claims/2019_09_08_tao|Tao's claim page]],
Corollary 1.2 is stronger: natural density one implies logarithmic density one,
and the restriction to positive f costs nothing, since a divergent f is positive
from some point on and finitely many starts do not change a density; neither
theorem bounds the time to descend. Against
[[problems/collatz/collatz_conjecture/claims/2026_07_21_mazur|Mazur's
natural-density claim page]], Corollary 1.2 is weaker, since Mazur's
Theorem 1.1 (ii) gives the same conclusion within C_Coll log N < 436 log N
ordinary steps; but the rate here is stronger on its event. Mazur's Theorem 1.2
bounds the odd N ≤ x whose Syracuse orbit takes no value at most N_0 within
C_Syr log N steps by C_d (log N_0)^{−d} x, for each 0 < d < 5/143 and every
x ≥ 2; that event contains the never-reaching event of Theorem 8.1 at N_0 = 2M,
on which the bound here decays faster. Mazur's holds at each finite x and with a
clock, this one only for the upper density and without a clock, so the two are
incomparable. The later
[[problems/collatz/collatz_conjecture/claims/2026_09_27_nashida|Nashida claim
page]] bounds the same set, {N : orbmin(N) > N_0}, by K N_0^{−c'} X for every
N_0 ≥ 1 and X ≥ 0, with an absolute c' > 0; as statements, that theorem implies
Theorem 1.1 here at N_0 = 2M, with C_A = K and c′ equal to its c'. The constants
c′, C_A and the range of M are existential, so the theorem gives no finite-range
estimate. The same qualitative conclusion was posted earlier, as Theorem 1.2 of
[[problems/collatz/collatz_conjecture/claims/2026_07_13_allikvere|Allikvere's
Zenodo preprint]] of July 13, 2026 and by Mazur on July 21, 2026; the paper
cites neither. Allikvere's version 2 of July 22, 2026 adds a clock, fewer than
12 ln N ordinary steps for large N (its Corollary 1.4, which therefore implies
Corollary 1.2 here), and a timed fixed-target bound
C_0((log N_0)^{−1/29} + x^{−1/2000}) (its Theorem 1.3), whose event contains
that of Theorem 8.1 here at N_0 = 2M; as with Mazur's Theorem 1.2, the bound
here is the stronger on the untimed event, Allikvere's holds at each finite x
and with a clock, and neither implies the other. This paper's references are
Everett, Lagarias–Weiss, Tao and Terras, and it cites no irrationality measure
of log_2 3, the Diophantine input of Mazur's proof. Descent below a growing
threshold is not convergence to 1: the statement settles no single orbit, and
[[problems/collatz/collatz_conjecture/_index|the Collatz conjecture problem]]
stays open.

**Depends on.** Nothing in this wiki; the result is the paper's own theorem,
and no corpus claim adapts it.

**Dating.** The page is dated by the SSRN posting, doi:10.2139/ssrn.7434138,
whose Crossref record was created on September 15, 2026 (read 2026-11-25);
the SSRN page itself could not be read. The HAL deposit hal-05716421,
version 1, printed "August 2026", was submitted on August 13, 2026 and made
public on September 17, 2026, by the HAL record read 2026-11-25.

**Acceptance.** None recorded, so the claim stands as claimed. The paper is
an unrefereed preprint. Its Section 9 (pp. 33–34) describes a companion Lean
development that takes the paper's analytic and arithmetic estimates, the
branching construction of Section 7 and the link between the ordinary and
Syracuse orbits as assumptions and checks the deductions from them to the
density conclusion; by the paper's own account it is not an unconditional
Lean proof of Theorem 1.1. The paper prints no address for the development,
the corpus did not locate it, and its Lean toolchain is not known here, so
the page lists no `formalization` link and no formalized evidence.

**Read depth.** The card records claims checked, on the page images of the
HAL file, for the definitions, Theorem 1.1 and Corollary 1.2 with its proof
and the outline of the proof (pp. 1–4), and for Theorem 8.1, the proof of
Theorem 1.1 and Section 9 (pp. 32–34). The statements behind them,
Theorems 4.11, 5.2, 6.2 and 7.4 among them, were read in the text layer for
the architecture only, and the proofs of Sections 3–7 were not read. No proof
is verified here. This page claims Theorem 1.1 and Corollary 1.2 as printed
in the HAL version and nothing about their proofs or the Lean development.
