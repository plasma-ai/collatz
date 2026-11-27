---
name: korobov_1972_sbornik/identity_4
title: "Identity (4): block counts as window counts of the walk a q^x mod m"
desc: |
  N_P(δ_1 ⋯ δ_n; a/m) = T_P(h_1, h_2): the number of x < P at which the
  block δ_1 ⋯ δ_n starts in the base-q period of a/m equals the number of
  x < P with a q^x ≡ y (mod m), h_1 < y ≤ h_2, for h_1 = [tm/q^n],
  h_2 = [(t+1)m/q^n], 0.δ_1 ⋯ δ_n = t/q^n (Mat. Sb. 89(131) (1972), pages
  655 and 658; translation pages 660 and 664).
tags: []
sources: []
created: 2026-09-09T20:39:32Z
updated: 2026-11-25T19:19:44Z
---

# Identity (4): block counts as window counts of the walk a q^x mod m

[[korobov_1972_sbornik/_index|Source digest]]

***

## Statement

Setting (Russian 654–655 / English 659–660). Let a/m be an irreducible
proper fraction and q ≥ 2 an integer with (q, m) = 1, so that

    a/m = 0.γ_1 γ_2 ⋯ γ_x ⋯,   γ_{x+τ} = γ_x (x ≥ 1),                   (1)

is purely periodic with period τ, the exponent to which q belongs modulo
m. For P ≤ τ, n ≥ 1 and an arbitrary fixed n-digit base-q number
δ_1 ⋯ δ_n, let N_P(δ_1 ⋯ δ_n; a/m) be the number of solutions of

    γ_{x+1} ⋯ γ_{x+n} = δ_1 ⋯ δ_n,   x = 0, 1, …, P − 1,                (2)

the number of appearances of the block among the first P groups
γ_1 ⋯ γ_n, γ_2 ⋯ γ_{n+1}, …, γ_P ⋯ γ_{P+n−1} of adjacent digits, and let
T_P(h_1, h_2) be the number of solutions of

    a q^x ≡ y (mod m),   0 ≤ x < P,   h_1 < y ≤ h_2.                   (3)

Identity (4). N_P(δ_1 ⋯ δ_n; a/m) = T_P(h_1, h_2), "valid for a special
choice of integers h_1 and h_2" (Russian 655 / English 660). The choice is
made in the proof of Theorem 1 (Russian 657–658 / English 662–664): with
t the integer defined by 0.δ_1 ⋯ δ_n = t/q^n,

    h_1 = [tm/q^n],   h_2 = [(t + 1)m/q^n],

and the identity appears there as display (14), N_P(δ_1 ⋯ δ_n; a/m) =
T_P(h_1, h_2), derived by noting that (2) holds at x exactly when
t/q^n < {a q^x/m} < (t + 1)/q^n, equivalently h_1/m < {a q^x/m} ≤ h_2/m,
and that {a q^x/m} = y/m for the residue y of a q^x modulo m.

## Proof and use

**Read status: claims checked; derivation not verified.** The identity,
its setting and the window choice were read on the page images of Russian
pages 654–655 and 657–658 and English pages 659–660 and 662–664 of the
copies (identified on the source digest). The two-line derivation in the
proof of Theorem 1 was read on the same images but is not verified here. The
paper uses the identity to reduce digit distribution to the count (3) and hence
to the trigonometric sums S(P) = Σ_{x=0}^{P−1} e^{2πi a q^x/m} (display (5));
Theorem 1's completion of the argument uses property 1° of T_τ with h′ the
least non-negative residue of h_2 − h_1 modulo m′ (1° itself allows any
h′ ≥ 0 with h_2 ≡ h_1 + h′ (mod m′)); property 2° serves Theorem 2's proof.

In the corpus,
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/korobov_repetend_reformulation/_index|L528's
korobov_repetend_reformulation route]] is built on this identity, stated
there as "occurrences of a designated digit block in the base-q repetend
of a/D are IDENTICALLY visits of the ⟨q⟩-walk to a residue window mod D"
and read backward at q = 2 and odd D as a first-occurrence statement for
the windowed ⟨2⟩-coset minimum; the walk in the print is x ↦ a q^x mod m,
the residue window is (h_1, h_2] with the values above, the count runs
over the block positions x + 1 for 0 ≤ x < P ≤ τ, and the route's
"h′-terms" are the h′ of property 1° and display (12). The reading matches the
print at aligned windows; the route itself records the alignment
bookkeeping for arbitrary windows as its open obligation.
[[../wiki/theory/models_computation/guarded_mod8/L1235_large_order_finite_reader_normality/_index|L1235's
card]] and
[[../wiki/theory/models_computation/guarded_mod8/L1225_full_order_tail_group_normality/_index|L1225's
card]] credit the identity, at q = 2, for their reading of a binary h-window of
a rational tail as a dyadic interval of length 2^{−h} met by the walk
a 2^x mod m; neither consumes it as a premise.
