---
name: theory/models_computation/L9632_source_winding_carry_graph/_proof
title: "Argument for L9632"
desc: "Local valuations give every native edge; finite directed cycles give exactly the accepted source-winding edits."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Argument for L9632

***

Let e_i be the literal parity of x_i, with indices modulo p. A vertex
can be written y=x_i-2h, where h is a positive integer and y>0. Since
the retained bit agrees with y, its actual next value is

    z=T_d(y)=x_(i+1)-3^e_i h.

The source is an ordinary integer cycle. Thus this z is an actual
positive integer, not an independently assigned residue.

## Complete local arithmetic

The two-letter word J=01 has affine form

    J(z)=2d+(3/4)(z-2d).

Put b=z-2d. For b nonzero, its r-fold endpoint is

    v=2d+3^r*b/4^r.

As 3 is odd, v is integral exactly when 4^r divides b. This gives the
complete finite range 0<=r<=floor(v_2(abs(b))/2). It also pays every
native intermediate parity. If another J remains, the current endpoint
is 2d modulo 4, hence 2 modulo 4; its even half is odd, so the two
letters are literally 01. Induction pays all r copies. Filter the
endpoint by the next vertex's parity, positivity and upper bound.

Equivalently, setting h'=(x_(i+1)-v)/2 gives the coupled integer row

    2*4^r h'=(4^r-3^r)(x_(i+1)-2d)+3^(r+e_i) h.

Every x_i is fixed by the complete source. None of these rows permits
independent choices of source residues or omission of part of a divisor.

The exceptional b=0 is the fixed J point 2d. Every closed native orbit
meeting d or 2d is the terminal cycle {d,2d}. Since each inserted J
adds two letters and one odd letter, it adds zero excess. An edit of
w^n has excess nE>0 and therefore cannot enter that terminal cycle.
Removing terminal vertices and transitions, including b=0, loses no
accepted output and removes the only infinite local r range.

## Every phase is below the source maximum

Initially 0<y<x_i. The retained affine branch is strictly increasing,
so 0<z<x_(i+1). Every J endpoint is between z and 2d, both strictly
inside (0,x_(i+1)) by min x_i>2d. Each inserted half phase is positive
and smaller than its preceding endpoint. Hence all retained, inserted
and boundary phases are strictly between 0 and M.

This argument applies to the actual offset d. Dividing an integral native
source by d does not supply an ordinary unit source.

## Closed graph walks and source windings

Every edge advances the phase index by one. A directed cycle consequently
has np original-letter edges for a positive integer n. Concatenating the
literal edge words gives a native positive integer cycle of displayed
length np+2R and odd count nk+R, where R is the total insertion count.
Its excess is nE>0, so it is nonterminal. Writing its affine data as
Q',A',S' and its starting vertex label as Y gives

    (Q'-A')Y=d S'.

This is the entire target divisor. Positivity of d,S',Y also gives
Q'>A'. The phase-cap argument covers every intermediate output value.

Conversely, take a pointwise-lower native pure-J edit of any w^n. At
each retained original letter it supplies a vertex. The literal
arithmetic just proved puts each intervening segment among the graph's
edges. The edit supplies a closed walk, and a finite closed walk
contains a directed cycle. This proves the asserted equivalence.

If a graph cycle had R=0, its deficits would obey
h'=(3^e_i/2)h at each edge. After n source windings,
h_after=(3^k/2^p)^n h_before. Source positivity gives 3^k<2^p, so
this cannot close at positive h. Thus R>0 and displayed length
strictly increases over np. The output's least period is unconstrained.

## Complete finite range

For each phase there are floor((x_i-1)/2) positive lower labels of the
same parity. Exactly one of d,2d has that parity and lies in the range.
This proves the vertex count N. A simple directed cycle has at most N
edges, so n<=floor(N/p). Since 1<=z<=M-1, one has
0<abs(z-2d)<=B=max(2d-1,M-2d-1) on each retained edge. Therefore
4^r<=B and r<=floor(log_4 B). Summing over at most N edges gives
the displayed-length bound. No claimed running-time bound is implicit
when the source labels are large.

## Exact finite witnesses

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/evidence/_index|re-runnable evidence]] constructs every
vertex and every edge at the two stated inputs, using the proven full
local range. Source phases are independently checked under literal T_d.
Deleting sinks either empties the graph or leaves a closed component.
In the acyclic case the deletion ranks are checked to decrease strictly
on every generated edge, certifying the complete negative result.

For w=11100,d=235 the source is
(893,1457,2303,3572,1786). The graph has 4997 vertices and 3322 edges;
49 vertices survive sink deletion. A cycle inserts one J after the
third original letter and yields the target in the statement, with
maximum 1790<3572 and full divisor 47. Its retained deficits are
(264,396,594,1056,528). Every displayed target parity is checked.

For w=0101011011011,d=233 the source phases are
(6418,3209,4930,2465,3814,1907,2977,4582,2291,3553,5446,2723,4201).
All 24236 vertices are deleted; there are 16128 edges and the largest
rank is 15. This certifies absence at every insertion count and source
winding in this edit class, not merely up to a target period.

Neither finite result proves or refutes universal unit-source
nonemptiness. At d=1, a hypothetical nonterminal source would meet the
theorem's assumptions, but its graph has not been shown nonempty.
