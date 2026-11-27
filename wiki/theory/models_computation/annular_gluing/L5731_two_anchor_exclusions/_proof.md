---
name: theory/models_computation/annular_gluing/L5731_two_anchor_exclusions/_proof
title: "Complete source exclusions for two fixed critical anchors \u2014 proof"
desc: "Complete exact partitions exclude two specified integer critical anchors at every original source height, without a uniform P16 conclusion."
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:00:00Z
---

# Complete source exclusions for two fixed critical anchors — proof

Assume an integer P16 failure. The
[[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_index|finite core]]
and [[theory/models_computation/annular_gluing/L5724_critical_support_bounds/_index|critical bounds]]
give \(m\ge3080831\), first valuation one, all states through \(T\)
at least 33, strict reverse ballot and \(4\le g\le99\).

## Finite gain certificates

For a proposed gain \(g_0\), enumerate every literal reverse word
satisfying \(c_j=19j-10B_j>0\) and \(c_j\ge g_0\) whenever
\(B_j\ge11\). The latter follows because that state is in the
original source window. No real-height or core cutoff is used in
these small trees. The complete breadth-first counts are:

| Anchor | Forbidden gain | Counts through the first empty depth |
| --- | ---: | --- |
| 32428961494589 | 23 | 1,1,1,1,1,1,1,1,1,2,2,1,1,0 |
| 102328708446629 | 43 | 1,1,2,2,4,4,3,0 |

A possible failure has \(10A_s<19s\) and \(A_s>H(3080831)\), so
its depth exceeds fourteen. Thus its gains satisfy \(g\le22\) and
\(g\le42\), respectively. These obstructions depend only on the odd
anchor classes 1207379 modulo 9565938 and 11825 modulo 13122:
successive inverse congruences through depth \(d\) depend only on
the anchor modulo \(3^d\), with parity retained modulo \(2\cdot3^d\).
The fixed-anchor conclusions need only the exact displayed representatives.

## Finite original-source caps

The exact profiles and sharpened gains give:

| Anchor \(z\) | \(\lambda(z)\) | \(G\) | \(M\) | \(D\) |
| --- | ---: | ---: | ---: | ---: |
| 32428961494589 | 737 | 22 | 16713495 | 252 |
| 102328708446629 | 872 | 42 | 706002226 | 304 |

Here
\[
M=\left\lfloor
 \left\lfloor\frac{2^{8(\lambda+G)}-1}{z^{15}}\right\rfloor^{1/225}
 \right\rfloor,\qquad
D=\left\lfloor\frac{\lambda+G-1}{3}\right\rfloor.
\]
Every candidate source lies among the odd integers of
\([3080831,M]\) and reaches its support by time \(D\).

## Exhaustive partition certificate

Start with that entire odd interval. At each forward cell, first
check the exact anchor equation, then apply the
[[theory/models_computation/annular_gluing/L5730_signed_shell_envelope/_index|signed-shell guard]].
A singleton that remains is checked by its own rank at time 1;
if that comparison fails, compute its complete P16 window.
Otherwise extend through every possible valuation, retaining the
exact binary residue and both original endpoints. Check that child
counts sum to the parent count. The first step retains valuation one;
other first-letter classes are excluded by L5724.
The depth bound and finite-core cuts are also sound terminal rules,
though their counts are zero in these two traversals.

The full deterministic replay regenerates this partition:

| Anchor | Initial odd sources | First-letter exclusion | Interval guard | Singleton rank |
| --- | ---: | ---: | ---: | ---: |
| 32428961494589 | 6816333 | 3408166 | 3296798 | 111369 |
| 102328708446629 | 351460698 | 175730349 | 163725136 | 12005213 |

Every row sums to its initial count. Respectively 264259 and 25674322
nonempty cells are visited, with maximum prefix depths 22 and 28.
There are no unresolved cells and no anchor hits.
Exactly two and 85 singleton checks require more than the first
rank comparison; every complete window has an allowed strict drop.

For the singleton shortcut, a first valuation at least two gives
immediate descent by the literal core estimate. If the first
valuation is one, the exact criterion is \(\mu_1-\mu_0\le3\):
\[
2^{15}<3^{10}\le(3+1/m)^{10}<2^{16},
\]
and the integer difference cannot lie between three and four.
Both maxima use the same actual trajectory.

The run recurrence follows by writing \(n+1=2^{h+1}u\).
There are \(h\) initial ones, followed by valuation \(v+1\), where
\(v=v_2(3^{h+1}u-1)\). The block cost is \(h+1+v\), its gain is
\(9(h+1)-10v\), and its intermediate maximum is \(9h\).
Stopping at 1 uses
[[theory/models_computation/annular_gluing/L5728_terminal_padding/_index|terminal padding]]:
all subsequent valuation-two steps decrease weight.

A separate direct one-letter implementation checks the declared
finite profile calibrations. This is an implementation comparison
by the author, not independent mathematical review.
The certificate uses exact integers and fails on an exhausted visit
cap. It therefore excludes every candidate source for either anchor,
conditional on the cited author-recorded premises.

**Remaining scope.** There are infinitely many possible critical
anchors. These two complete partitions do not give a uniform induction
or increase the unconditional finite P16 cutoff.
