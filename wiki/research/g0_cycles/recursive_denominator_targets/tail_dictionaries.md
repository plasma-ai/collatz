---
name: research/g0_cycles/recursive_denominator_targets/tail_dictionaries
desc: "Balanced-cycle dictionary normal forms, exact admission conditions and bounded repair failures."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/recursive_denominator_targets/tail_dictionaries

***

[[theory/g0_cycles/L9044_uniform_tail_balanced_rigidity/_index|Uniform-tail rigidity]] shows why a fixed map with at
most one coefficient factor five cannot admit a wrong-class unbounded
tail. Its eventual balanced-cycle normal form also gives a constructive
search language. [[theory/g0_cycles/L9046_balanced_core_substitution/_index|Balanced-core substitution]] supplies exact
conditional identities for arbitrary one-run lengths when two-runs are
divisible by the core length. Admission still belongs to one entire source.

## Exact admission invariance


Suppose a fixed dictionary on a block alphabet has

    gamma N(image u)=alpha N(u)+beta D(u)

for each generator. For a prime p|gamma with p not dividing alpha and
p prime to six, c=-beta/alpha mod p is a fixed point of every source
block map modulo p. All maps have unit slope, so x=c at one boundary
of a source cycle iff it holds at every boundary. If some source block
map is not the identity modulo p, its fixed point is unique, and every
such denominator-p dictionary on that entire alphabet must use that
same class. If the complete D is prime to p, the source identity itself
already forces x=c for an ordinary source.

The words 'prime' and 'some map is not the identity' matter. For composite
q a nonidentity affine map can have several fixed points. On an alphabet
whose block maps are all identity modulo p, no common unique class is
forced. A uniqueness claim without these hypotheses is false.

## Five-class and composite counterexamples

For u=S_4=112222, N=1105,D=295. Its path map is identity modulo five.
Let t=111124, with N_t=697. For k=0,1,2,3,

    5N_t=(44+59k)N+(-153-221k)D.

The admission classes are respectively 2,3,0,1. The additional target
111115 has N_t=665 and

    5N_t=54N-191D,

whose class is 4. These are five genuine same-cell dictionaries on the
same source alphabet, and each target is nonbinary. They compose on
powers of u. Their algebra covers all five classes, refuting the
unrestricted no-cover inference; this is not an existence assertion for
an ordinary cycle with source word u.

As a separate composite-modulus counterexample,

    35 N(111115)=24 N(u)-11D(u).

Modulo 35 the source map is x->11x+10, which is nonidentity and has the
five fixed points 6,13,20,27,34. The uniqueness assertion as stated for
an arbitrary q prime to six is false.



## Balanced-core compiler: finite scope

For Q=1 or Q=5 the primitive Z is simply 2 by the balanced-cycle
classification already proved. The 25 cycle supplies Z=1232 instead.
The compiler first test takes P=11, h=0 or 4, every positive RQ with
length 2+h and total 2+2h, all cuts into R,Q, and all four rotations of
1232. Retaining admission classes other than one modulo five gives
2598 distinct maps, all with non-six denominator 25.
All admit class 4 mod 5, and collectively all five lifts of that class
modulo 25. Their two coefficient identities are exact for every m.
The tested extensions n=16+j through 35 show only j=0, not other tail
phases. On the complete double-one residual these maps have twenty
literal outputs at its rotations but none preserves its full G=5.



## A fixed-map obstruction and a bounded adaptive repair

[[theory/g0_cycles/L9047_resonant_group_map_classification/_index|The complete all-rational classification]] uses all eight
groups of total two-count four. Its fifteen maps consist of five rotations
and ten conditional class-one maps. There is no restriction on candidate
rational denominators in that finite theorem. It does not cover dictionaries
selected from a complete source or defined on a proper source sublanguage.

The specified adaptive repair fixes slope 22/25 and permits boundary maps
(22x+beta)/25 with integral beta. The two exponential coefficients in
the uniform-tail theorem's eventual word form are matched to
S_{4m+h}, h=0,...,7, with every possible RQ at those counts and the four
25-cycle phases. There are 22 distinct certified edges on 17 translations;
all carry the actual mod-25 source residue correctly. The only closed
cycle is the beta=-3 loop for four-divisible tails. Pruning for every tail
residue removes all states in two rounds. This is an exact failure of
that specified first repair, not a barrier to all changing-state maps.



The unsuccessful adaptive test keeps the balanced-core idea alive only
outside its stated slope, translation, phase and prefix/suffix bounds.
No broader adaptive coverage is claimed. The source-size method has a
different opening: ordinary integrality bounds the allowable tail length
for each fixed prefix, so its domain need not contain the unbounded tails
used by the rigidity theorem.
