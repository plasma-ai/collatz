---
name: research/g2_divergence/c1/affine_filtration_growth_l163/doors/all_even_k_uniformity
desc: |
  Open door: all-even-K uniformity of the L163(c) witness family --
  prove the sigma_1 margins never obstruct, so the exact-equality
  pair (N1 = 17 2^(K-1), N1 - 3) is a (b)-witness at EVERY even K.
  The head branches are uniform already; the window-tail branches
  need the accumulation machinery of L152's separation section.
tags: []
sources: []
status: open
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T20:47:55Z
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
argument). What remains per K is bit-margin control: each sigma_1
bit is a comparison whose two sides differ across the pair by
exactly 9, 27, or 18 (by bit type), so a bit can flip only if its
margin at N1 is below that difference.

**The missing analysis.** For branches with small m the margins are
of order 2^(K - O(m)) -- far above 27, uniformly. The window-tail
branches (m near K) have thresholds accumulating toward the band
edges, and the margin of the pair's phase point
2^frac = 17/10 against those thresholds needs exactly the
band-accumulation machinery of
[[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|L152]]'s
separation section (explicit finite list plus tail bands around the
band limits). Note 17/10 is off-lattice (its reduced form carries
the primes 5 and 17) and equals none of the u = 5 sigma_1 thresholds;
L152's off-lattice lemma (Lemma A) says only that those thresholds
are not lattice points, not how far they sit from 17/10 -- the open
work is quantitative (margin >= 27 at every tail branch), not
qualitative.

**Attack angle (unexecuted).**
Test the family against the steering-rigidity frame of the c2
barrier program: the pair's phase point is FIXED (17/10) while the
threshold family varies with m -- a steering argument that the
accumulation bands avoid any fixed rational by an explicit gap would
close this door in one stroke.
