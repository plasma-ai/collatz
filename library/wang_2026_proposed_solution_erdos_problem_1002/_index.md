---
name: wang_2026_proposed_solution_erdos_problem_1002
title: "Wang (2026): A Proposed Solution to Erdős Problem 1002"
desc: |
  Claims that the normalized discrepancy sum of a random rotation converges to
  a centered Cauchy law with scale one over two pi; an unrefereed preprint,
  context beside the bounded-remainder results the corpus reads for the
  rotation by log2(3).
tags: []
sources: []
license: MIT
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Wang (2026): A Proposed Solution to Erdős Problem 1002

[[_index|..]]

[[wang_2026_proposed_solution_erdos_problem_1002/wang_2026_proposed_solution_erdos_problem_1002.pdf|wang_2026_proposed_solution_erdos_problem_1002.pdf]]: ...

***

Shouqiao Wang, A Proposed Solution to Erdős Problem 1002. preprint (GitHub
repository github.com/ShouqiaoW/erdos) (2026). No notice is printed in the file;
the source repository, whose folder "1002" holds this preprint, carries the MIT
License (https://github.com/ShouqiaoW/erdos, read 2026-10-02), and whether that
license was meant to cover the paper's text as well as the code is not stated.

This is a claimed solution, not a refereed result: the preprint states that for
S_N(alpha) = sum over k <= N of (1/2 - {k alpha}) with alpha uniform on (0,1),
S_N(alpha)/log N converges in distribution to Cauchy(0, 1/(2 pi)), so the
distribution functions tend at every real c to 1/2 + arctan(2 pi c)/pi (Theorem
1.1, the Main theorem, with characteristic function exp(-|t|/(2 pi))). The
emphasized point is that the rotation always starts at zero: nothing is
averaged over a starting point, a second spatial coordinate or time, in
contrast to Kesten's two-variable spatial theorem. The proof is in three
stages: an exact Fourier–Ramanujan reconstruction showing S_N equals a
primitive rational shot sum Y_N up to o(log N) in L^2 (Section 2, with Lemma
2.1 on the Fourier transform, the Möbius collapse Lemma 2.2, the window
estimate Proposition 2.3 and the natural denominator cutoff Proposition 2.7);
a Ramanujan-sum square-function argument removing all nonresonant shots
(Section 3: the Ramanujan tail Lemma 3.1, the near-resonant and fixed-away
shot Propositions 3.3 and 3.4, and the minor-arc truncation Proposition 3.5);
and a continued-fraction rare-event theorem for signed marked resonances
giving a marked Poisson process whose Poisson integral has the stated Cauchy
scale (Section 4: Lemma 4.1 on signed marked resonances, Lemma 4.2 on
finite-shot convergence and Lemma 4.3 on the Poisson integral). The document
states that the proposed solution was found by GPT-5.6.

Source: <https://github.com/ShouqiaoW/erdos/tree/main/1002>.

**Results.**

- Theorem 1.1 (Main theorem): For every real c, Leb{alpha in (0,1) :
  S_N(alpha)/log N <= c} tends to 1/2 + arctan(2 pi c)/pi; equivalently S_N/log
  N converges to a Cauchy(0, 1/(2 pi)) variable with characteristic function
  exp(-|t|/(2 pi)).
- Proposition 2.7 (Natural denominator cutoff), the reconstruction stage:
  Claims ||S_N - Y_N||_2 = o(log N), where Y_N is the primitive rational shot
  sum built from nearest-integer denominators, by an exact Fourier–Ramanujan
  reconstruction.
- Proposition 3.3 (Near-resonant square function): For fixed A >= 1 and
  0 < epsilon < 1/2, the limsup over N of the squared L^2 norm of the
  near-resonant shot sum, divided by (log N)^2, is O_epsilon(1/A); companion
  Propositions 3.4 and 3.5 handle fixed-away shots and minor-arc truncation.
- Lemma 4.1 (Signed marked resonances): A continued-fraction rare-event theorem
  claimed to give vague convergence of the signed marked resonances to a
  Poisson process with intensity 6/pi^2 = 1/zeta(2); a two-scale cylinder
  argument in its proof makes the marks independent Haar variables, which is
  how the growing mark is handled with the rotation's start kept at zero.
- Lemma 4.3 (Poisson integral): As the cutoff A tends to infinity, the
  limiting finite Poisson shot sums converge to the Cauchy variable with
  characteristic function exp(-|t|/(2 pi)), that is, Cauchy scale 1/(2 pi).

## Bears on

**Bears on.** Context, not a consumed result. The walled
[[../wiki/research/spine_potential/g1_tower_kill_l527/doors/kesten_timetable_discrepancy/_index|Kesten timetable door on L527]]
played the bounded-remainder results of
[[kesten_1966_bounded_remainder/_index|Kesten (1966)]] and
[[dupain_sos_1980_one_sided_discrepancy_boundedness/_index|Dupain–Sós (1980)]]
against the deep-horn timetable through the discrepancy of its rotation
coordinate;
[[../wiki/research/wall/strips/twin_strip_finiteness_l321/doors/missing_floor/_index|the missing-floor door on L321]]
shelves Kesten's characterization as charting drift control under the
rotation by log2(3); and
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|the burst-energy floor route]]
reads the one-sided criterion of
[[ying_zheng_2022_bounded_remainder/_index|Ying–Zheng (2022)]] at the
continued fraction of log2(3). Those results say which intervals have bounded
remainder for a fixed rotation. This preprint instead claims the typical size
of S_N(alpha) for a random alpha with the rotation started at zero: of order
log N, with a Cauchy limit law (Theorem 1.1). The Kesten theorems it sets
itself against are his limit theorems of 1960 and 1961/62, which also average
the starting point, not the 1966 bounded-remainder theorem. A statement in
distribution over alpha gives no bound for the single rotation by log2(3),
the claim is unrefereed, and the library records no check of it. No claim or
lead cites the source.
