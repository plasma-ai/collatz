---
name: theory/g0_cycles/L9071_strong_size_atlas_obstruction/_proof
desc: "A complete rational source satisfies the strong quotient size bounds but defeats the specified finite atlases."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9071_strong_size_atlas_obstruction/_proof

***

The Conventions define a finite calculation with no cutoff on the
affine coefficients of its initial return dictionaries. Enumerate
all same-cell scalar conjugacies for(S4,S1S4,S2S4) by choosing the
target fixed points of the first two generators, solving for the
common alpha,beta, and checking the third literal numerator.
The result is363 positive maps,108 smooth,92 smooth and strict
on some generator. Each exact target is decoded by its successive
two-adic valuations; no sampled numerator list is used.

At prefix depth d, for each selected map H and each word P of1..d
symbols from{S1,S2}, decode a target of P S4 when it exists. At
every source macro cut and every target cut add the affine chart
F_target_prefix H F_source_prefix^(-1), along with H itself.
Merge charts whose positive slopes have the same factor away from
two and three. Integer slope valuations determine the separate
count potentials. For each source symbol and pair of charts,
test the exact resulting K,A and literal numerator, including an
empty target. A strict closed path contains an exponent above two.

The depth1 construction has39 slope classes and922 states.
Depths2 and3 have1289 and1686 states. Exact finite path propagation
through the displayed61-symbol source returns no strict closed
path in any class at any of these depths. The evidence regenerates
every chart and edge, rather than relying on stored failure flags.
The fixed source is independently formed by balanced macro
counts(2,33,26), then swapping positions55,56; its full word is
checked against the display. Both cyclic quotient equations and
the stated exact rational inequalities are required checks.

For a disjoint22->13 edit at position i, the local numerator falls
from5 to3. Concatenation therefore changes the whole numerator by
-2*3^(K-i-2)*2^s_i. For the two positions2,6 these changes add:

    N_target-N=-2*(3^(K-4)*2^s_2+3^(K-8)*2^s_6).

The checker recomputes the entire target, verifies gcd(N_target,D)=5,
and verifies its primitive rank and every rotation. Double/triple
presentations retain the full original gcd equality as well.
The word is nonordinary: D does not divide N. This refutes a
size-only selection rule for these atlases; it does not refute
ordinary delta=1 selection, larger atlases, or the carry repair.
