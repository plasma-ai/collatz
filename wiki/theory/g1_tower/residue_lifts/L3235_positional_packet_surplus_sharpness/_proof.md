---
name: theory/g1_tower/residue_lifts/L3235_positional_packet_surplus_sharpness/_proof
title: "Proof of L3235"
desc: "Complete author-recorded argument for L3235, with its scope limitations."
tags: []
sources: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# Proof of L3235

***

First recall an elementary toll bound. A gap of G letters starts and ends
even. In the clock y=x+1, an odd letter multiplies y by 3/2 and an even
letter sends y to (y+1)/2. Starting at y=0, its affine numerator tau is
positive and odd: the first even source is odd and every later source is
even. If the gap has o odd letters, even steps preserve the upper bound
max(y,1), so

    tau <= 2^G (3/2)^o.

If Q=3D-2G>0 for the next pd anchor of depth D, then

    G+D-log2(tau) >= D-(alpha-1)o > delta D.

For a large integer D choose Q with the parity of 3D and
Q=2 sqrt(D)+O(1), and put G=(3D-Q)/2. Construct a gap starting with 0.
At position j append h ones and then a zero, where

    h=min(floor((Q+2j-1)/3),G-j-1).

For large D this continues until the length is exactly G; the last step
may have h=0. Every internal anchor has score 3h-2j<Q relative to the
gap origin, so the endpoint anchor of depth D strictly dominates it.
Except for the last truncated run, the next j is at least 5j/3. Thus the
number z of zeros is O(log D), and o=G-z.

The first even source contributes 3^o to tau. Combining the lower bound
tau>=3^o with the upper bound already proved gives

    delta D < G+D-log2(tau)
      <= D-(alpha-1)G+alpha z
       = delta D+O(sqrt(D)+log D).

Take selected depths d_i=i+D_0 for sufficiently large D_0, using this
construction with D=d_(i+1) between them. Successive selected-anchor
scores drop by 5d_i-Q_i>0. All internal anchors are dominated by the next
selected one, and the selected scores tend to minus infinity. Hence
future maxima are attained and precisely the selected anchors are pd
anchors. Inside a selected run, a point of remaining depth a is pd exactly
when 5a>=Q_i. Since Q_i tends to infinity, every sufficiently late pd time
has arbitrarily large depth: this is H1 itself, not just growing anchor
depth. Even points in the gaps are dominated by the endpoint as Q_i>0.

The toll estimate gives sigma_i/d_(i+1)->delta. The logarithm of the
packet multiplier 3^(d_i+o_i)/2^(G_i+d_(i+1)) is

    (alpha-1)(d_i+G_i)-1-alpha z_i,

which tends to infinity linearly in d_i. Thus the product of those
multipliers diverges. Within a gap, the construction appends only isolated
zeros between odd runs; an intermediate partial gap has at most O(log d_i)
zeros. The possible loss from those halvings is negligible compared with
the accumulated positive growth. The forward affine multiplier therefore
tends to infinity along the full time axis as well.

**Scope.** This is a formal positional word. It proves sharpness of the
toll estimate under all positional pd restrictions; it does not rule out
stronger bounds using integrality of one original seed.
