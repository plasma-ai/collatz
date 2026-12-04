---
name: allikvere_2026_almost_bounded_natural_density/theorem_1_3
title: 'Theorem 1.3: a timed fixed-target rate'
desc: |
  Version 2: there are absolute C_K, C_0 such that, with the Syracuse clock
  K(N) = ln N/ln(4/3) + C_K (ln(N+2))^0.8, for all x >= 2 and N_0 >= 2 at
  most C_0((log N_0)^(-1/29) + x^(-1/2000)) x odd N <= x have no k <= K(N)
  with Syr^k(N) <= N_0. It gives Mazur's Theorem 1.2 for d <= 1/29 only;
  the constants are not computed.
tags: []
sources:
- Jaan Allikvere, Almost all Collatz orbits attain almost bounded values in
  natural density, Zenodo preprint, version 2 (July 22, 2026), Theorem 1.3,
  Remark 6.7 and Section 8.
created: 2026-11-25T08:35:25Z
updated: 2026-12-04T02:17:36Z
---

# Theorem 1.3: a timed fixed-target rate

[[allikvere_2026_almost_bounded_natural_density/_index|Source digest]]

***

## Statement

For odd N, Syr(N) = (3N + 1)/2^{ν_2(3N+1)} is the Syracuse map, and log and
ln are natural (version 2, pages 3–4). There are absolute constants C_K and
C_0 such that, with the clock

    K(N) = ln N/ln(4/3) + C_K (ln(N + 2))^{0.8},

for all real x ≥ 2 and all integers N_0 ≥ 2,

    (1/x) #{N ≤ x : N odd, there is no k ≤ K(N) with Syr^k(N) ≤ N_0}
        ≤ C_0 ((log N_0)^{−1/29} + x^{−1/2000})    (1)

(Theorem 1.3, page 2 of version 2, which calls it the quantitative, timed
fixed-target version). An odd N counts in (1) when its Syracuse orbit takes
no value at most N_0 within K(N) steps, even if it does later. The clock
counts Syracuse steps and depends on neither N_0 nor x; its leading term
ln N/ln(4/3), about 3.48 ln N, is the drift rate of the map (page 2), and
an odd N ≤ N_0 is its own witness at k = 0 (page 25). The exponent 1/29
comes from Remark 6.7 (page 22), which states that, through the
irrationality measure μ = 8.616 of log_2 3, every exponent
c < 1/(2(μ + 1)) is admissible in the underlying estimate (D.2), and that
the value c = 1/(3(μ + 1)) set in display (24), which exceeds 1/29, carries
through the iteration of Section 7 to (25); version 1 sets the same value in
(24) (page 21) but leaves the exponent of (D.2) unspecified (Remark 8.1,
page 23).

## Scope

The bound is stated at every finite x, uniformly in N_0, with absolute
constants that Section 8 calls effective but does not compute (page 24), so
it gives no numerical estimate at a named N_0. The term x^{−1/2000} adds
nothing in the end: the count in (1) is zero unless x > N_0 (page 25), and
for x > N_0, x^{−1/2000} < N_0^{−1/2000}, which is at most an absolute
constant times (log N_0)^{−1/29}; so (1) gives the bound C (log N_0)^{−1/29}
for all x ≥ 2, with C absolute.

[[mazur_2026_natural_density_log_time/theorem_1_2|Mazur's Theorem 1.2]]
bounds, for each 0 < d < 5/143, the odd N ≤ ⌊x⌋ with no m ≤ C_Syr log N such
that Syr^m(N) ≤ N_0 by C_d (log N_0)^{−d} x, where
C_Syr = 501501/(5000 log 2) < 145. Since K(N) ≤ C_Syr ln N for all large N,
that event lies inside the event of (1) apart from finitely many N, and
their number divided by x is also at most a constant times
(log N_0)^{−1/29} when x > N_0; so (1) gives Mazur's bound for every
d ≤ 1/29. It does not give it for 1/29 < d < 5/143, and Mazur's theorem,
which bounds only the smaller event of its longer clock, does not give (1).

[[al_jammas_kolpakov_luo_2026_ternary_residue_mixing/theorem_1_1|Al-Jammas,
Kolpakov and Luo's Theorem 1.1]], through its odd form, their Theorem 8.1,
bounds the upper density among the odd integers of the odd u whose Syracuse
orbit never comes down to 2M, an event inside that of (1) at N_0 = 2M, by
C_A (log M)^{−A} + C_A M^{−c′} for every A > 0. On that untimed event their
rate is the stronger, and (1) gives it only for A ≤ 1/29; (1) is stated at
each finite x and with a clock, which theirs does not give.
[[nashida_2026_fixed_barrier_power_saving/theorem_1_1|Nashida's Theorem
1.1]] bounds the N ≤ X whose ordinary orbit stays above N_0 by
K N_0^{−c'} X; its odd members lie inside the event of (1), since
Col_min(N) = Syr_min(N) for odd N, and its rate is a power of N_0, but it
has no clock. In both cases neither statement implies the other.
[[shaik_2026_polylogarithmic_descent_natural_density/corollary_1_2|Shaik's
Corollary 1.2]] counts the exceptions to a target (log n)^A that grows with
n, a different event, as Shaik's paper notes when it cites this theorem
(page 3 of its Hexagon copy).

## Proof and read status

Section 8 (version 2, pages 24–26) reruns the iteration of Section 7 with
timed target sets, the odd values that have a witness within a stated time
budget (page 24). Its only new probabilistic
input is the two-sided passage-time estimate of Section 6.1, which holds
outside an event of probability O((log z)^{−10}). Proposition 8.1 (page 24)
is the timed step from scale z to z^α, and the proof of Theorem 1.3
(pages 25–26) runs it along the ladder of Section 7, giving probability at
least 1 − O((log N_0)^{−c}) on the top window with a witness k ≤ K(N), and
passes to [1, x] at the cost O(x^{−1/2000}); c exceeds 1/29 by Remark 6.7.
These steps were read on the page images and are not verified here; the
estimates of Sections 3–6, Section 6.1 among them, were not read for this
page; the independent reading below went through them. Claims checked
against the print.

An independent reading of 2026-12-01, recorded on the
[[allikvere_2026_almost_bounded_natural_density/_index|source digest]] under
"Checks on record", went through Sections 2 to 6 and 8 line by line and found
no defect in the paper's own argument. The results the proof imports from
Tao's paper and from Rhin were not opened.

## Corpus use

[[../wiki/theory/g2_divergence/L13525_finite_horizon_converse/_index|L13525
uses the theorem as stated]], for the converse of a finite-horizon criterion:
it needs only that the bound tends to 0 as N_0 grows, not the exponent. An
odd start that never reaches 1
lies in the event of (1) for every N_0 up to which all starts are known to
reach 1, but C_0 is not computed, so no numerical bound on such starts
follows.
