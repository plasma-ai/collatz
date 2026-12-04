---
name: theory/models_computation/ordered_phase_cover/L11026_affine_return_monodromy/_proof
desc: Full-word return composition and the invariant slope product obstructing affine descent in odd period.
tags: []
sources: []
created: 2026-10-29T13:17:22Z
updated: 2026-10-29T13:17:22Z
---

# theory/models_computation/ordered_phase_cover/L11026_affine_return_monodromy/_proof

***

For a native word a_0,...,a_(r-1), partition its cyclic positions into
k consecutive nonempty arcs. On an arc of length tau and exponent
sum B, direct composition gives

    2^B x_next=3^tau x+c_arc,
    c_arc=sum_(j=0..tau-1)3^(tau-1-j)2^(a_0+...+a_(j-1)).

Composing the arcs once composes the same original r maps. Hence
their total exponent is A, total three-adic degree is r, conductor
is D=2^A-3^r, and composed numerator is the original cyclic C_i at
the chosen cut. All selected rational phases keep their original
reduced denominator. In a general native map mx+c the same calculation
uses m^tau and c times the analogous sum; it preserves the controls.

Suppose there are invertible affine changes H_j(x)=u_j x+v_j,
u_j nonzero, cyclic in j, intertwining these return maps F_j with
k ordinary maps G_j(z)=(3z+1)/2^(b_j):

    H_(j+1) composed with F_j = G_j composed with H_j.

Comparing slopes and multiplying over the cycle cancels all u_j:

    3^r/2^A = product_j slope(F_j)
             = product_j slope(G_j) = 3^k/2^(sum b_j).

Unique factorization gives r=k and A=sum b_j. Thus k<r is impossible
under this affine intertwining hypothesis, even with phase-dependent
coordinate changes. Merely assigning new numbers to finitely many
phase points is not an intertwining of the affine maps and is not
covered by this argument. Nor does the argument exclude a different,
nonlinear construction of a smaller ordinary cycle.

Selecting x_i<3h, h=min x_i, gives a nonempty return set for every
complete positive profile. It is useful as an all-height object but
does not turn its offsets c_arc into 1. On the retained wide word
it selects 13 phases with return times 1,2,11,281; on the prime word
it selects seven phases with return times 1,2,299. Every selected
phase and every native numerator remains rational with the original
proper denominator. No rational floor is used.

The [[research/models_computation/ordered_phase_cover/joint_majorants|band return calculation]]
also shows why grouping native series at these returns does not by
itself reduce their free-bit count. An ordinary descent would need
every new phase to be a positive odd integer and every new equation
to have the original unit offset. Neither this grouping nor the
slope invariant supplies such a construction.

The proof is author-recorded. The shared exact evidence replays the
return compositions for both full long words, rational 19/5 and 5/7,
the terminal cycle, and all four native control cycles. No independent
review or ordinary-cycle exclusion is asserted.
