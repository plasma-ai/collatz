---
name: theory/g2_divergence/L11548_nearest_integer_dictionary
title: Nearest-integer dictionary for positive rational-base paths
desc: For coprime integers p>q>=2, there exists theta>0 with ||theta(p/q)^n||<=1/p for every
  n>=0 if and only if there is a positive integer h_0 and an entire integer path q h_(n+1)=p
  h_n+(p-q)s_n with s_n in {0,1}. Consequently, exclusion of positive whole native 3x+1 paths
  in {110,101} is equivalent to exclusion of that nearest-integer condition at p/q=9/8. The
  existence equivalence may delete a finite prefix, and asserts no algebraicity of theta.
tags: []
sources: []
id: L11548
statement: For coprime integers p>q>=2, there exists theta>0 with ||theta(p/q)^n||<=1/p for
  every n>=0 if and only if there is a positive integer h_0 and an entire integer path q h_(n+1)=p
  h_n+(p-q)s_n with s_n in {0,1}. Consequently, exclusion of positive whole native 3x+1 paths
  in {110,101} is equivalent to exclusion of that nearest-integer condition at p/q=9/8. The
  existence equivalence may delete a finite prefix, and asserts no algebraicity of theta.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-31T21:28:12Z
---

# Nearest-integer dictionary for positive rational-base paths

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11548_nearest_integer_dictionary/_proof|_proof]]: Complete author argument, with its ordinary-integer scope and remaining limitations.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
review is claimed. Its [[research/g2_original_source_carry/original_arithmetic/evidence/_index|executable evidence]] checks the stated
finite witnesses; the all-length conclusion follows from the argument.

**Literature.** For 3<=q<p<2q the integer path is map (1.1) of
[[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|Dubickas and Mossinghoff, Lower bounds for Z-numbers, Section 1, p. 1838]]
with S={0,q-1}: the forced digit gives h'=ceil(ph/q) at h=0 or -1
(mod q), and at every other residue the path has no allowed digit and
(1.1) stops. An entire positive path is a non-terminating orbit of that
map. Their 4/3 problem is the case p/q=4/3. Their example p=q+1,
S={0,q-1} at q=8 is the integer side of the 9/8 consequence; L10300
records the same 9/8 map for the native blocks. Their Proposition 3.1
(p. 1841) gives one direction only: termination from every positive
start implies that, for every lambda>0, the fractional parts
{lambda(p/q)^n} have an accumulation point at least min(|S|/p,1/q). It
gives no equivalence with the nearest-integer condition here. The
source is cited for the problem; no source theorem is a premise.

## Roadmap

The dictionary is closed. Exclusion at 9/8 (the q=8 case of the published termination problem for p=q+1, S={0,q-1}), the coset-restricted 243/128 and 2187/2048 cases, and arbitrary-H2 acquisition remain open. [[research/g2_original_source_carry/original_arithmetic/rational_base|The rational-base research page derives the implication from L528 to E(9/8)>=1/9 for the published E(alpha) problem]].
