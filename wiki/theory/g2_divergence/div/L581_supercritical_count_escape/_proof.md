---
name: theory/g2_divergence/div/L581_supercritical_count_escape/_proof
desc: |
  Proof of L581: the even-run lemma, the band-crossing lemma, and
  the exhaustive three-case analysis on the odd tame multiplier
  sequence, with L326(iii) consumed exactly once (null-limit case)
  and the realizability corollary for the critical mechanical word.
tags: []
sources: []
created: 2026-07-29T17:20:00Z
updated: 2026-10-07T20:31:16Z
---

# theory/g2_divergence/div/L581_supercritical_count_escape/_proof

[[theory/g2_divergence/div/L581_supercritical_count_escape/_index|..]]

***

Setting as on the claim card. Throughout, `A(N) = 3^{O(N)}/2^N` is the tail
multiplier, an even step multiplies `A` by exactly `1/2`, and an odd step by
exactly `3/2` (evidence A9). Every supercritical term of `S(N)` is
`(1/3)A(N)/A(j)` with `A(j) < A(N)`, hence exceeds `1/3`; so
`S(N) >= nu(N)/3` — equality exactly through the empty sum (`nu(N) = 0`
makes both sides zero; the inequality is strict whenever `nu(N) > 0`) —
and the `nu`-statement implies the `S`-statement: unbounded `nu` forces
unbounded `S` (evidence A2–A3).

**Lemma 0 (even-run; the odd tame times are infinite).** Let
`J = {j : w_j = 1, A(j) <= 2^W}`. Any positive orbit has infinitely many odd
steps: an all-even tail is an infinite strictly decreasing sequence of
positive integers. From any `N` in `T_W`, every step up to the next odd time
`j >= N` is even, and even steps halve `A`, so `A(j) <= A(N) <= 2^W`. Each of
the infinitely many tame times therefore yields an odd tame time at or after
it; were `J` finite, no odd tame time could exist beyond `max J`, while every
tame time past `max J` produces one. So `J` is infinite (evidence A8).

Enumerate `J` in time order as `j_1 < j_2 < ...` with `a_i = A(j_i)` in
`(0, 2^W]`.

**Lemma 1 (crossing).** If `N1 < N2` with `A(N1) > 2^{W+1}` and
`A(N2) <= 2^W`, then some `t+1` in `(N1, N2]` has `A(t+1)` in
`(2^W, 2^{W+1}]`. *Proof.* Let `t` be the last time in `[N1, N2)` with
`A(t) > 2^{W+1}`. Then `A(t+1) <= 2^{W+1}`: by lastness of `t` if
`t+1 < N2`, and because `A(N2) <= 2^W` if `t+1 = N2`. If `w_t = 1` then
`A(t+1) = (3/2)A(t) > 2^{W+1}` — contradiction; so `w_t = 0` and
`A(t+1) = A(t)/2 > 2^W`. (Exhaustively verified on all words of length
<= 12 at `W` in `{0,1}`, with the narrow-band `x1.4` mutation control
firing: evidence A7, MC1.)

**The case analysis.** The sequence `(a_i)` lives in `(0, 2^W]`; it either
does not converge, converges to a positive limit, or converges to `0` —
exhaustive.

*Case 1a: `(a_i)` does not converge.* Pick `c1 < c2` with `a_i < c1`
infinitely often and `a_i > c2` infinitely often. At the endpoints `N = j_i`
with `a_i > c2` (these lie in `T_W`, hence in `T_{W+1}`), every earlier
`j_k` with `a_k < c1` is a supercritical index, so `nu(j_i)` is at least the
number of such dips before `j_i`, which grows without bound along later and
later high endpoints.

*Case 1b: `a_i -> L > 0`.* Take endpoints `N_i = j_i + 1`:
`A(N_i) = (3/2)a_i` (odd step), and `(3/2)a_i <= (3/2)2^W < 2^{W+1}`, so
`N_i` lies in `T_{W+1}` — this is the one place the width increment is
spent. Fix `eps = L/10`: there is `K0` with `a_k < L + eps` for all
`k >= K0`, and `i0` with `(3/2)a_i > (3/2)(L − eps) > L + eps` for all
`i >= i0`. Then for `i >= i0`, every `k` with `K0 <= k <= i` has
`a_k < (3/2)a_i = A(N_i)` and `j_k < N_i`, so `nu(N_i) >= i − K0 -> inf`.

*Case 2: `a_i -> 0`.*

*Case 2a: `T_{W+1} \ T_W` infinite.* At `N` in `T_{W+1} \ T_W`:
`A(N) > 2^W >= a_k` for every `k`, so every `j_k < N` is supercritical and
`nu(N) >= #{k : j_k < N}`, which grows without bound along the infinitely
many (hence arbitrarily late) such `N`, since `J` is infinite (Lemma 0).

*Case 2b: `T_{W+1} \ T_W` finite — impossible.* The orbit is not eventually
periodic, so its values are pairwise distinct (a repeated value closes a
cycle). Apply [[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]](iii)
to the tail from its first odd point `t0`: at the argmax time of the first
`p` odd points, `R_j >= (3p−5)/(x_0 (10/9) e^{1/3} (3p−2)^{1/9})`, which
grows like `p^{8/9}`; since `R` at any fixed time is finite, the argmax time
moves off to infinity and `limsup_p R_p = inf`. At odd-point times the tail
multiplier equals `R_p` exactly — `x_{t0+dt_p} = x_{t0} A(dt_p) P_p` and
`x_p = x_{t0} R_p P_p` are the same factorization
([[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](c);
exact-equality bridge verified, evidence A10) — and
`A_r(N) = A_r(t0−r) · A_{t0}(N−(t0−r))` with the first factor fixed and
positive, so `limsup_N A_r(N) = inf`; in particular `A(N) > 2^{W+1}`
infinitely often. With `T_W` infinite, the walk crosses from above
`2^{W+1}` to at-or-below `2^W` infinitely often, and by Lemma 1 each
crossing puts a time in `(2^W, 2^{W+1}] = T_{W+1} \ T_W` — distinct
crossings give distinct times. So `T_{W+1} \ T_W` is infinite,
contradicting the case hypothesis.

In every case `limsup_{N in T_{W+1}} nu(N) = inf`, hence
`limsup_{N in T_{W+1}} S(N) = inf` and `Psi^{sc}_{r,W+1}(M) -> inf`. QED.

**Where the divergence input enters (fence honesty).** Cases 1a/1b/2a are
pure word arguments. Case 2b is the unique step consuming the orbit
(distinct values, L326(iii)), and some such consumption is required: the
critical mechanical word has bounded multipliers in `(1/3,3)` and satisfies
every word-level hypothesis at width `W` while sitting in no case — yet it
fires the conclusion anyway through its positive-time record highs. The
inventory `N >= 1` is load-bearing and the escape along it is proved, not
computed: with `beta = 1/log2 3`, for `N >= 1`
`A(N) = 3^{floor(N beta)}/2^N = 3^{-{N beta}}` lies in `(1/3, 1)` while
`A(0) = 1`, so the all-time inventory has no positive record; irrational
rotation gives infinitely many new minima of `{N beta}` among `N >= 1`,
hence infinitely many positive-time record highs of `A`, and at each such
record every earlier odd `j` is supercritical with count
`nu(N) = floor(N beta) -> inf` and ratio below `3` (all values in
`(1/3, 1)`). Evidence B1–B3 computes the finite schedule data on the shift
of the word to its first `11` (shift 3); the infinite assertion is carried
by the rotation argument alone. The
door bar's demand that clause (ii) consume value growth, never word
statistics, is met at exactly one named point.

**Corollary (realizability of the mechanical word).** The critical
mechanical word is not realizable as an infinite positive integer orbit.
Carried by the values-form exclusion, not by a carry-growth argument: a
fixed realizer `x_0` realizes every prefix of the canonical slope-1/L3
mechanical word, but
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]'s
Theorem C (tier 0, cited) excludes every positive integral orbit window
with entering value `<= 2^B` from realizing the canonical window
`W(1), ..., W(h + h' - 2)` (entered here at `T(x_0)`) at each
supercritical rung with `h' >= 8` and `B <= B_safe`, and `B_safe >= h' - 2`
grows without bound along the rung ladder — so every fixed entering value is
excluded at some prefix length; the tail-level sentence is
[[theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362]]'s. (A prior
draft of this corollary argued through `Gamma -> inf` citing evidence
B1; B1 computes the schedule's `S`/ratio data, no `Gamma`, and the
finite schedule computations B1–B3 warrant no infinite assertion — that
argument is withdrawn, not repaired.) Its role as a countermodel is
therefore necessarily about per-prefix realizability, and it fences
proofs, not orbits.
