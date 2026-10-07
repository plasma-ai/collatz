---
name: theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_proof
title: Proof of L716 (positive-density second basin)
desc: |
  Proof of L716: forget L715's clock, identify ordinary and shortcut
  convergence, count the scaled basin exactly, and apply L99's full
  package to L101's literal routing conditions.
tags: []
sources: []
created: 2026-09-07T08:04:56Z
updated: 2026-10-07T20:07:02Z
---

# Proof of L716 (positive-density second basin)

***

This is an author-recorded composition of L715, L9 part (0), L49, L99,
and L101. It assumes L715 at its recorded standing. No time estimate is
transported between maps, and no claim is independently verified here.

## 1. Forget the clock while preserving the counted set

Let `H` be the set counted in
[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]]:
the positive integers `n` for which some ordinary-map hitting witness
`k` obeys `k <= (523/50) log n` and `C^k(n) = 1`. Let `R` be the full
ordinary-map reaching-1 set. Then `H` is a subset of `R`; no converse is
used. L715 gives

    #{n in H : n < X} >= c X                  (X >= X0, X natural).

For every natural `m` with `m + 1 >= X0`, take `X = m + 1`. Positivity
and integrality give the exact interval identity
`{n : 1 <= n < m + 1} = {n : 1 <= n <= m}`, so

    A_R(m) := #{n in R : n <= m} >= c (m + 1).

In particular, `liminf_(m -> infinity) A_R(m)/m >= c`.

By [[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]] part (0), an
ordinary orbit contains 1 exactly when its genuine shortcut orbit
contains 1. Therefore `R` is also `{n >= 1 : T0^j(n) = 1 for some j}`.
This uses only L9's map bridge, not its convergence floor. The clocks
may differ; the reaching-1 sets coincide, which is all the proof needs.

## 2. Identify the planted basin in the actual size coordinate

[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]] constructs
`S_W = (Z_{>=1}, T_W, id, pi)` on the disjoint tracks
`F = 5 Z_{>=1}` and `G = Z_{>=1} minus F`. Its definitions are

    T_W(5n) = 5 T0(n),       T_W(g(n)) = g(T0(n)),

where `g` enumerates `G` increasingly. Each track is forward-invariant.
Iteration gives `T_W^j(5n) = 5 T0^j(n)` for every `j >= 0`.

The cycle `P2 = {5,10}` is contained in `F`; an orbit starting in `G`
cannot enter it. For a point `5n` in `F`, entry into `P2` is equivalent
to entry of the genuine shortcut orbit of `n` into `{1,2}`. Since
`T0(2) = 1`, this is equivalent to the shortcut orbit containing 1,
including the possible hitting time 0. By Section 1 it is equivalent
to `n in R`. Thus

    B2 := basin_(T_W)(P2) = 5R.

The model's size function is `s = id`. Consequently, for every natural
`N >= 0`,

    #{x in B2 : s(x) <= N}
      = #{n in R : 5n <= N}
      = A_R(floor(N/5)).

This counts actual model integers, not track indices. Substituting
`m = floor(N/5)` into Section 1 proves the finite bound in part (a)
whenever `floor(N/5) + 1 >= X0`.

## 3. Scale lower natural density without assuming a density limit

The following calculation applies to any subset `R` of the positive
integers. Put `a_m = A_R(m)/m` for `m >= 1`; then `0 <= a_m <= 1`.
For `N >= 5`, write `N = 5m + r`, where `m = floor(N/5) >= 1` and
`r` is one of `0,1,2,3,4`. The exact identity above becomes

    #{x in 5R : x <= N}/N = a_m * m/(5m + r).

The deficit `a_m/5 - a_m * m/(5m + r)` is nonnegative and at most
`4/(25m)`:

    0 <= a_m/5 - a_m * m/(5m + r)
       = a_m * r/[5(5m + r)]
       <= 4/(25m).

The right side tends to zero uniformly over the five possible
remainders. Moreover `floor(N/5)` visits every sufficiently large
integer, repeating it exactly five times. Repeating each term finitely
many times does not change the liminf: for every `M`, the set of
indices `floor(N/5)` with `N >= 5M` is exactly the integers `m >= M`.
Taking tail infima and then limits therefore gives

    lower_natural_density(5R)
      = (1/5) liminf_(m -> infinity) a_m
      = lower_natural_density(R)/5.

Since `s = id` and Section 1 gives `lower_natural_density(R) >= c`,

    lower_s_density(B2) >= c/5 > 0.

The upper `s`-density is at least this lower density. This proves
part (b) and the density condition in part (c), with no assumption
that either density limit exists.

## 4. Check the remaining literal routing conditions

Fix a finite `K >= 2` or `K = infinity`, and a permitted unit gauge
`eps`. The same dynamics `S_W` satisfy the required conditions:

1. **Class A and BX.** L49 supplies Ax1-Ax3 at constants `(1,4,2)`,
   including the stronger uniform itinerary discrepancy bound 2.
   [[theory/g2_divergence/kl/L99_sw_full_package/_index|L99(i)]] supplies
   BX at every level, including infinity. For gauge `eps`, use its
   labels `lambda_k^eps(x) = eps * index(x) mod 3^k`, and at infinity
   the corresponding label in the 3-adic integers. The label family
   depends on the gauge; the underlying dynamics and size function do not.
2. **Disjoint cycles.** L49's definitions give `P1 = {1,2}` in `G`
   and `P2 = {5,10}` in `F`, each a cycle. The tracks are disjoint.
3. **First-basin entry.** The point `4 = g(4)` obeys `T_W(4) = 2`.
   Its subsequent orbit is `2,1,2,1,...`, so it is off-cycle and
   nonperiodic. Its level-1 label is `4 eps mod 3 = eps mod 3`, which
   is nonzero because `eps` is a unit. L99(ii) supplies the engine
   floor

       #{z in Anc(4) : z <= x} >= (1/2)(x/12)^(1/4),  x >= 12.

   Every point in `Anc(4)` subsequently enters `P1`, so the first
   basin contains this floored ancestry.
4. **Second-basin density.** Sections 2-3 give positive lower
   `s`-density of `B2`, hence the positive upper `s`-density required
   by `(R-b)`.

Items 1-4 meet the exact definition of `R(K)` in
[[theory/g2_divergence/kl/L101_kl_question_routing/_index|L101]]. Its
proved iff reduction therefore supplies the literal Q(KL) conditions
at this level. Taking `K = infinity` answers the frozen question.

The consequence is model existence: KL-grade axioms permit a second
attractor with a positive-density basin. It concerns the relabeled
model `T_W`. No step identifies that model with the genuine shortcut
map on raw integer values, and no new genuine Collatz attractor is
asserted.

## 5. What this leaves open

The construction preserves L101's live-live-dead ray pattern. It is
not an all-live level-1 realization. It supplies no new Perron matrix,
sharp class exponent, uniform growth statement for all root labels,
or density-limit theorem. Those stronger quantitative and realization
questions remain separate from the literal existential routing
question answered here. L49/L99's original density obstructions for
their stated model classes are unchanged.
