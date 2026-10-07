---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/mechanism_reach_ceiling
desc: |
  Lead: the floor/pinch transfer's reach is a two-sided window.
  Admissible rates are capped (h <= 1 binary, gamma <= log2(3/2) by
  the height envelope), so K_0 >= 3 for every admissible pair and
  the categorical residual fence cannot be recovered by
  strengthening rates. With the filed envelope Phi = M*H*_w + 1,
  every firing index lies in (log2(M*h_1 - 1), K_0(gamma,h)): the
  mechanism reaches only realizers of bounded scale, K_0 bounded by
  O(h^-2 + h^-1 log(1/gamma)). Tier 0.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T00:27:53Z
updated: 2026-10-07T21:04:48Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/mechanism_reach_ceiling

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/mechanism_reach_ceiling/evidence/_index|evidence/]]: Exact controls for the mechanism-reach ceiling: the product
ceiling via the integer certificate 9 < 16; the
best-admissible-case table (propagation first holds at K=3, so
K_0 >= 3); exact K_0 for twelve admissible rate pairs against the
O(h^-2 + h^-1 log(1/gamma)) price; edge crossing and sharpness
exact per pair; and the Morse-Hedlund lower-edge input with the
periodic witness as failing control. Exact arithmetic only. Reach
bounds only; no non-firing claim, no kill.

***

**Lead, tier 0 (author-recorded).** Two statements at **candidate-proof**
strength, both elementary and both exact. They bound the reach of the
floor/pinch transfer whose corrected cap law is carried by the demand-law
flank of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]]
(folded there from
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/height_complexity_collision/_index|height_complexity_collision]],
now a stub).
Nothing here closes L527, L528, or L529, and no tier motion is proposed.

**Consumption.** Both theorems were re-walked by a second reader (the
K = 1, 2 propagation failures anchored at 9 < 16 and 81 < 128; the
Morse–Hedlund
lower edge and the window crossing at M·h_1 = 2^{K_0} + 1), and the
evidence leg re-run green (19 legs, exit 0). Consumed as the reach fence
on the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]]
demand-law flank: any post-FLOOR residual discharge on this mechanism
owes an absolute realizer-scale bound M < (2^{K_0(gamma,h)} + 1)/h_1 —
the numerical bar the corrected (eventual-only) cap law leaves
standing. Tier unchanged; the re-reading is not a warrant.

## Setting

The carrier's corrected cap law reads: if `Phi(n) >= 2^{gamma n}` and
`p_w(K) >= 2^{hK}` for fixed memberwise `gamma, h > 0`, then there is
`K_0 = K_0(gamma, h)` with `Phi(p_w(K)) > 2^K + 2` for every `K >= K_0`. It is an
**eventual** statement, so the firing condition `exists K [2^K + 2 > Phi(p_w(K))]`
survives on the finite range `1 <= K < K_0`. The two questions this page settles
are: can `K_0 = 1` be forced (which would restore the categorical fence), and how
far does the mechanism reach.

Write `lambda = log2(3/2)` and, per
[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/_index|positional_height_complexity_fence]],
take the filed envelope `Phi(N) = M * H*_w(N) + 1` with `M` the hypothetical
realizer's scale.

## THEOREM 1 (rate ceiling)

> For binary parity words and Collatz height envelopes, `h <= 1` and
> `gamma <= lambda`. Hence `gamma * 2^h <= 2*lambda = log2(9/4) < 2`, so the
> propagation condition `gamma * 2^{hK} > K + 1` **fails at `K = 1` and
> `K = 2` for every admissible pair**. Consequently `K_0 >= 3` always, and
> the finite range `1 <= K < K_0` always contains `{1, 2}`.

*Proof.* `h <= 1`: the hypothesis `p_w(K) >= 2^{hK}` and the binary bound
`p_w(K) <= 2^K` together force `h <= 1`. `gamma <= lambda`: with `O_N` the number
of odd steps in the length-`N` prefix, `O_N <= N` gives
`P_N = 3^{O_N}/2^N <= (3/2)^N = 2^{lambda N}`, so on the regime where the
`(1 + S_N)` factor is bounded the envelope obeys `Phi(n) <= C * 2^{lambda n}`;
with `Phi(n) >= 2^{gamma n}` this yields `2^{(gamma - lambda) n} <= C` for all
`n`, hence `gamma <= lambda`. Therefore `gamma * 2^h <= lambda * 2 = log2(9/4)`,
and `log2(9/4) < 2` because `9 < 16`. For the sharp form, take the best
admissible case `gamma = lambda`, `h = 1`: `lambda * 2^K > K + 1` is equivalent,
after base-2 exponentiation, to `(3/2)^{2^K} > 2^{K+1}`, which is false at
`K = 1` (`9 < 16`) and `K = 2` (`81 < 128`) and true at `K = 3`
(`6561 > 4096`). Since `gamma * 2^{hK}` is nondecreasing in `gamma` and `h`,
the failures at `K = 1, 2` hold for every admissible pair. ∎

**Consequence (the wall).** The categorical residual fence — "positive entropy
plus exponential height lies beyond every refinement of this mechanism" — cannot
be recovered by strengthening the rate hypotheses. No admissible `(gamma, h)`
makes the every-`K` conclusion available, so the fence is not merely unproven on
this mechanism but unreachable by it.

**The bound on `K_0`.** `K_0` is bounded by `O(h^{-2} + h^{-1} log(1/gamma))`. At
`gamma = 1/2` and `h = 1, 1/2, 1/8, 1/32` the exact values are
`K_0 = 4, 9, 55, 295`. The residual's finite range is therefore a few hundred
indices at realistic rates, not an unquantified remainder.

## THEOREM 2 (firing window)

> Let `w` be aperiodic with `p_w(K) >= 2^{hK}`, let `Phi(N) = M * H*_w(N) + 1`
> satisfy `Phi(n) >= 2^{gamma n}`, and put `h_1 = H*_w(2) > 0`. Then every firing
> index `K` satisfies `2^K + 1 > M * h_1` — displayed, on the real domain
> `M * h_1 > 1` (the fence the log needs; when `M * h_1 <= 1` the lower edge
> is vacuous and constrains nothing),
> ```
> log2(M * h_1 - 1)  <  K  <  K_0(gamma, h),
> ```
> and the window is nonempty only if `M < (2^{K_0(gamma,h)} + 1) / h_1`.

*Proof.* Firing at `K` means `2^K + 2 > M * H*_w(p_w(K)) + 1`, i.e.
`2^K + 1 > M * H*_w(p_w(K))`. `H*_w` is nondecreasing, and Morse-Hedlund
([[../library/morse_hedlund_1938_symbolic_dynamics/theorem_7_4|Theorem 7.4 of the 1938 paper at μ = 2]])
gives `p_w(K) >= K + 1 >= 2` for an aperiodic word, so
`H*_w(p_w(K)) >= H*_w(2) = h_1` and `2^K + 1 > M * h_1`: the lower edge. The
upper edge is the corrected cap law with THEOREM 1's `K_0 >= 3`. At
`M * h_1 = 2^{K_0} + 1` the edges cross, since firing would then require
`2^K > 2^{K_0}`, i.e. `K > K_0`, contradicting `K < K_0`. ∎

*Caution on the Morse–Hedlund input (from the card).* The print's Theorems
7.3–7.4 are for two-sided trajectories and conclude periodicity /
non-periodicity; the one-sided, eventually-periodic form used here (a
one-sided word with p(n) ≤ n for some n is eventually periodic) is
Lothaire Theorem 1.3.13 / Coven–Hedlund, not printed in either
Morse–Hedlund paper, so "aperiodic" above must mean "not eventually
periodic"; "involving μ generating symbols" means both letters occur,
which the binary bound n + 1 needs; and the primary print is 1938 (§ 7),
not 1940. Statement checked on the page images; no proof verified.

**Consequence (what the replacement instrument must supply).** The mechanism
reaches only realizers of bounded scale, with the bound explicit in
`(gamma, h)`. So the post-FLOOR residual cannot be discharged at any fixed index,
and cannot be discharged at all on this mechanism without an **absolute** bound
on the realizer scale `M`. This is why consuming absolute burst/H2 positions is
the remaining route rather than one option among several, and it gives that route
a numerical bar: supply `M < (2^{K_0(gamma,h)} + 1)/h_1`, or change mechanism.
It also locates the adaptive-pointwise-nonavoidance gate precisely: `K` must be
chosen as a function of `M`, inside a window whose width is now known.

## Sign-site

The `+1` enters exactly where the carrier puts it — the `(x+1)`-clock collision
pinch `2^K <= |x_j - x_i| <= max(x_i + 1, x_j + 1) - 2`, the source of the `+2`
threshold. Neither theorem moves it: THEOREM 1 constrains the rates feeding the
threshold comparison, and THEOREM 2 reads the same threshold against the
envelope's own scale factor `M`. The `+1` is consumed, never erased.

## Scope

Both statements are about the reach of one mechanism. Neither proves a
non-firing statement, neither closes the residual, and neither bears on the
bounded-pd-subsequence face of L528. THEOREM 1's envelope ceiling uses
boundedness of the `(1 + S_N)` factor, which holds on the `(F)`/convergent-anchor
regime the residual inhabits and is stated here as a hypothesis rather than
assumed silently. For the filed envelope the hypothesis can be dropped: LEMMA 1
of `positional_height_complexity_fence` gives `H_w(N) + 1 <= 2 (3/2)^N` for
every word, so `Phi(n) <= 2M * 2^{lambda n} + 1` and `gamma <= lambda` hold
unconditionally.
