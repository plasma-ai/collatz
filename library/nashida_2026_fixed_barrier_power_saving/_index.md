---
name: nashida_2026_fixed_barrier_power_saving
title: 'Nashida (2026): a power-saving bound, uniform in the endpoint, for Collatz orbits above a fixed barrier'
desc: |
  Zenodo preprint, revision r8 of September 27, 2026: for all N0 >= 1 and
  X >= 0 at most K N0^(-c') X starts N <= X have an ordinary-map orbit that
  stays above N0, with c' = c_B/(160 ln 2), about 3.5e-6, explicit and K
  ineffective; as a corollary, natural density one below every f tending to
  infinity.
  Lean development on v4.30.0-rc2, not built here. Statements checked against
  the print; proof not verified here.
tags: []
sources:
- Hiroyuki Nashida, A power-saving bound, uniform in the endpoint, for Collatz
  orbits that stay above a fixed barrier, preprint, revision r8, September 27,
  2026, Zenodo, doi:10.5281/zenodo.22986671, 12 pages.
license: CC-BY-4.0
created: 2026-11-25T05:12:37Z
updated: 2026-11-25T14:39:13Z
---

# Nashida (2026): a power-saving bound, uniform in the endpoint, for Collatz orbits above a fixed barrier

[[_index|..]]

[[nashida_2026_fixed_barrier_power_saving/corollary_1_2|corollary_1_2]]: From Theorem 1.1: the upper density of the starts whose ordinary orbit
stays above N0 is at most K N0^(-c'); for every f tending to infinity the
N with Col_min(N) < f(N) have natural density one; and at most
2^(c') K X^(1 - θc') starts up to X stay above X^θ.

[[nashida_2026_fixed_barrier_power_saving/formalization|formalization]]: The repository's statements of Theorem 1.1 and Corollary 1.2, read at tag
r8, the two imported formalizations, the Lean v4.30.0-rc2 pin, which lies
in the range of the kernel defect disclosed on 2026-08-02, and the author's
reported checks; the corpus has not built, replayed or adapted it.

[[nashida_2026_fixed_barrier_power_saving/theorem_1_1|theorem_1_1]]: There is K > 0 such that for all integers N0 >= 1 and X >= 0 at most
K N0^(-c') X of the N in [1, X] have an ordinary-map orbit staying above N0,
with c' = c_B/(160 ln 2), about 3.506e-6, explicit and K ineffective.

***

## Source and access

Hiroyuki Nashida, *A power-saving bound, uniform in the endpoint, for Collatz
orbits that stay above a fixed barrier*, preprint, revision r8, 12 pages; its
first page prints "Date: September 27, 2026; revision r8." The edition read is
the PDF that the Zenodo record https://doi.org/10.5281/zenodo.22986671 serves,
`collatz-fixed-barrier-power-saving-r8.pdf`, at
https://zenodo.org/api/records/22986671/files/collatz-fixed-barrier-power-saving-r8.pdf/content.
The record, read 2026-11-25, gives the publication date 2026-09-27 and a
metadata update of 2026-09-29, is the only version under the concept DOI
10.5281/zenodo.22986670, and names the Creative Commons Attribution 4.0
license (`cc-by-4.0`), the term recorded here; the PDF prints no terms. File
pages 1–12 carry printed pages 1–12; every page number on this card and its
result pages is both.

The Lean 4 development is the repository
https://github.com/harappa/collatz-fixed-barrier-power-saving, under the
Apache License 2.0, whose only commit, of September 27, 2026, is tagged r8;
[[nashida_2026_fixed_barrier_power_saving/formalization|the formalization
page]] records what was read there.

No file of this source is held. The CC BY 4.0 license that the Zenodo
record states is open, but no file is held, and the card cites the edition
it names above.

Standing: an unrefereed preprint. Its first page discloses that generative
AI (Anthropic's Claude models) contributed substantially to the mathematical
exploration, the proofs, all of the project's Lean code and the text, and
the paper states that no independent human mathematician has reviewed the
proofs (page 11).

## Digest and reading status

**Read status: claims checked.** Read clause by clause against the PDF's
page images: the definitions of Col_min and E(X, N_0) (page 1), Theorem 1.1,
Corollary 1.2 and Remark 1.3 (page 2), the notation table and Theorem A
(page 3), Theorems B and C (page 4), and the Lean statements and checks of
Section 8 (page 10). The proofs of Sections 4–6, the constants of Section 7
and the rest of Sections 8–9 (pages 4–12) were read in the text layer. The
Lean statements were compared with the repository at tag r8. No proof was
checked and no Lean was built or run here.

**Results.**

- [[nashida_2026_fixed_barrier_power_saving/theorem_1_1|Theorem 1.1]]
  (page 2): there is K > 0 with E(X, N_0) ≤ K N_0^{−c'} X for all integers
  N_0 ≥ 1 and X ≥ 0, where E(X, N_0) counts the starts up to X whose
  ordinary-map orbit stays above N_0 and c' = c_B/(160 ln 2).
- [[nashida_2026_fixed_barrier_power_saving/corollary_1_2|Corollary 1.2]]
  (page 2): the upper density bound K N_0^{−c'}, natural density one of
  starts below any f tending to infinity, and a power saving for the
  barrier X^θ.

**Architecture.** Three inputs are combined (pages 2–4). Theorem A, a
fixed-barrier count: there are absolute constants C > 0 and L_0 such that
for all integers L_0 ≤ L ≤ M the n in [2^M, 2^{M+1}) whose shortcut-map
orbit stays above 2^L number at most C 2^M (M + 1)(L + 1) e^{−c_B L}.
The author assembles it in Section 4 from declarations of Shaik's Lean
formalization of
[[shaik_2026_polylogarithmic_descent_natural_density/_index|Shaik's
polylogarithmic-descent paper]], cited as version 4.0.0, as the
fixed-barrier counterpart of the machinery behind that manuscript's Theorem
5.3, and states that it is a theorem of neither the manuscript nor Shaik's
repository. Theorem B is
Tao's one-step recursion in natural density: with α = 1.001, the
1/N-weighted proportion of odd starts in [y, y^α] whose orbit stays above
N_0 grows by at most 960084 (log x)^{−1/40} from y = x^α to y = x^{α²}, for
every real x beyond a threshold X_s and uniformly in N_0.
Theorem C converts those logarithmic windows back to counts. Both are
derived in the author's files from lemmas of Mazur's natural-density
formalization, used unchanged, whose phase-gap input is, by the paper's
account, a weakened Rhin bound proved inside Lean. The factor M + 1 confines
Theorem A to scales up to log x ≈ e^{c_B L/2}, L = ⌊log_2 N_0⌋, beyond
which Theorem B takes over; since that base scale is exponential in L, the
accumulated error of Theorem B, a power of log x, becomes a power of N_0,
and absorbing the factor L + 1 halves the exponent to c' = c_B/(160 ln 2)
(Section 6, pages 6–8).

**Limits.** K is not computed: it depends on thresholds from statements
made for all sufficiently large arguments in both imported
formalizations (Section 7.2, page 8), so the theorem gives no bound for a
named N_0, and N_0^{−c'} reaches 1/2 only near N_0 ≈ 10^{85858} (Remark
1.3). Section 7.1 sketches, without formalizing, every exponent
c' < c_B d_0/((1 + d_0) ln 2) with d_0 = 5/143, up to about 1.9 · 10^{−5},
and argues that the factor M + 1 cannot be removed within the
fixed-barrier framework (Remark 4.8). The theorem says nothing about any
single orbit and gives no positive density of starts reaching 1.

**Bearing on the corpus.** Prospective only; no corpus page consumes the
paper. [[mazur_2026_natural_density_log_time/theorem_1_2|Mazur's Theorem
1.2]] bounds, among odd starts only, the timed set of starts with no
Syracuse iterate at most N_0 within C_Syr log N steps, which contains the
odd starts that Theorem 1.1 counts, by C_d (log N_0)^{−d} x, d < 5/143;
Theorem 1.1 bounds the starts, odd or even, whose orbits stay above N_0,
with no clock, by a power of N_0, so neither contains the other.
[[allikvere_2026_almost_bounded_natural_density/theorem_1_3|Allikvere's
Theorem 1.3]] bounds a timed set of the same kind, with the shorter
Syracuse clock ln N/ln(4/3) + C_K (ln(N + 2))^{0.8}, by
C_0((log N_0)^{−1/29} + x^{−1/2000}) x, and the same holds.
[[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/theorem_1_1|Al-Jammas,
Kolpakov and Luo's Theorem 1.1]] bounds the upper density of the set that
Theorem 1.1 here counts,
at N_0 = 2M, by C_A (log M)^{−A} + C_A M^{−c′} for every A > 0 and all large
M, with c′ > 0 an absolute constant of that paper; as statements, Theorem 1.1
here implies that bound, with C_A = K and that paper's c′ equal to the c'
here, and the paper compares the two (Section 9.1, page 11). The Mazur
development
the paper imports is the checked-source distribution that
[[mazur_2026_natural_density_log_time/formalization|that card's
formalization page]] reads, at the same source commit.
[[tao_2019_almost_all_orbits/theorem_1_3|Tao's Theorem 1.3]] gives the
density-one conclusion of Corollary 1.2 (ii) in logarithmic density.
[[../wiki/problems/collatz/collatz_conjecture/claims/2026_09_27_nashida|The
claim page on the Collatz conjecture]] records the result as an unrefereed
partial claim.
