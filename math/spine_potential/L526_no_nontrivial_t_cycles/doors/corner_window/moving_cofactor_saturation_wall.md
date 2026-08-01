---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/moving_cofactor_saturation_wall
title: The moving-cofactor saturation wall at the corner
desc: |
  The first-crossing cofactor is a moving, value-sensitive modulus -- it is not
  killed by carry-collapse and it is not the tautological prefix congruence --
  and it is still blind. For odd u = 3^b M with gcd(M,6) = 1, the tail cell's
  carry set covers every residue mod u when 3 does not divide u and exactly the
  residues nonzero mod 3 otherwise, provided a >= 6b, k >= b, a - k >= 5b and
  M <= min(k-b, a-k-5b)+1; at the corner those margins hold with slack at least
  5.29e19, so for every deep first crossing (s >= 8) some formal completion
  satisfies the full moving-modulus closure target. The same argument, applied to
  a joint conductor, walls every finite collection of same-tail cofactor readings
  below the bar. Across rotations the whole vector collapses: for an actual
  prefix, 2^n D_n = 3^f D, so every moving-cofactor congruence in the crossing
  sequence is one divisibility lcm_nu c_nu | D of a single scalar defect, and
  adjacent conductors share at most 2^d - 1. What survives is one named
  obligation: growth of that actual moving lcm. Tier 0, rungs per result.
tags: []
sources: []
created: 2026-07-31T22:40:00Z
updated: 2026-07-31T22:40:00Z
---

# The moving-cofactor saturation wall at the corner

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/_index|..]]

***

**Tier: 0 (author-recorded).** Rungs stated per result; no verification tier is
asserted anywhere on this page. Results 1–5 are the 133.1 attack's, walked step
by step and re-run from an independent implementation at that iteration's
convergence pass; the scope clauses in Result 3 and Result 6 are the convergence
pass's corrections. Everything here is elementary; the value is that the moving
(nonlinear, actual-phase) cofactor instrument — the one candidate the
carry-collapse fence does *not* pre-kill — is closed exactly at the corner's own
constants, and that its whole crossing vector is reduced to a single scalar
divisibility.

## Setting

For a binary shortcut word `W` of length `A` with `K` ones and one-positions
`q_1 < … < q_K`, write `S(W) = Σ_j 3^{K−j}2^{q_j}` and `Δ = 2^A − 3^K > 0`;
closure at a cell is `xΔ = S(W)`. Letter `1` is `x ↦ (3x+1)/2` and letter `0` is
`x ↦ x/2`, so a prefix `U` of length `n` with `f` ones satisfies the affine law
`2^n x_n = 3^f x + S(U)`. If the cycle minimum has `x + 1 = 2^s u` with `u` odd,
its word begins `1^s0^d` with `d = v_2(3^su − 1)`: both the conductor `u` and the
depth `d` are produced by the actual `+1`, and the twin sign replaces
`x ≡ −1 (mod u)` by `x ≡ +1 (mod u)`.

Corner constants: `K = 205632218873398596256`, `A = 325919355854421968365`,
`H = A − K = 120287136981023372109`, window cap
`X* = 17233559145553948757361`.

## Result 1 — concatenation and the moving-modulus tail target

*Rung: candidate proof (elementary identity).* For `W = UV` with `U` of length
`n`, `f` ones and `V` carrying `k = K − f` ones,

    S(UV) = 3^k S(U) + 2^n S(V).

Hence if `U` contains the actual first crossing and `xΔ = S(W)`, then from
`x ≡ −1 (mod u)`,

    S(V) ≡ 2^{−n}{ −Δ − 3^k S(U) }   (mod u),

and for the bare crossing prefix `U = 1^s0^d` (where `S(U) = 3^s − 2^s`),

    S(V) ≡ 2^{−d}3^{K−s} − 2^{A−s−d}   (mod u).

The modulus is the actual moving odd part of `x+1`, not `2^n`: this is not the
exhausted local prefix congruence. When `k ≥ 1` the target is a unit mod 3.

## Result 2 — mixed 3-part / invertible-part saturation

*Rung: candidate proof.* Let `u = 3^bM > 1` be odd with `gcd(M,6) = 1`, and
`1 ≤ k < a`. Suppose `a ≥ 6b`, `k ≥ b`, `a − k ≥ 5b`, and if `M > 1` also
`k > b` and

    M <= min{ k − b, a − k − 5b } + 1.

Then with `C(a,k) = { Σ_j 3^{k−j}2^{q_j} : 0 ≤ q_1 < … < q_k < a }`,

    C(a,k) mod u  =  Z/uZ                    if b = 0,
                  =  { r : 3 does not divide r }   if b > 0.

*Proof.* For `b > 0` the last summand is the only unit mod 3, so every carry is
nonzero mod 3 — that inclusion is exact. Conversely reserve the top `6b`
positions for the `b` highest ranks: since 2 has order 6 mod 9, the parity of
`d_i` fixes the digit mod 3 and the three admissible values in any window of six
consecutive integers realise all three lifts mod 9, at least two of which leave a
unit quotient, so the induction over the `b` digits realises **every** unit mod
`3^b` with `1 ≤ d_0 < … < d_{b−1} ≤ 6b`. The remaining `k−b` ones lie in
`[0, a−6b)` and contribute `3^b c` with `c ∈ C(a−6b, k−b)`, which is `≡ 0` mod
`3^b` and therefore cannot disturb the fixed 3-part. Shifting one of those ones
up by a position changes the value by `3^{k−j}2^{q}`, a unit mod `M`; `M−1`
disjoint (one, adjacent hole) pairs give `M−1` independent unit increments, and a
set closed under translation by a generator of `Z/M` is all of `Z/M`, so the
lower part realises every residue mod `M`. `3^b` is invertible mod `M`, and CRT
closes it. ∎

The hypotheses are sufficient, not necessary, and the bar is attained: at
`(a,k,u) = (8,5,13)`, past the bar, the image omits a residue. No multiplicity
law and no orbit realisation is claimed.

## Result 3 — the finite same-tail residue language, below its bar

*Rung: candidate proof.* Let `u_1,…,u_ℓ` be odd, `Q = lcm(u_i) > 1`, `Q = 3^bM`.
**If `Q` satisfies Result 2's hypotheses at `(a,k)`**, every CRT-compatible
target vector `(t_i mod u_i)_i` occurs as `(S(V) mod u_i)_i` for some tail `V`,
subject only to `3 ∤ t_i` when `b > 0`. Hence no finite collection of same-tail
cofactor readings **whose joint conductor stays under the bar** can show that a
compatible closure target is omitted, and Boolean postprocessing cannot restore
an omission that does not exist.

*Scope clause (load-bearing, do not drop):* the bar is not a formality. A
3-free joint conductor `Q` needs roughly `a ≥ 2Q`, so a collection whose joint
conductor exceeds `min{k−b, a−k−5b}+1` is **not** walled by this result. At the
corner cell the bar is ~1.2e20 and nothing practical escapes it.

## Result 4 — the deep first crossing is formally blind at the corner

*Rung: candidate proof.* Fix any actual corner prefix containing the first
crossing with at most 122 one letters and at most 122 zero letters (the L619
finite-prefix horizon) and `s ≥ 8`, and put `u = (x+1)/2^s`. Then some formal
completion of the remaining cell satisfies the full moving-modulus target of
Result 1; if `3 | u` every residue nonzero mod 3 occurs, otherwise every residue.

The numerical hypotheses hold uniformly, by exact integer comparison:
`s ≤ 73`; `d ≤ 115`; `u ≤ ⌊(X*+1)/2^8⌋ = 67318590412320112333`; `v_3(u) ≤ 41`;
and the three margins

    slack      H − 122 − 5·41 + 1 − u_max = 52968546568703259450 > 0
    ones       K − 122 − 41 + 1 − u_max  = 138313628461078483761 > 0
    positions  A − 244 − 6·41            = 325919355854421967875 > 0.

For `2 ≤ s ≤ 7` the same conclusion holds pointwise whenever
`M ≤ min{K−f−b, H−z−5b} + 1`. This is formal blindness — the witness completion
need not be an orbit, let alone a minimum cycle.

## Result 5 — rotation-defect collapse, and adjacent conductor collision

*Rung: candidate proof.* Let `U` be an actual prefix (length `n`, `f` ones) from
`x` to `x_n`, `W = UV`, `W^{(n)} = VU`, and
`D = S(W) − xΔ`, `D_n = S(W^{(n)}) − x_nΔ`. Then

    2^n D_n = 3^f D,

because the `S(U)` terms collect to `(2^A − 3^K − Δ)S(U) = 0`. If `x_n` is odd
with `x_n + 1 = 2^{s_n}u_n`, `b_n = v_3(u_n)` and `c_n = u_n/3^{min(b_n,f)}`,
then

    S(W^{(n)}) ≡ −Δ (mod u_n)   ⟺   c_n | D,

so for any finite set of actual odd endpoints the conjunction of all their
moving-cofactor congruences is the single condition

    lcm_ν c_ν | D.

There are no independent tail fibres to multiply: every selected congruence
inspects the same scalar defect. At consecutive crossings, with `x+1 = 2^su`,
`3^su − 1 = 2^dy`, `y+1 = 2^hu_2`,

    2^{d+h}u_2 = 3^su + (2^d − 1),      gcd(u, u_2) | 2^d − 1,

hence `lcm(c, c_2) ≥ c c_2/(2^d − 1)` for `c | u`, `c_2 | u_2`.

## Result 6 — what is left: the crossover bar and MCLD

*Rung: failed approaches plus one open proof obligation.* Fixed-modulus linear
carry certificates are pre-killed by carry-collapse; the moving cofactor passes
the relative-phase filter; a single first-crossing predicate is fixed in the
crossing band and supplies no decaying survival law; Results 2–4 saturate every
one-coordinate projection in the deep sector; Result 3 walls bounded finite
collections below its bar; Result 5 collapses the full vector. Writing
`L = lcm_ν c_ν = 3^bM`, a whole-prefix omission therefore requires

    M > min{ k − b, a − k − 5b } + 1,

and below that bar an argument must prove fibre-multiplicity decay, not mere
nonemptiness. The surviving obligation:

> **Moving-conductor LCM decay lemma (MCLD), OPEN.** On the explicitly counted
> residual family `R_r` in crossing band `r`, with
> `c_ν = u_ν/3^{min(v_3(u_ν), f_ν)}`, `L_r = lcm_ν c_ν` and
> `D(W,x) = S(W) − xΔ`, construct from `O(poly(r))` band states the exact count
> `N_r = #{(x,W) ∈ R_r : L_r(x) | D(W,x)}` and prove
> `N_r/|R_r| ≤ Cθ^r` with `θ < 1/46`, preserving the minimum-order
> inequalities.

Only growth and distribution of the actual moving lcm can buy exponential decay;
see the companion page on the universal crossing-collision law for the exact
reduction of that growth question.

## Relation to this door's other pages

Result 2 with `b = 0` is the invertible-modulus blindness already recorded on
`padic_depth_wall` (its Theorem 7), and the 3-adic lift it uses is that page's
Theorem 6; the increment here is the **mixed** modulus `u = 3^bM` — i.e. exactly
the shape the actual conductor `(x+1)/2^s` takes — together with the corner
margins and Results 4–5. `carry_collapse` supplies the pre-kill this instrument
survives; `relative_phase_wall` supplies the phase filter it passes.

## Evidence

`evidence/moving_cofactor_saturation_wall/main.py` — exact-integer battery,
standard library only, exit 0 required: exhaustive concatenation identity; the
moving-modulus target equivalence; Result 2 verified exhaustively on every
in-hypothesis cell with `a ≤ 15`, odd `u < 48` (114 cells) and on cells with
`b = 1,2,3,4`; the two ingredients re-derived and checked exhaustively; the
beyond-bar non-cover at `(8,5,13)`; the joint-conductor form; Result 5 on
real trajectories (600 rotation rows, 5808 endpoint equivalences) and 5000
adjacent-collision rows; and every corner constant of Result 4 recomputed from
`K`, `A`, `X*`. `evidence/moving_cofactor_saturation_wall/profile_family.py` —
the real-profile witness family re-derived from the block rule (68 profiles,
`t = 4..71`, boundary `t = 3` excluded by the window cap alone).

## Independent-verification debt

Results 1--6, including the moving-modulus tail target, the mixed
three-part/invertible-part saturation law, the rotation-defect collapse, and
the MCLD reduction, are author-recorded at tier 0. They owe independent
fresh-context adversarial verification before tier motion or use outside the
authoring subtree.

## Companion

The surviving obligation of Result 6 is reduced further on
`universal_crossing_collision` (same door): the crossing-collision law bounds
conductor recycling for every pair of crossings, the conductor floor trade counts
the small conductors, and the decay obligation's completion side is walled and collapsed on the same
door's
[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/mcld_program|mcld_program]]
page: above its threshold r_2 the surviving obligation is one
interval-avoidance count for the moving-modulus tail target, with the moment
bound as its main term (the spectral-gap framing is inoperative at the
corner — that page's X).
