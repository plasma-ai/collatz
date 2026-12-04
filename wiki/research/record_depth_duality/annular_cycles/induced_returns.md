---
name: research/record_depth_duality/annular_cycles/induced_returns
desc: |
  Exact deterministic A-return gaps, full triple masks, the unconfined lifetime supplier, and failed local repairs.
tags: []
sources: []
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:10:00Z
---

# research/record_depth_duality/annular_cycles/induced_returns

***

The open supplier is a logarithmic bound in the original integer for a
single deterministic gap driven by its actual phase. This is a smaller
operator description, not a proved reduction in difficulty. It would
supply a confined triple estimate; original-endpoint coverage and FAST
remain distinct gaps in the
[[research/record_depth_duality/_index|complete record-depth sketch]].

## Exact operator and open estimate

[[theory/models_computation/L7972_native_a_return_maps/_index|L7972]]
proves that at successive A boundaries a pair gap2z follows one of

    U=BA: 9z'=8z+eta, eta in {-2,-1,0,1,2};
    V=BBA: 27z'=32z+delta, delta in {4a+3b: -2<=a,b<=2}.

Each is a strictly increasing partial integer map. U permits residues
0,1,2,7,8 modulo9; V excludes3,9,18,24 modulo27. The common fixed
core is0,+/-1,+/-2, and a source z>=3 cannot enter it. Its phase
starts in [1,4/3), selects V below9/8 and U otherwise, and changes
by32/27 or8/9. The anchored original word first reads BBA, so its
actual entering phase is32/27; it must not be reset at later scales.

Define H(M) as the supremum of successful returns over all integer
sources3<=z_0<=M and all true phases, without intermediate confinement.
The desired estimate is

    [RET] H(M)<=C0+C1 log(M+2), with effective constants.

H_c restricts the phase to32/27. Both estimates are open. In particular
qualitative termination of an unrestricted off-core trajectory is open.
A source parameter here is an ordinary integer gap, not a lower-base
residue chosen anew at each return.

For a triple, pairwise existence is insufficient. The true common-base
mask has19/81 U classes and349/729 V classes. Requiring pairwise
survival plus additivity gives19 and367 classes, with18 false V
admissions retained in L7972's proof. The pivotal false admission is
(1,2), whose pair gaps are both fixed but whose native triple fails V.
Every three returns contain V. Consequently L7972 proves

    T3(M)<=3H(floor(M/2))+12,

and the anchored version with H_c. RET is a sufficient supplier for
T3L, not an equivalence with it or with boundedness. Applying the
[[research/record_depth_duality/annular_cycles/relative_paths|triple-to-gap consumers]]
or [[research/record_depth_duality/annular_cycles/anchored_windows|exceptional-cut windows]]
still keeps their own hypotheses and original source. LONG/V, wide
coverage, D and coefficient-three FAST are not discharged.

## Exact first tests

The evidence compares all pair and triple residue classes against literal
native paths, including multiplicities. For the anchored phase, all
sources3..M die at return65 for M=96,384,1536,6144,24576,98304;
the last source is16, at state18 before death. For every phase, all
sources3..M die at return70 for M=24,96,384,1536, with a surviving
path of69 successful returns. These tests use no height pruning.

All-phase tests retain an initial rational interval, its exact pure
multiplier, and images of the original sources. Splitting at9/(8a),
where a is the multiplier, gives exact cylinders; only undefined
integer transitions and empty source sets are discarded. Finite maxima
and plateaus do not establish or refute an eventual logarithmic law.

## Failed local replacements

The anchored first returns U,V,U send9->8->10->9 although their
pure multiplier is2048/2187<1. Strict descent on every contracting
critical segment is false. This is a gap return, not a Collatz cycle;
periodically repeating UVU is not the irrational critical driver.

Distinct native correction histories can coalesce. The absolute triples
(12,22,76) and(22,32,86) start with offsets(10,64). Through BBA
the first passes through(13,85), then(18,114), then(12,76);
the second passes through(14,86), then the same final two states.
Thus differing local histories do not force a positive endpoint cost.

For even h>=2, z=(7+9*3^h)/8 satisfies U(z)=1+3^h, while
v3(z-1)=0, v3(z-2)=2 and v3((U(z)-1)(U(z)-2))=h. A local
valuation refund is unbounded, but log z grows with h: this does not
refute a cumulative lifetime bound. The stronger precise obstruction
[[theory/models_computation/L7973_local_return_potential_obstruction/_index|L7973]]
rules out log size plus arbitrary coefficients of v_3,v_2 and bounded
memory as a uniformly decreasing local potential. Nonlocal information
is still available to a possible proof.

Even common-domain commutation fails in both directions. Reading left
to right, UV sends8 to8 while VU sends8 to9; at29 the endpoints
are31 and30. The complete modulus243 calculation has49 equal classes
and eight of each nonzero sign. Translation by243 changes both final
values by256. The native component6..10 also contains cycles
7 U6 V7 and8 V10 U9 U8, of V frequencies1/2 and1/3. A component
therefore has no unique cycle frequency. Neither cycle is the infinite
critical driver.

The repair retains the entire original-source domain and true phase
cylinder under [[research/record_depth_duality/annular_cycles/return_rank|first-return rank loss]].
Its finite termination argument is proved from a published source;
the native arithmetic rate remains the open input.

## Controls and integrality

These generic relative maps have no sign parameter. The native3x-1
cycles with minima1,5,17 have backward exponent periods(1),(2,1),
(4,1,1,2,1,1,1). Such finite periodic means cannot equal log2(3),
so these cycles do not contradict the infinite critical-driver theorem.
CUT's minimum is a gap-cycle minimum, not a forward Collatz minimum.
A boundedness conclusion in any case permits cycles.

At multiplier five the exponent-three map sends the gap-one pairs
(2,3) and(3,4) to(3,4) and(4,6). The deterministic single-gap
reduction does not transfer. The native cycle1,3,8,4,2,1 remains.
For rational native residues, B(1/5)=3/5>B(2/5)=1/5, so the integer
order argument fails. All these distinctions are local controls; the
whole proof still owes an explicitly coefficient-three FAST input on
one prescribed original positive integer.
