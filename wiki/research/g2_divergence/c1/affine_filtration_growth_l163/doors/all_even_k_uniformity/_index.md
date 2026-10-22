---
name: research/g2_divergence/c1/affine_filtration_growth_l163/doors/all_even_k_uniformity
desc: |
  Closed door: all-even-K uniformity of the L163(c) witness family.
  The exact-equality pair (N1 = 17 2^(K-1), N1 - 3) is a (b)-witness
  at every even K >= 4 and fails at K = 2: closed-form margins for
  every sigma_1 bit, with no band-accumulation machinery, settle
  every branch, window tail included; L163(c) now states it.
tags: []
sources: []
status: complete
created: 2026-07-23T21:40:00Z
updated: 2026-10-19T07:39:49Z
---

# research/g2_divergence/c1/affine_filtration_growth_l163/doors/all_even_k_uniformity

[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/_index|..]]

***

**Target.** Prove that for every even K >= some explicit K0, the pair
x1 = (17 2^(K-1) - 1)/3, x2 = x1 - 1 has all sigma_1 bits equal --
making the (c)-family a witness at every even scale, a depth-uniform
strengthening of L163(b)'s existential statement.

**What is uniform already.** The claim's _proof.md carries two pieces
uniformly in even K: the scale/window agreement (K, T, kappa equal
across the pair) and child-scale stability (every windowed child's
K(v_t) equal across the pair, by the three-candidate divisor
argument). The remaining step is bit-margin control: each sigma_1
bit is a comparison whose two sides differ across the pair by
exactly 9, 27, or 18 (by bit type), so a bit can flip only if its
margin at N1 is below that difference.

**The margin analysis.** The margins are explicit at every branch,
window tail included, and need nothing from
[[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|L152]]'s
separation section. With P = 2^(K-1), at N1 every selector bit has
margin 11P + 2^(K+2-m) > 0, so every windowed child has
K(v_t) = K - m + 2 at both nodes; the 9N pullback bit then has margin
2^(K+4-m) - 7P (9P at m = 1, at most -3P for m >= 3) and the 6N
pullback bit 3 2^(K+2-m) - 18P (at most -6P). Every positive margin
is at least 9P >= 27 once K >= 4, and a false bit stays false because
N decreases from x1 to x2. In phase terms, writing N = r 5 2^K, the
u = 5 thresholds accumulate at 4/3 (selector), 16/9 (9N bit) and 2
(6N bit), and the nearest to the pair's phase point 17/10 is the 9N
threshold 26/15 at m = 3, at distance 1/30 -- the minimum margin 3P.
The bound is sharp at the bottom: at K = 2 the 9N bit of child t = 0
has margin 18 < 27 and flips, so the family starts at K = 4. The full
argument, with the D2 difference at child t = 1, is L163's _proof.md
section 3.

The door is closed: L163(c) states the family as a (b)-witness at
every even K >= 4, proved at the claim's tier 0, so nothing remains
open here.
