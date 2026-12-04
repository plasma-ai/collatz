---
name: research/record_depth_duality/annular_cycles/digit_graphs
desc: |
  Balanced native U/V digits and their exact two-endpoint graph share one integer parameter; marginal densities cannot price the last original source.
tags: []
sources: []
created: 2026-10-28T06:00:00Z
updated: 2026-10-28T06:00:00Z
---

# research/record_depth_duality/annular_cycles/digit_graphs

***

The native maps are supplied by
[[theory/models_computation/L7972_native_a_return_maps/_index|L7972]],
and their true phase and open lifetime RET are stated in
[[research/record_depth_duality/annular_cycles/induced_returns|the induced-return account]].
The identities here are author-recorded; no logarithmic lifetime or
independent verification is claimed.

## Balanced digits and inverse rules

For balanced rho in[-4,4] and r in[-13,13],

    U(9m+rho)=8m+rho,             |rho|<=2;
    V(27m+r)=32m+r+j(r),         r not in{+-3,+-9}.

Here j=0 for |r|<=2, j=sign(r) for4<=|r|<=7, and j=2 sign(r)
for8<=|r|<=13. To check this, use9U=8z+eta with eta in[-2,2],
and27V=32z+delta with delta in{4a+3b:-2<=a,b<=2}. The first
congruence forces eta=rho; the second forces delta=-5r modulo27.
Its23 allowed digits have distinct residues modulo27 and modulo32;
the five U digits are distinct modulo9 and8. Thus each map and inverse
is a partial injection.

Inverse U permits outputs0,1,2,6,7 modulo8. Inverse V permits

    0,1,2,5,6,7,8,10,12,13,14,15,17,18,19,20,22,24,25,26,27,30,31

modulo32. For an allowed output y the unique input is(qy-c)/p,
where c is the unique digit congruent to qy modulo p.

## One ordered graph, not two independent sieves

Fix a true phase word with u U's and v V's. Its composite is

    Qy=Pz+C, P=8^u32^v, Q=9^u27^v.

Each ordered correction history updates(P,Q,C) to(pP,qQ,pC+cQ).
There are S=5^u23^v histories, with distinct source residues
r=-C/P modulo Q. Reducing at the first step fixes the first digit;
peeling steps proves uniqueness. Reverse peeling likewise proves that
their terminal residues C/Q modulo P are distinct. Choose0<=r<Q and
y_r=(Pr+C)/Q. The full integer graph for that history is

    (z,y)=(r+Qh,y_r+Ph), h in Z.                 (GRAPH)

All intermediate guards are preserved along this line, since the
denominators of every prefix divide Q. The inverse digit description
recovers the SAME history and SAME h. It cannot give an independent
density saving. U's actual source density remains5/9, not(5/9)(5/8).
For UVUV the complete graph has P=65536,Q=59049,S=13225 in both
descriptions. The exact checker exhausts these histories.

This refutes only multiplication of the marginal densities. A
phase-sensitive estimate on the graph inside a short original-source
window is not ruled out.

## Exact source obligation

Define mu(n) as the least z>=3 from which SOME true initial phase permits
n successful returns. RET is equivalent, up to integer endpoint
conventions, to an exponential lower bound on mu(n). It is not a bound
on the least positive member of every class:1 and2 are permanent common
fixed points. Anchored mu_c and H_c keep their weaker fixed-phase scope.
Each finite n has off-core positive realizers by translating a core
history by Q. This does not select one integer surviving every n.

The [[research/record_depth_duality/annular_cycles/correction_memory|ordered native defect polynomial]]
still needs a cumulative price preserving phase, guards, signed refunds
and the coalescence branch. GRAPH gives its exact fixed-source interface;
it supplies no coverage theorem for wide paths or original Collatz FAST.

Nor does a short algorithmic recipe supply fixed phase memory. Given m,
take two equal anchored factors of length m+1, set all corrections to0
except the later factor's final correction1, and choose the single source
(-C P^(-1) mod Q)+Q. All intermediate native guards hold. For m=4,
source345191655699 has the factor UVUVU at correction indices4 and9,
with different corrections. The tested m=64 example uses87 letters
and a333-bit source. This extends the explicit interpretation of the
held finite-memory obstruction; source bit length grows with m, so it
does not refute a quantitative source-size bound or source-dependent
eventual memory on an infinite path.

The [[research/record_depth_duality/evidence/_index|portable evidence]]
tests all signed inputs in[-1000,1000], all histories for actual phase
factors of lengths1..4, inverse recovery, and seven complete positive
source-memory families. Finite minima and their slopes establish no
eventual lifetime law.
