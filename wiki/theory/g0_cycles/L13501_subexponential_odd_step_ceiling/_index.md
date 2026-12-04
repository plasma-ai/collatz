---
name: theory/g0_cycles/L13501_subexponential_odd_step_ceiling
desc: |
  Every positive cycle of the shortcut map with K odd steps and m
  circuits has ln K < 1070 m / ln(2 + m), and on every orbit segment of
  M circuits the bit height of circuit starts grows by a factor at most
  exp(530 M / ln(2 + M)). The proof counts crossings of factors 16 with
  L13500 and bounds the least element of a cycle with L328. The bound
  is asymptotic: it beats the published ceiling only above e^2323. The
  segment bound gives every orbit a floor of order ln t ln ln t for its
  runs, with explicit constants: the best floor proved for the runs.
tags: []
sources: []
id: L13501
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  positive integers, with h(x) = log2(x + 1) and ln the natural
  logarithm: (i) if z_0, ..., z_M (M >= 1) are the first terms of
  M + 1 consecutive maximal odd runs (maximal blocks of consecutive odd
  terms) of the T-orbit of a positive integer, then
  ln(max_(0 <= i <= M) h(z_i) / h(z_0)) <= 530 M / ln(2 + M);
  (ii) every positive T-cycle with K odd elements and m circuits in one
  least period, a circuit being a maximal block of consecutive odd
  elements together with the even elements that follow it, satisfies
  ln K < 1070 m / ln(2 + m). [map: T]
status: proved
tier: 0
depends_on:
  - L328
  - L13500
created: 2026-11-29T09:42:17Z
updated: 2026-12-04T04:00:22Z
---

# theory/g0_cycles/L13501_subexponential_odd_step_ceiling

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_proof|_proof]]: Proof of the subexponential ceiling: the crossings of factors 16 on a
segment, split into fast ones counted by L13500 and slow ones counted
by their circuits, the segment bound in two cases, the least element
of a cycle from the cycle identity and L328, the ceiling, and the
limits of the bound in numbers.

[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/evidence/_index|evidence/]]: Certified arithmetic for the subexponential ceiling: the constants 530
and 1070, the thresholds against the published ceiling, two controls,
and the floor for runs and even steps that follows from clause (i).

***

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. A **maximal odd run** of a T-orbit is
a maximal block of consecutive odd terms; a **circuit** is such a run
with the even terms after it. The **bit height** of x is
`h(x) = log2(x + 1)`, and ln is the natural logarithm.

**Claim (i), segments.** If `z_0, ..., z_M` (`M >= 1`) are the first
terms of `M + 1` consecutive maximal odd runs of the orbit of a positive
integer, then

    ln( max_(0 <= i <= M) h(z_i) / h(z_0) ) <= 530 M / ln(2 + M).

**Claim (ii), cycles.** Every positive cycle with K odd elements and m
circuits in one least period satisfies

    ln K < 1070 m / ln(2 + m).

**Reading.** One circuit at most doubles the bit height of its start, so
over M circuits the bit height grows by a factor below `2^M`; claim (i)
improves the exponent from order M to order `M / ln M`. For cycles, the
published ceiling of Simons and de Weger is exponential in m; claim
(ii) removes every fixed exponential base, with an explicit constant.

**Standing and dependencies.** Proved, tier 0 (author-recorded).

**Dependency roles.**
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500 supplies the count of fast crossings]],
at most `e^(95 r/2)` crossings of a factor 16 in bit height that take
at most r circuits, at tier 0. It rests on
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Theorem 3.1 of Evertse and Ferretti (2013)]],
which the library holds at read status claims checked and whose proof
is not verified here, so this claim rests on it too.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the irrationality measure of log2 3]],
at tier 1: for all integers p and `q >= 1`,
`|log2 3 - p/q| > 1/(360 q^(143/10))`, derived there from Rhin's 1987
Proposition, which its card consumes as published. It is used with
`p = n`, `q = K` to put the bit height of the least element of a cycle
below `22 log2 K`. The cycle identity, the least element and the facts
on runs and heights are proved on the proof page;
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (tier 0)]] has
the same identity and is not used as a premise.

This composition carries no independent-verification or Lean warrant.

**Significance.** The claim is explicit, so it implies the conclusion
of
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499, ln K = o(m), with computable bounds]]:
a positive cycle with `m < c ln K` has `ln(2 + m) < 1070 c`. L13499
reaches its conclusion from the 1984 theorem of Evertse alone, without
explicit bounds. Apart from L13499 and
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0), which has the same two bounds with smaller constants at large m]],
no claim of the corpus bounds K
or the spread of a cycle by
a function of m that grows more slowly than every exponential. For
the ratio of bit heights on a segment there is one more:
[[theory/spine_potential/paid_excursion/L11381_uniform_run_height_consumer/_index|L11381 (tier 0) has the bound of claim (i) without constants, from the fixed-run budget of L5196: for every `eta > 0` a finite `D_eta` with `log2(M + 1) <= D_eta log2(y + 1) e^(eta R)`, M the largest state of a prefix from an odd y that meets R runs]].
Claim (i) gives that conclusion with explicit constants and without
that premise. A term of a run that starts at z, or an even term after
it, has bit height at most `(log2 3) h(z)`, since the run has at most
`h(z)` terms and each multiplies `x + 1` by 3/2; and
`530 M / ln(2 + M) <= eta M + C_eta` for every `eta > 0`. In
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116 (tier 0)]], the
factor `(log2 3)^m` of the published ceiling is the m-fold chaining of
the one-circuit estimate (F4) of the proof page. Claim (i) replaces
that chaining, over long segments, by a count of the fast crossings;
the segment bound uses no closure condition, and claim (ii) uses the
closure of the cycle only to bound its least element.

**A floor for the runs and the even steps of every orbit.** Claim (i)
bounds how many odd terms a given number of runs can hold, so it
bounds the number of runs from below. For `n >= 1` and `t >= 0` let
`O_t` be the number of odd terms among the first t terms of the orbit
of n, `E_t = t - O_t` the number of even ones, and `N_t` the number of
maximal odd runs that start before time t. Whenever `N_t >= 1`,

    O_t <= N_t h(n) exp(530 (N_t - 1) / ln(1 + N_t)),        E_t >= N_t - 1.

*Proof.* The odd terms before t lie in the `N_t` runs that start
before t, and by (F1) and (F3) of the proof page a run that starts at
z has at most `h(z)` terms. The first run starts at some `z_0 <= n`.
By claim (i) with `M = N_t - 1`, every later start has bit height at
most `h(z_0) exp(530 M / ln(2 + M))`; when `N_t = 1` there is one run.
Two consecutive runs are separated by at least one even term.

- **The rate.** Suppose at least half of the first t terms are odd,
  and put `L = ln(t / (2 h(n)))`. Then
  `L <= ln N_t + 530 N_t / ln(1 + N_t)`. So
  `N_t >= (1/530 - o(1)) L ln L` as L grows, and `N_t > L ln L / 1060`
  as soon as `ln L >= 12`: at `N = L ln L / 1060` and `ln L >= 12`,
  `ln N >= 0.6265 ln L`, so `530 N / ln(1 + N) <= 0.7981 L`, and
  `ln N <= 0.00015 L`; the right side of the inequality increases
  with N. If fewer than half of the terms are odd, `E_t > t/2`. So in
  every case `E_t >= min(t/2, L ln L / 1060 - 1)` when `ln L >= 12`,
  and on each orbit `E_t >= (1/530 - o(1)) ln t ln ln t`.
- **Against the other floors on file.**
  [[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_index|L983 (tier 0) proves that the even steps of each orbit outgrow every multiple of `log t`, with no rate]],
  and
  [[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 (tier 0), clause (b), proves `E_t >= A ln t - C_A (1 + ln(n + 2))` for every A, with constants that are not effective]].
  The floor here has a rate above every multiple of `ln t` and explicit
  constants, and the seed enters it only through `ln h(n)`, which is of
  the order of `ln ln n`. It does not give clause (i) of L983, on
  clusters of runs, nor clause (a) of L13512, which bounds a game and
  not orbits.
  [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0) proves more for the even steps: about `(log2 t)^2/400`, from `2^1000` steps on]].
  That claim counts even steps and not runs. For the number of runs,
  [[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0), clause (b), gives the same floor with `1/C`, `C < 48.96`, in the place of `1/530`, in the limit]];
  the floor here has the explicit threshold `ln L >= 12`.
- **It is asymptotic only**, as claim (i) is. The bound of claim (i)
  is below the elementary `(log2 3)^M` of (F4) only when
  `ln(2 + M) > 530 / ln(log2 3) = 1150.7...`. So the floor exceeds the
  elementary one, `ln t / ln(log2 3) = 2.171... ln t`, only when
  `ln ln t` is above about 1151, and it exceeds `A ln t` only when
  `ln ln t` is above about `530 A`.
- **It is far from linear.**
  [[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984, which is open, asks for `E_t >= delta' t`]].
  No floor `t^c` is proved, for the runs or for the even steps.

**Limits, in numbers.** Each of the three limits below is derived on
the [proof page](_proof.md), Section 4, and recomputed by the evidence.

**The ceiling is asymptotic only.** L13500 holds with `A = 95/2`, and
its count gives no constant below 47.43. The factor `ln(2 + m)` enters
only through segments of at least `e^(4A) = e^190` circuits; below that
the proof uses the one-circuit estimate. Against
[[../library/simons_de_weger_2010_mcycles_bounds/_index|Theorem 3(d) of Simons and de Weger]],
which gives `ln K < 0.46057 m + ln m + 2.72` in every range `m >= 78`,
claim (ii) is weaker for every `m >= 78` with `ln(2 + m) <= 2323`, and
stronger only once `ln m >= 2324`.
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0), clause (c2), is below the dominating term `(log2 3)^m` of that ceiling from `ln m >= 159`]],
through a count of the fast crossings with a smaller exponent.

**It gives nothing for the ladder of excluded m.**
[[../library/hercher_2023_no_mcycles_91/_index|Hercher's Theorem 23]]
excludes every m up to 91. At `m = 92` claim (ii) gives
`ln K < 21668`, against `ln K < 47.3` from Theorem 3(d). So it adds
nothing to the published per-m exclusions, and it leaves
[[theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136 (tier 0), whose no-go covers every m >= 92 within the published inputs]],
untouched.

A different argument does reach 92, and it uses nothing of this claim:
[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509 (tier 0) shows, on two published statements, that no positive cycle has exactly 92 circuits]],
through a ceiling on K from exhaustive finite checks on pairs of
consecutive runs, and
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (tier 0) carries it through 98 circuits]].

**It gives nothing for the tower kill of cycles.** For the ratio R of
the largest to the least circuit start of a positive cycle with
`K >= 2`, the proof gives `log2 R < 22 (log2 K) e^(530 m / ln(2 + m))`,
so `log2 R <= exp(O(m / ln m))`.
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/_index|L116's tower_kill door]]
asks for `R <= m^c`, that is `log2 R = O(log m)`, and counts as a
partial kill any `R <= f(m)` with f subexponential. The bound here is
neither: it does not even give `log2 R = o(m)`. The corpus's other
tower statement,
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]], concerns
divergent orbits, not cycles, and this claim says nothing about it.
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/rational_towers_and_integer_join/_index|Reports beside the tower-kill door give rational cycles with a spread above every power of m that have far fewer fast first crossings than L13500 allows]],
so a count of fast first crossings cannot by itself give the door's
bound.

**What it is not.** It excludes no cycle. Claim (i) bounds the ratio
of bit heights on a segment, not the ratio of values:
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118 (tier 0) shows that, without the closure of a cycle, integer orbit segments realize every circuit pattern, with no bound on the ratio of values even at fixed m]],
which is consistent with claim (i), since a large ratio of values in
few circuits needs a large starting bit height. Simons and de Weger
expect the exponential dependence on m in their Lemma 7, which chains
a one-circuit estimate, to be unavoidable; this claim does not improve
that lemma, and its saving comes from integrality, through L13500.

**Relation to the literature.** A search on 2026-11-29 of the held
library and of the web found no ceiling for cycles of the 3x+1 map that
is subexponential in m. The published ceilings read for it, Theorem
3(d) of Simons and de Weger (version 1.44, Sections 1.2 to 1.5 and
Theorem 3 read in the library's transcription) and the use of that
ceiling in Hercher (2023) (the library's transcription searched for
upper bounds on K), are exponential in m. The other sources read and
not read are listed on the card of
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499]].

**How to verify.** Read [_proof.md](_proof.md) and the proof of
L13500. Then rerun the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13501_subexponential_odd_step_ceiling/evidence/main.py

The [[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/evidence/_index|evidence]]
checks, in ball arithmetic, the constants 530 and 1070 and every
number in the limits above, the floor for runs and even steps on
small starts with its constants, and two controls: the rational cycles of
the words `1^k 0 1 0^(n-k-2)`, on which one circuit more than doubles
the bit height and m stays 2 while K grows, and a map without the
odd-run identity whose cycles have one circuit and K unbounded. It does
not rerun the evidence of L13500 or L328, or the published theorem
behind L13500. Its finite checks accompany the proof; they do not
replace it.

## Roadmap

No mathematical gap remains in this composition on its stated inputs.
Its standing is author-recorded, and it inherits the unverified proof
of Theorem 3.1 through L13500. A stronger ceiling would need fewer
fast crossings than L13500 allows, for instance a bound polynomial in
r for the crossings of one closed orbit; nothing here decides whether
such a bound holds.
[[research/g0_cycles/fast_crossing_count_l13500/_index|A research page records what a count `e^(o(r))` of the fast crossings would give here, a ceiling of lower order, and one route to such a count that is closed by a missing step]].
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|L13557 (tier 0) reaches the order `(ln K)^2` by another method, for the even elements of a cycle outside its longest gap, and for the circuits when those elements are few]].

*Reported, not derived here: what a lower order needs.* For a segment
as in claim (i), let `t_J` be the number of circuits it takes to reach
`16^J` times its starting bit height `h(z_0)`, and let `C(J)` be the
least `h(z_0) + t_J` over the segments of positive orbits with no
repeated term. Let `psi(K)` be the largest number of odd terms among
the first t terms of an orbit, over the starts n and times t with
`N_t + h(n) <= K`; claim (i) gives `ln psi(K) = O(K / ln K)`. A working
text states that `ln psi(K) = J ln 16 + O(ln K)` for the largest J with
`C(J) <= K`, up to a bounded shift of K, and so that the orders
`o(K / ln K)`, `O(K / ln^2 K)`,
`O(K^(1-c))` and `O(ln K)` for `ln psi(K)` are equivalent, in that
order, to `C(J) / (J ln J) -> infinity`, `C(J) >> J ln^2 J`,
`C(J) >> J^(1/(1-c))` and `C(J) >= e^(c' J)` for some `c' > 0`. These
are conditions on the total, not on each crossing. No second reader
has checked the argument.
