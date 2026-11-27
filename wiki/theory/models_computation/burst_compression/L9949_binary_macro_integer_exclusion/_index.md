---
name: theory/models_computation/burst_compression/L9949_binary_macro_integer_exclusion
title: "Positive ordinary integer exclusion for the two binary macro blocks"
desc: "GE_bin is the open exclusion of one ordinary positive shortcut source with an infinite tape in the blocks 1101110 and 1110110."
tags: []
sources: []
id: L9949
statement: |
  Let T(x)=(3x+1)/2 for odd positive integers and T(x)=x/2 for even positive integers, with parity bit one meaning odd. No ordinary positive integer x has an entire infinite shortcut parity word that is a concatenation of M0=1101110 and M1=1110110 in any order. Call this statement GE_bin.
status: open
depends_on: []
created: 2026-10-28T13:35:00Z
updated: 2026-10-28T13:46:37Z
---

# Positive ordinary integer exclusion for the two binary macro blocks

[[theory/models_computation/burst_compression/_index|..]]

***

This is an additional target for the original-source L528 route. The
quadratic binary-ramp polynomial supplier L9947 does not presently prove
it, and no reduction of these bounded-run tapes to increasing binary ramps
has been supplied.

An ordinary source of this grammar would be a counterexample to L528.
Direct composition gives

$$
128T^7(x)=243x+287\quad(M_0),\qquad
128T^7(x)=243x+251\quad(M_1).
$$

The positive states at block boundaries grow at least by $243/128>1$;
each intermediate state is at least the preceding boundary state divided
by $128$. Thus the whole orbit would diverge. Its odd runs have lengths
two or three. For an odd state, $T(x)+1=3(x+1)/2$, so the depth
$v_2(x+1)$ is exactly the remaining length of its odd run; at an even
state it is zero. Every depth is at most three. Each block contains a
depth-three start, which is pd because all future discounted depths
$3d(t+u)-2u$ are at most nine, with equality at $u=0$.

These observations use
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528's bounded-depth pd definition to identify GE_bin as a necessary subproblem]],
not as a reduction of all H2 to this grammar.

**Current standing.** Open; no tier. No positive infinite ordinary
realization or exclusion is proved.

## Roadmap

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/polynomial_saturation/ge_bin|priced original-source account states the remaining nonzero-form supplier explicitly]].
L4395 gives sourceful forms at a positive linear surplus, but the same
positive integer's zero-line alternative remains open. L4396 gives the
equivalent growth question for original-lattice minima. Neither held
result closes GE_bin.
