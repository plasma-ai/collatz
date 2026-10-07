---
name: mazur_2026_natural_density_log_time/theorem_1_2
title: "Theorem 1.2: quantitative fixed-target theorem"
desc: |
  For every d with 0 < d < 5/143 there is C_d >= 0 such that for all integers
  N_0 >= 2 and real x >= 2, the odd N <= floor(x) with no Syracuse iterate at
  most N_0 within C_Syr log N steps number at most C_d (log N_0)^(-d) x; the
  paper displays d_0 = 6993/200000. Claims checked; proof not verified; the
  prefactor C_d is existential, and the public Lean package fixes d = d_0.
tags: []
sources: []
created: 2026-09-09T23:13:06Z
updated: 2026-10-07T19:37:16Z
---

# Theorem 1.2: quantitative fixed-target theorem

[[mazur_2026_natural_density_log_time/_index|Source digest]]

***

## Statement

Conventions as on the
[[mazur_2026_natural_density_log_time/_index|source digest]]: Syr is
the odd-to-odd Syracuse map (3n + 1)/2^{ν_2(3n+1)}, log is natural,
C_Syr = 501501/(5000 log 2) from display (3), and the count below is the
inclusive real-endpoint count through ⌊x⌋ with a positive odd guard (page 4).

**Theorem 1.2** (Quantitative fixed-target theorem; page 3). Let d be a real
exponent in the open range

    0 < d < 5/143.

Then some constant C_d ≥ 0 bounds, for every integer target N_0 ≥ 2 and
every real endpoint x ≥ 2, the proportion of odd N up to ⌊x⌋ whose timed
Syracuse orbit never comes down to N_0:

    (1/x) #{N ∈ N : 1 ≤ N ≤ ⌊x⌋, N odd,
            ∄ m ∈ N : m ≤ C_Syr log N and Syr^m(N) ≤ N_0}
        ≤ C_d (log N_0)^{-d}.    (4)

The exponent d is the one of the underlying first-passage transport bound,
and the paper names one admissible value,

    d_0 = 6993/200000 = 0.034965,    5/143 − d_0 = 1/28600000 > 0.    (5)

The paper's remarks (page 3): the proof leaves the density prefactors
existential, as the transport theorem leaves its sufficiently-large
threshold, while d_0, the auxiliary no-hit exponent 1/32000 and both clocks
in (3) are explicit; the exponent 1/32000 governs a separate, polynomial
no-hit error outside the headline logarithmic rate; and the bad event in (4)
is that the timed orbit takes no value ≤ N_0, that is, its timed minimum
stays strictly above N_0. Section 3.6 (page 11) and
Appendix D (page 24) explain the cap: the band-local analysis needs d < 1/20
and d < 1/(2κ) for the phase exponent κ of
[[mazur_2026_natural_density_log_time/proposition_3_2|Proposition 3.2]];
at κ = 143/10 the second guard is 5/143 < 1/20 and is binding, so the
guards reduce to 0 < d < 5/143, which Appendix D calls the complete origin of
the open cap, and 0.034965 is below the cap, not another notation for it.

## Proof and use

**Read status: claims checked; proof not verified.** The statement, display
(5) and the remarks were read clause by clause on the page image of page 3;
the origin of the cap was followed in the text layer of pages 11 and 24. The
proof (Section 4, pages 12–14, followed in the text layer) splices
[[mazur_2026_natural_density_log_time/theorem_3_1|Theorem 3.1]] at a
single top block: with r = 1000/1001, Q = X^{r²} and y = X^r, the timed bad
probability on the odd top block B_y is bounded by three contributions
(scheduled failure of the uniform source to reach Q by the time
n_0(⌊Q⌋) = ⌊log_2 ⌊Q⌋/10⌋, the passage-law error of Theorem 3.1, and failure
of a logarithmically weighted source to reach N_0 during Tao's Section 3
trace), the accumulated clock n_0(⌊Q⌋) + T ≤ (1002/(10 log 2)) log X is
converted to the pointwise C_Syr log N on the top block through
log X ≤ (1001/1000) log N, the rounding estimate #B_y ≤ 2X supplies the outer
factor 2, and the cases X ≤ N_0 (bad count zero) and the finitely many small
targets (ratio at most 2) remove any sufficiently-large clause from the
statement. None of this is verified here.

Use and cautions. The rate is in the target N_0, not in the counting endpoint
x: the bound is uniform in x ≥ 2 and decays only like a negative power of
log N_0, with an existential prefactor, so it yields no finite-range estimate
for a specified N_0 (page 17). The exponent is capped by the Diophantine
input; the paper says a stronger phase input with a certified finite handoff
would improve d without changing the density or time arguments (page 17).
This is the statement whose formal counterpart carries the specialization:
the public package fixes d = 6993/200000 in
`ND31LogTimeBounds (6993 / 200000 : ℝ) ndSyracuseLogTimeConstant` and in the
transport conjunct, while the all-d theorem `ndRhinLogTimeRate_sameD` lives
in the tree outside the publisher's recorded artifacts; see the
[[mazur_2026_natural_density_log_time/formalization|formalization page]].
No corpus page consumes this theorem.
