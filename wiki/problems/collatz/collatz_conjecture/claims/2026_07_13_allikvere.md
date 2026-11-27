---
name: problems/collatz/collatz_conjecture/claims/2026_07_13_allikvere
title: Allikvere, natural density one of orbits fall below any divergent threshold, with a clock in version 2
desc: |
  Allikvere's Theorem 1.2 (Zenodo, version 1) that for every f tending to
  infinity Col_min(N) < f(N) on a set of natural density one; version 2 adds
  Corollary 1.4, a witness within fewer than 12 ln N ordinary steps for large
  N, and Theorem 1.3, a timed fixed-target rate
  O((log N_0)^(-1/29) + x^(-1/2000)). Unrefereed; partial.
authors:
- Jaan Allikvere
status: claimed
claim: proved
scope: partial
published: 2026-07-13
submitted: null
links:
- url: https://doi.org/10.5281/zenodo.21340151
  kind: preprint
  date: 2026-07-13
- url: https://doi.org/10.5281/zenodo.21499244
  kind: preprint
  date: 2026-07-22
created: 2026-11-25T08:35:25Z
updated: 2026-11-25T09:54:01Z
---

***

**Claim.** For the ordinary map Col = C, Col(N) = 3N + 1 for odd N and N/2
for even N on the positive integers, let Col_min(N) = inf_{n≥0} Col^n(N),
the start included, and for odd N let Syr(N) = (3N + 1)/2^{ν_2(3N+1)} be
the Syracuse map (p. 1 and Section 2 of both versions); log and ln are
natural (version 2, pp. 3–4). Allikvere states (Theorem 1.2, p. 1 of
versions 1 and 2) that for every f from the positive integers to the reals
with f(N) → +∞, (1/x) #{N ≤ x : Col_min(N) < f(N)} → 1. Version 2 adds two
statements (p. 2). Theorem 1.3: there are absolute constants C_K and C_0
such that, with the clock K(N) = ln N/ln(4/3) + C_K (ln(N + 2))^{0.8}, for
all real x ≥ 2 and integers N_0 ≥ 2

(1/x) #{N ≤ x : N odd, no k ≤ K(N) with Syr^k(N) ≤ N_0}
≤ C_0 ((log N_0)^{−1/29} + x^{−1/2000}).

Corollary 1.4: for every such f, almost all N in natural density have some
m ≤ (3/ln(4/3) + 1/ln 2) ln N + O((ln N)^{0.8}), below 12 ln N for large N,
with Col^m(N) < f(N), and almost all odd N have some k ≤ K(N) with
Syr^k(N) < f(N); the clocks do not depend on f.
[[../library/allikvere_2026_almost_bounded_natural_density/theorem_1_2|The
Theorem 1.2 page records the statement and its scope]],
[[../library/allikvere_2026_almost_bounded_natural_density/theorem_1_3|the
Theorem 1.3 page the rate, its clock and its exponent]], and
[[../library/allikvere_2026_almost_bounded_natural_density/corollary_1_4|the
Corollary 1.4 page the two clocks]].

**Covers.** Natural density one of starts whose orbit falls below any threshold
tending to infinity, in version 1 with no time bound and in version 2 within
fewer than 12 ln N ordinary steps for large N, with a timed rate at a fixed
threshold. Against
[[problems/collatz/collatz_conjecture/claims/2019_09_08_tao|Tao's claim page]],
Theorem 1.2 is stronger: the class of f is the same, and natural density one
implies logarithmic density one. The paper cites none of the other
natural-density preprints (version 2, p. 29); the comparisons below are the
corpus's, made between the statements as printed. Against
[[problems/collatz/collatz_conjecture/claims/2026_07_21_mazur|Mazur's
natural-density claim page]], dated by its version 2 of July 21, 2026, Mazur's
Theorem 1.1 (ii) implies Theorem 1.2, which has no clock, while Corollary 1.4
implies Mazur's Theorem 1.1: its clocks, about 3.48 ln N Syracuse and 11.87 ln N
ordinary steps, fall below C_Syr log N < 145 log N and C_Coll log N < 436 log N
for all large N, and Mazur's longer clocks do not give them. Theorem 1.3 gives
Mazur's Theorem 1.2, the bound C_d (log N_0)^{−d} for the event of the clock
C_Syr log N, for every d ≤ 1/29, since its own clock is shorter for all large N,
and the finitely many smaller N and its term x^{−1/2000} each add at most a
constant times (log N_0)^{−1/29} wherever the count is not zero; it does not
give it for 1/29 < d < 5/143, and Mazur's Theorem 1.2 does not give Theorem 1.3.
Against
[[problems/collatz/collatz_conjecture/claims/2026_09_15_al_jammas_kolpakov_luo|the
al-Jammas–Kolpakov–Luo claim page]], their Corollary 1.2 states the conclusion
of Theorem 1.2 for positive f, and each implies the other, since a real f
tending to infinity is positive from some point on; their Theorem 1.1 bounds the
untimed event at N_0 = 2M faster than every power of 1/log N_0, for the upper
density. Against
[[problems/collatz/collatz_conjecture/claims/2026_09_27_nashida|Nashida's claim
page]], Corollary 1.2 (ii) states the same conclusion, and Theorem 1.1 bounds
the untimed event by a power of N_0 at every X. Theorem 1.3 bounds, among odd
starts only, a timed event that contains the odd starts of both untimed events,
at the slower rate (log N_0)^{−1/29}, so neither of those two theorems implies
Theorem 1.3, and Theorem 1.3 implies neither. Against
[[problems/collatz/collatz_conjecture/claims/2026_08_14_shaik|Shaik's
polylogarithmic-descent claim page]], whose paper cites version 2 (p. 3 of its
Hexagon copy), Shaik's theorem reaches only the thresholds f with
f(n)/(log n)^{A_FP} → ∞, A_FP ≈ 9.9911, but within a two-sided ordinary time
near (3/log(4/3)) log n ≈ 10.43 log n, shorter than the clock of Corollary 1.4,
at a value shared with the shortcut orbit and under a height bound; Corollary
1.4 reaches every threshold, and neither implies the other. Descent below a
growing threshold is not convergence to 1: the statements settle no single
orbit, and [[problems/collatz/collatz_conjecture/_index|the Collatz conjecture
problem]] stays open.

**Depends on.** Nothing in this wiki; the result is the paper's own theorem.
The proof follows the architecture of Tao's paper and cites many of its
estimates by number; no corpus claim adapts it.

**Dating.** The page is dated by version 1 on Zenodo,
doi:10.5281/zenodo.21340151, published July 13, 2026 by its record, which states
Theorem 1.2 (p. 1); its proof of Theorem 1.2 already states a bound
O((log N_0)^{−c}) + O(x^{−0.0009}) on the untimed fixed-target exceptions,
with an unspecified c > 0, in an unnumbered display (p. 22). Version 2,
doi:10.5281/zenodo.21499244, published July 22, 2026, adds Theorem 1.3,
Corollary 1.4, Remark 6.7, which makes the exponent explicit, and Section 8; its
Note added (p. 27) says that version 1 contained Theorem 1.2 and the untimed
argument of Sections 6–7, that after submission the author learned of
independent concurrent work on the natural-density upgrade, which it does not
name, and that the refinements of version 2 were derived independently within
the framework of version 1. The two are the only versions under the concept DOI
10.5281/zenodo.21340150 (records read 2026-11-25).

**Acceptance.** None recorded, so the claim stands as claimed. The paper is an
unrefereed preprint: neither Zenodo record lists a journal, a community, a
review or a related work, and nothing in the paper or on the records indicates
that anyone other than the author has checked the proofs. Both versions disclose
that the author used Cursor with large language models for mathematical
drafting, language editing, LaTeX formatting, checking the citations to Tao's
paper and writing the numerical scripts, and that the author reviewed and
approved the content (version 1, p. 25; version 2, p. 29). The paper describes
no formal proof, so the page lists no `formalization` link. Each record holds an
archive of Python scripts that, by the paper's account, reproduce the numerical
sanity checks of Appendix A, which it says are not part of the proofs; the
archive was not opened or run here.

**Read depth.** The card records claims checked, on the page images, for
Theorem 1.2 with the definitions of Col and Col_min (p. 1 of both versions)
and its proof in Section 7 of version 1 (pp. 22–23), and for Theorem 1.3 and
Corollary 1.4 (p. 2 of version 2) with the conventions of Section 2
(pp. 3–4), Remark 6.7 (p. 22), Section 8 (pp. 24–26) and the Note added
(p. 27). Section 7 of version 2 was followed in the text layer only, and
Sections 3–6, which carry the Fourier, mixing, equidistribution and
first-passage estimates, were not read. No proof is verified here. This
page claims Theorem 1.2 as printed in both versions and Theorem 1.3 and
Corollary 1.4 as printed in version 2, and nothing about their proofs.
