---
name: theory/g2_divergence/pole_excursions/L4607_cut_envelope_h2_transport/_proof
title: "Complete excursion envelopes transfer H2 across unbounded interiors \u2014 argument"
desc: "Exact proof, controls and limitations of L4607."
tags: []
sources: []
created: 2026-10-26T21:36:42Z
updated: 2026-10-26T21:36:42Z
---

# Complete excursion envelopes transfer H2 across unbounded interiors — argument

***

Since every output word ends in zero, all its odd runs are complete inside
that word. Decompose the output future at a cut into its successive words:

$$
D_y(t_i)=\max_{j\ge i}\{E_j-2(t_j-t_i)\}
\le\max_{j\ge i}\{3d_x(t_j)-2(t_j-t_i)+C\}
\le D_x(t_i)+C.                                    \tag{1}
$$

[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 converts the cofinal bounded envelopes in (1) into H2]].
The bounded-depth input pd subsequence must occur at the cuts. Input H2
somewhere in the interiors does not imply this alignment. A fixed finite
list of positive endpoint slopes forces an unbounded output subsequence
when the input diverges; an ordinary orbit with such a subsequence diverges.
This proves the consumer with no hypothesis on the number or size of
interior affine states.

Here is an infinite conditional language to which it applies. Use the closed
pairs $U_r,Z_r$ of
[[theory/g2_divergence/pole_excursions/L4605_closed_excursion_depth_obstruction/_index|L4605, which provide the unbounded excursions and their exact envelopes]].
Prepend $R$ common odd steps. Its output envelope becomes

$$
E(1^RZ_r)=\max(3R,18r-2-2R),
$$

and the input depth at its cut is $R+5$. Thus
$R\ge\lceil(18r-17)/5\rceil$ pays (1) with $C=0$ for this macro.
Increase $R$ further, if needed, until its minimum homogeneous input
prefix multiplier is at least one. These are separate costs: a source-height
prefix and the whole output-depth envelope.

Use also the fixed padding macro

| Input | Output |
|---|---|
| `111111111111111110100000000011` | `111111111111000111111100010000` |

This is twelve common odd steps followed by the first 18-step pole loop in
[[theory/g2_divergence/pole_excursions/L4600_guarded_pole_returns/_index|L4600, which supplies its guarded identity]].
It has length 30, input depth 17 at its cut, output envelope 36, and every
input prefix multiplier at least one. Its full multiplier is
$3^{20}/2^{30}>1$. Its output ends in zero.

Before each chosen large paid macro of length $K$, place
$N=\lceil(K+4)/15\rceil$ copies of this padding macro. Thus $30N\ge2K+8$.
The first padding cut of each such group is globally pd with depth 17.
To check this future assertion, first consider runs wholly in padding.
The initial depth is 17. A run crossing two padding words has length 19
and begins at least 28 steps after the preceding cut, giving score at most
$57-56=1$. A run entering the large macro has length at most $K+2$,
including the preceding padding's two trailing ones. It starts at distance
at least $30N-2$ from the group's first cut, so its score is at most

$$
3(K+2)-2(30N-2)\le-K-6<0.                         \tag{2}
$$

Runs wholly inside that macro satisfy the same bound. The last input bit
of a large macro can join the next padding's seventeen initial ones; this
run has length 18, is bounded by $K+2$ since these macros have $K\ge24$,
and is likewise shielded by (2). Every later large macro has its own preceding
padding, while every later group's initial depth-17 run has an additional
nonnegative distance penalty from the first group's cut. This covers the
entire infinite future and proves the global pd statement.

Choose any sequence $r_j\ge2$, including an unbounded sequence. Every macro
prefix has homogeneous multiplier at least one, and infinitely many padding
macros have the fixed multiplier greater than one. The input homogeneous
clock therefore tends to infinity. The tape has cofinal global pd cuts of
depth 17. Each macro obeys the output budget with $C=0$, so (1) applies
conditionally to any ordinary realizing pair. Every cut begins with at least
five input ones, satisfying the pole's terminal guards for all preceding
macros. Hence a single ordinary input $n$ realizing the whole tape has the
single ordinary companion $m=P(n)$, with $0<m<n$. Its input is divergent by
the homogeneous clock; its output is divergent by the pole endpoints and
is H2 by (1). This would contradict leastness of a divergent H2 source.

This is a parametric construction with unbounded word labels, not a finite
catalogue of interior states. It does not force an arbitrary source to
choose any of these words. The fixed ordinary finite witness in the evidence
has 3763 paid literal steps and four globally certified input pd cuts, with
input envelopes 51 and output envelopes 36. It verifies one finite history;
the infinite conditional assertion follows from (1)–(2), not that fixture.

The budget inequality (1) is a general word-envelope calculation and is
not itself a cousin exclusion. The ordinary H2 equivalence and the specific
paid macros use the ternary depth growth and guarded source identities.
The same source identities fail with the unchanged maps for $3x-1$ and
$5x+1$, as L4600 and L4605 show.
