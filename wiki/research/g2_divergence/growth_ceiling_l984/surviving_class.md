---
name: research/g2_divergence/growth_ceiling_l984/surviving_class
title: The surviving class of words that no method on file excludes
desc: |
  The class S of parity words that the held links leave to an orbit of
  upper odd density one: density one, not eventually periodic, with the
  cluster laws of L823 and L824. Its explicit words are ramps of
  growing runs. The arithmetic ramps and six kinds of other ramps are
  excluded by claims on file; the ramp perturbed by the Thue-Morse
  sequence is open, and no claim or page decides it.
tags: []
sources: []
created: 2026-12-04T00:05:43Z
updated: 2026-12-24T10:51:36Z
---

# The surviving class of words that no method on file excludes

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page describes the words that are left; it excludes none of
them.**
[[research/g2_divergence/growth_ceiling_l984/_index|The research page of L984 has the sketch whose links are numbered 1 to 5 and the table of the words already excluded]];
the hard link, the fifth, says that no positive integer has its
parity word in the class `S` defined here.

Let `S` be the set of words `w = 1^(d_0) 0^(g_0) 1^(d_1) ...` (all
`d_j, g_j >= 1`) that have upper density of ones equal to one, are not
eventually periodic, and satisfy the conclusions of L823 and L824 for every
fixed `J`. By links 2-4, the word of the first odd point of any positive
orbit with upper odd density one lies in `S`. Along the density-one
stretches of a word of `S` the average run length tends to infinity,
while for every fixed `J` and `eta > 0` every window starting at a late
run start and longer than `1 + eta` times the bit length there contains at
least `J` runs. A single run may still be long, up to about `log_2(3/2)`
times its start time; what the held links forbid is a bounded number of
runs covering a window much longer than the bit length.

L13501 (i) and L13534 remove more words than this definition does: by
their rows in the table, a word of `S` with too few runs, at most
`(ln t)(ln ln t)/1100` before infinitely many times t, or with too few
even steps, belongs to no positive integer. Both bounds hold
for every number of runs at once, with explicit constants, where L823
and L824 hold for each fixed `J` from a threshold that is not
effective. The ramp words below have about `(2t)^(1/2)` runs and
even steps before time t and are not touched by these two bounds.
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0), clause (b), lowers the 1100 of the first bound to 50, in the limit and without an explicit threshold in t]].

`S` contains explicit words. The simplest is the **linear ramp**

```text
w_lin = 1 0 11 0 111 0 1111 0 ...,   d_j = j + 1,  g_j = 1,
```

with run starts `r_j = j(j+3)/2`. Its odd density tends to one, every
fixed-cluster ratio `r_(k+J)/r_k` tends to one, and a `J`-cluster spans
about `(J+1)k` steps against a bit-length proxy of about
`k^2 log_2(3/2)/2`. Its runs, of length about `(2 r_j)^(1/2)`, and its other
repetitions are far shorter than the bit length, so the run bound and
L261's floors hold, and any hypothetical orbit with this word has odd
mantissas tending to infinity at its run starts. Summing its runs, its seed
is a value of the Tschakaloff function
`T_q(Y) = sum_(l>=0) q^(l(l-1)/2) Y^l`:

```text
nu(w_lin) = -(1 + T_q(4/3))/2   in Z_2,   q = 2/3,
```

so a positive integer realizes `w_lin` exactly when `T_(2/3)(4/3)` is a
negative odd integer in `Z_2`.

**The arithmetic ramps are excluded.** Four claims of tier 0 cover
them, and `w_lin` with them.

- [[theory/g1_tower/L3964_rectangular_single_component_certificates/_index|L3964 proves that the 2-adic seed of `1^(d0) 0^g 1^(d0+h) 0^g 1^(d0+2h) 0^g ...` is irrational for all positive integers `d0`, h and g]],
  also after any fixed complete prefix, with a certificate for every
  integer that has its first `3n + 2` blocks.
- [[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432 proves the irrationality for every word whose run lengths are eventually `A j + D`, with a constant number of even steps between the runs]].
- [[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|L10444 proves it when selected runs of lengths `d + r i` are joined by one fixed word that starts and ends with an even letter]],
  and bounds from below the start of a finite prefix with single even
  steps.
- [[theory/g1_tower/L3484_triangular_tail_value/_index|L3484 treats `u w_lin` for every finite word u: its seed plus one is not a positive rational number]].

With `d0 = h = g = 1` the word of L3964 is `w_lin`. So
`T_(2/3)(4/3)` is irrational in `Q_2`, and no rational number with odd
denominator has the parity word `w_lin`. The same holds for every
arithmetic ramp `d_j = D + M j` with a constant number of even steps
between its runs.
[[research/g2_divergence/growth_ceiling_l984/approximation_methods|The page on approximation methods, under "Tschakaloff–Padé pairs", says why these arguments succeed where the pair of L774's shape fails]].
The folder's evidence keeps a finite control: no positive integer
below `2^2048` has parity word `w_lin`.

**Other ramps.** A ramp whose run lengths are not eventually in
arithmetic progression is excluded in six cases on file: five by
claims of tier 0, and one on a published theorem.

- [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/two_phase|A research page excludes every schedule whose run lengths are eventually `a + D t` and `b + D t` in turn, with single even steps]].
  It applies Theorem 1.1 of Rochev (2011) to two values of one
  q-series; the theorem's statement was checked against the print and
  its proof is a premise from outside. The alternating ramp with run
  lengths `4j + 5 + (j mod 2)` is the case `(a, b, D) = (5, 10, 8)`.
  [[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539 (tier 0) proves that case with no outside premise, and shows that a start which follows k of its runs has more than `k^2/65536` bits]].
  Its clause (e) does the same for the run lengths `c j + d + (j mod 2)`
  at every slope and offset, the cases `(d, c + d + 1, 2c)`, with a
  bound in the limit of `0.0149...` bits of the start for each step.
  [[research/spine_potential/g1_tower_kill_l527/leads/hankel_window_period_perimeter/_index|The threshold of Rochev's theorem passes `log_2 3` for two values and not for three]],
  so increments of period three or more are outside it.
- [[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335 excludes the ramps with run lengths `d + ceil(j/3)` and single even steps]],
  by determinants on a mixed grid whose precision exceeds their height
  by a cubic margin;
  [[theory/g1_tower/L3289_one_sided_three_phase_supplier/_index|L3289 is the case `d = 1`]].
- [[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_index|L13541 (tier 0) excludes the ramps with run lengths `4j + 5 + b_j` and single even steps when the bits `b_j` have period one, two or three, for every phase, and two families of words with long windows of periodic bits]],
  by the determinant of L13539 on the grid `i + hj`. In the limit a
  start that follows k runs has at least `0.2138 k^2`, `0.0977 k^2`
  and `0.01255 k^2` bits at the three periods. At period four the same
  bound is negative, and nothing is claimed there. One family has free
  choices on triples of indices. The other reverses the alternating
  phase once in every scale `4^m`: its bits are not eventually
  periodic and have linearly many factors, and a start that follows k
  runs has more than `k^2/2^29` bits. Its clause (e) is local: a
  window of alternating bits from run s to run `3.9 s` forces a height
  of at least `2^(s^2/50)`, whatever the bits before it.
- [[theory/g1_tower/L3438_long_constant_run_banks/_index|L3438 excludes the ramps with run lengths `4j + 5 + b_j`, bits `b_j` and single even steps, when the bits are constant on infinitely many intervals `[p, p')` with `p'/p >= R`]],
  for a fixed R above a threshold `R_0 = 2.569...`.
- [[theory/g1_tower/L15006_free_ramp_constant_windows/_index|L15006 (tier 0) excludes, for positive integers, the ramps with run lengths `D + j + b_j`, `D >= 0`, bits `b_j` and single even steps, when the bits have infinitely many long constant windows]]:
  they are constant on the integers of `[s, R s]` for infinitely many
  s, for a fixed R above the same threshold `R_0`.
- [[theory/g1_tower/L3312_plateau_normal_degree_gaps/_index|L3312 excludes one explicit word with single even steps whose run lengths tend to infinity by increments 0 and 1]].

**Surviving words.** One explicit ramp is open on file. Its run
lengths have no periodic structure: it is the ramp perturbed by the
Thue–Morse sequence,

```text
w_tm:   d_i = c + i + t_i,   g_i = 1,   t_i = the parity of the number of ones of i,
```

which has the same density, cluster ratios and count of runs as
`w_lin`, and no three consecutive run lengths in arithmetic
progression.
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/irregular_sources|The page on irregular sources tests it at `c = 4`, with `4 + i + (i mod 2)` and `4 + i^2`]].
The Padé pair recomputed for `w_tm` loses its margin at the three
orders tested: at the degrees 24 and 15, a valuation of 928 against
1713 bits of height. So do the determinants on mixed grids and the
complete menus of minors that the page tries, whose best margin falls
from 7 to -8 as the size grows from 3 to 5. The alternating ramp
`4 + i + (i mod 2)` tested beside it is a two-phase schedule, the case
`(a, b, D) = (4, 6, 2)`, and is excluded as above; clause (e) of
L13539 covers it. At `c = 6`,
[[theory/models_computation/L10914_compressed_reset_source_height/_index|L10914, a uniform estimate for the finite prefixes of the same ramp, is open]];
its card records that
[[theory/models_computation/L10912_grouped_reset_prices/_index|L10912 (tier 0)]]
would turn it into a contradiction. None of this shows that the seed
of `w_tm` is rational, or that no approximant works.

No claim and no research page on file decides whether a positive
integer has the word `w_tm`. That sentence rests on a search of the
ledger and of the research pages on 2 December 2026, for "Thue" and
for the run lengths as they are written in the corpus: `1 + j + t_j`,
`4 + i + t_i`, `6 + j + tau(j)`, `d + j + e_j`, and `c + i + t_i`
here. The pages found record finite tests, formal statements about the
series and open estimates.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/auxiliary_series|The page on the run series of this word gives an exact recursion in two variables for it, and states that no irrationality theorem for that system is imported or proved]].
[[theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/_index|L13598 (tier 0)]]
establishes an algebraic obstruction for that bivariate system: passing
to `S(Q, z) = Theta(Q, z) - 2 F(Q, z)` decouples the recursion into
`S(Q, z) = S(Q^4, z^2) - Q z S(Q^4, Q^4 z^2)`, yet the non-commuting
`{T_1, T_2}`-orbits of both `S` and `F` are infinite-dimensional over
`Q(Q, z)` (ruling out any finite-rank Mahler system over `Q(Q, z)`),
and neither `S` nor `F` satisfies any nontrivial linear `Q^2`-difference
equation over `Q(Q, z)`.
The phase identity that L13539 and L13541 use belongs to periodic
bits, and the margin it gives is positive only up to period three. It
is not available here.
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers|The page on barriers for certificates records the grids on which the determinant of this kind has a negative margin on the ramp of slope 4 with these bits, and a bound on the levels that any grid can separate there]].

**A comparison with one periodic word reads nothing on a ramp.** Let
a ramp have single even steps and increasing run lengths, let `x_j`
be its value at the start of the run of length `d = d_j >= 2`, and
put `M_j = (3^d - 2^(d+1)) x_j + 3^d - 2^d`, so that
`M_j / (3^d - 2^(d+1))` is the difference between `x_j` and the
rational that follows the block `1^d 0` for ever. Then
`3^d M_j = 2^(d+1) ((3^d - 2^(d+1)) (x_(j+1) + 1) + 2^d)`, and
`v_2(x_(j+1) + 1) = d_(j+1) > d`, so `v_2(M_j) = 2d + 1` exactly. The
start of a run agrees with the periodic point of its own block to
`2d + 1` binary places and no further. The valuation does not build
up from run to run, and the size it forces, `x_j + 1 > 2 (4/3)^d`, is
below the `2^d` that the run itself forces. The identity is from a
working text and was checked by hand for this page. That text's
program, which is not in the repository, found no failure on the
least starts of 6, 10 and 14 runs for three ramps.
