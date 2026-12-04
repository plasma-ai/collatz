---
name: theory/models_computation/annular_gluing/L9305_mixed_motif_finite_clock/_proof
title: "Finite proof by nested native source cylinders"
desc: "Least sources are monotone under word extension, allowing a finite tree to cover all small originals without a censor."
tags: []
sources: []
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T12:00:00Z
---

# Finite proof by nested native source cylinders

***

## Exact source and monotonicity

For any word w of weight h, composition gives 8^h*n_end=9^h*p+C.
Oddness of n_end yields its unique source residue modulo M_h=2*8^h:

\[
p_w=((8^h-C)\,9^{-h}\bmod M_h),\qquad 0<p_w<M_h.
\]

The inverse exists because M_h is a power of two. The native odd valuation
word specifies this class: reversing each prescribed division by two and
using terminal oddness proves sufficiency as well as necessity. Positive
integer representatives therefore follow the full finite native word.

A child's compatible sources are a subset of its parent's. Thus the least
positive source p_w, and Y_w=p_w+5, never decrease under extension. The
coefficient transitions are

\[
f:(h,C)\mapsto(h+1,9C+5\,8^h),\qquad
g:(h,C)\mapsto(h+2,81C+73\,8^h).
\]

## Exhaustive pruning certificate

Starting at (0,0), generate both children whenever their weights are at most
84. At each nonempty node compute p_w exactly and check Y_w>=2^h.
Prune the branch when Y_w>=2^84. Such a node and all its descendants of
weight at most 84 satisfy the desired inequality by monotonicity.

The retained driver examines 2307290 nodes and prunes 1153646. Every
inspected inequality passes. The largest weight at an unpruned node is 35,
with p=12886656725813105623599943 and
w=ggfgfgfgfggffffgfggffffg. Native replay independently checks this witness.

Since 35+2<=84, no unpruned node reaches the depth cutoff: both children
of every unpruned node are generated. This is checked explicitly, rather
than treating a censored branch as a completed search. These facts prove
the two parts of the statement:

1. Every word of weight at most 84 is either inspected or below a node whose
   least source already gives Y>=2^84. Hence its MC2 inequality holds.
2. For an actual p with p+5<2^84, every completed initial mixed word has
   least source at most p and hence cannot lie on a pruned branch. Its
   weight is at most 35, and its inspected inequality transfers to p.
   An infinite mixed path would contain arbitrarily large completed
   weights, contradicting this finite bound.

The witness has p+5<2^84 and weight 35, so that maximum is attained.
The source-tree computation is the finite part of the proof; the counts
alone are not a replacement for rerunning it.

## Scope and integrality

The argument fixes each actual positive integer throughout its word. The
tree enumerates possible cylinders; it never joins different CRT originals
into a single trajectory. Real or 2-adic sources have no least positive
representative and do not obey this reduction. Changing the map to 3n-1
or 5n+1 changes C and the source tree; their native cycles are not excluded
by this finite computation. Nothing after the first mixed-language exit
is asserted.
