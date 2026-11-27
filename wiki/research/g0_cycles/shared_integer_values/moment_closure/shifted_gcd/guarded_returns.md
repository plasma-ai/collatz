---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/guarded_returns
title: "Guarded cyclic returns and signed-shadow transition bounds"
desc: "A low-level cross-section, local finite exponent lists, exact failures of three-class closure, and the open rank on whole ordinary returns."
tags: []
sources: []
created: 2026-10-28T00:02:01Z
updated: 2026-10-28T03:26:10Z
---

# Guarded cyclic returns and signed-shadow transition bounds

***

The global shifted-gcd bound remains open. This argument acts on the crossing
branch in the ordinary cell (delta,d)=(3,5), keeping both exact numerator paths
and their common input. Its starting set is

    R={S(5,8048),S(5,10472),S(5,11176)},
    S(l,a)=(u,8^l*u-a),        n(u)=14u-5.

The [[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/shadow_boundary_rank|preceding complete partitions]] leave 98 exact 90-bit cylinders at these roots: 36,25,37 respectively. They do not cover the other sixteen fifth-level roots, higher levels, or other cells. The present results retain those gaps.

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/complete_return_components|The complete-component continuation]]
excludes internal periodic itineraries in an 834-state component containing
S(5,11176) and a five-state component. It retains an exact 118-row root
return and two dual refutations of global affine state-bound templates.
External excursions remain open; this is not a global root exclusion.

## The exact interface and the revised sketch

An allowed row is

    2^(1+3k) F(u)=3u+5(8^k-1)/7,       k>=0.

It is the ordinary physical row (3n+5)/2^e with its exact exponent
e=1+3k. A strict crossing has
5(8^l-1)<21a and 14a<5(8^l-1). A canonical signature repeatedly strips
(l,a) to (l-2,(a-15)/64) when l>=2 and a=15 modulo 64, and orients
level zero with its smaller value first. This uses F(64v-15)=F(v).
The changed predecessor need not be on the original cycle. Its successor
and all subsequent values agree with those of the replaced path.

The available implication chain is:

1. Complete ordinary covers give exact paired transitions, rejecting leaves
   and eventual-coalescence consumers. The latter exclude distinct phases of
   one primitive cycle. [[theory/g0_cycles/shifted_gcd/L2766_coalescing_sibling_closure/_index|L2766 supplies the retained 59-state consumers and their high-sibling lifts]].
2. [[theory/g0_cycles/shifted_gcd/L2767_bounded_expanding_component/_index|L2767 adds a bounded-pair consumer with an increasing integer potential]]. Such a consumer is valid for cycles even though it does not exclude unbounded paths.
3. [[theory/g0_cycles/shifted_gcd/L2768_low_level_cross_section/_index|L2768 forces any later crossing through canonical level zero or one]]. Its offset is not bounded. A pair of phases of one cycle has periodic raw and canonical signatures, so it has a finite return to its starting signature.
4. [[theory/g0_cycles/shifted_gcd/L2769_signed_shadow_jump_bound/_index|L2769 bounds each local exponent jump when its signed shadow has an explicit rejection]]. The resulting common-input congruences give finite necessary successor lists. They need no arbitrary exponent cutoff at those states.
5. **[GAP R]** Prove a well-founded rank, or an incompatible ordinary closing
   equality, for every complete return to an original root after the proved
   consumers are absorbed. Intermediate crossings may belong to new classes.
   The exact carry-state excursions and their domains remain uncontrolled.

If step 5 gave strict descent of the original physical maximum, cyclic
periodicity would contradict it. An infinite walk escaping every finite
signature set is not a cycle, but this observation alone does not bound
finite excursions that return. The local successor lists do not form a
proved finite closed graph.

## Forced reductions and a bounded expanding component

The 21 complete covers in `evidence/assets/forced_return_covers.json` give
these chains whenever a pair continues without hitting a certified consumer:

    (5,8048) -> (5,12072) -> (6,100028) -> (6,150042) -> (7,880423)
      -> (6,165079) -> (5,30952) -> (6,128348) -> (6,192522) -> (4,4512)
      -> (4,6768) -> (6,102312) -> (7,808828) -> (8,6456122),
    (5,10472) -> (5,15708) -> (5,23562) -> (5,12072),
    (5,11176) -> (5,16764) -> (6,107066) -> (6,160599) -> (8,6010272)
      -> (9,50958448).

The original two heads remain open. These are reductions, not exclusions.
In particular the permitted levels 5,5,6 are a transient part of a forced
chain; a return rank must allow them.

At A=S(1,-56), B=S(2,-88), complete covers have exactly three internal
maps:

    A -> B: (2187u+4180)/8192,
    A -> A: (177147u+336205)/131072,
    B -> A: 81u/16.

The integer potential u at A and 4u at B strictly increases on every edge.
Bounded pairs must exit, and all exits have the coalescing interface.
This is different from a decreasing rank for all infinite paths.
A decreasing real potential such as 1/W is possible and is not well-founded.
The low-sibling implication

    BCP(l-2,a-15*8^(l-2)) implies BCP(l,a)

is valid for a fixed finite replacement, where BCP means bounded infinite
positive ordinary paths eventually coalesce. Iterating low enlargement in
an unfinished graph cannot assume a uniform bound on the altered values.

## Two return suppliers fail at exact scopes

[[theory/g0_cycles/shifted_gcd/L2770_first_crossing_maximum_descent/_index|L2770 refutes maximum descent between unrestricted first crossings]]. An ordinary pair from S(5,8048) traverses 200 copies of the expanding eleven-row map and reaches S(5,11356) at row 2281. There is no intervening raw strict crossing, and its maximum grows by more than 10^7. The witness passes through the bounded component just absorbed above. It does not refute the guarded return rank or exhibit a cycle.

After that absorption, [[theory/g0_cycles/shifted_gcd/L2771_three_class_crossing_closure/_index|L2771 refutes closure of the next crossing in R]]. Residual cylinder 23 at S(5,8048) reaches S(0,12954) at row 79. After level-zero orientation its boundary path is

    (0,-12954) -> (0,-19431) -> (1,-29144) -> (1,-528).

One branch first crosses at S(6,92583), row 100. Via S(1,-792), three
other branches first cross at S(6,89738), S(6,89658) and S(7,745018),
row 102. All avoid the stated 59-state, terminal, bounded-component,
small-crossing and high-shadow guards. Both paths on each full cylinder
have a smaller physical maximum at that crossing. Thus the obstruction
is the asserted finite class closure, not a demonstrated rank increase.

[[theory/g0_cycles/shifted_gcd/L2772_two_higher_crossing_exclusions/_index|L2772 absorbs the first two new classes]] by complete covers into the strong S(1,4) contraction. The other two have exact forced reductions

    (6,89658) -> (7,789847) -> (7,803456),
    (7,745018) -> (7,1117527) -> (6,209536).

Their heads remain open. Absorbing two newly encountered classes therefore
does not establish closure of the enlarged state set.

The 67-row return from S(5,8048) to S(5,11176) has the complete low-boundary
grammar

    (1,538) -> (1,807) -> (0,-151) -> (1,-224)
      -> (1,-336) -> (1,-504) -> (5,11176).

It is retained with the four new crossing witnesses. Carry C alone does not
decrease on this return: it rises from 5173 to 70861. The full physical
maximum does decrease on its entire ordinary cylinder.

## Signed-shadow finite lists and the remaining state problem

Set C=21a-5(8^l-1), s=v2(C), H=C/2^s when C!=0.
The unequal effective valuation cases have
s=3min(l+k_P,k_Q). Their successor numerators differ by an odd carry H
and a factor 8^j. If the corresponding signed ordinary shadow from -H or
+H first rejects at cumulative exponent sum S, L2769 gives 3j<=S.
The equality case is deliberately retained. If the effective valuations
are equal, l+k_P=k_Q=t and 3t<s, already a finite list.

The two exact congruences in L2769 then recover the shared ordinary input
cylinder for every candidate pair of exponents. No independent choice of
the two path values is made. This is a conditional local theorem:
unresolved shadows leave an open exponent family. The signed fixed point
-5 has exponent one and cannot be counted as a rejection.

The retained graph has 1500 states, including 1059 complete local successor
lists and 441 certified consumers. Its 1056 requested signed shadows all
have explicit rejecting paths. There remain 270 unexpanded target states.
The evidence checks the local lists, every shadow, the exact frontier, and
the consumers; it does not declare that frontier empty. Canonical levels
reach 27 and offsets reach 81 bits, so no small fixed class alphabet has
been established.

For fixed level-zero difference h=2^v*d, the first unequal split after t
equal rows has 0<=t<=v, t=v modulo three, and odd parameter 3^t*d.
The relevant shadows are +/-21*3^t*d. For the 73 retained differences
these produce 40 odd parameters and 80 rejected signed shadows, with
cumulative exponent at most thirteen. This verifies the finite local
construction, not a theorem that all possible shadows reject.

The partial graph contains a 33-state directed circuit with return at
S(4,66106)

    R(u)=(5559060566555523/154742504910672534362390528)u
         +1248714353978922068509097295/77371252455336267181195264.

Its fixed point is
499485741591568827403638918/30948500981022694759167001<17.
Positive ordinary input at that signature requires u>=17, and the slope
is between zero and one. Each complete traversal strictly decreases u.
This excludes an infinite walk confined to the recorded circuit. Excursions
through the 270 unexpanded targets could enlarge a recurrent component;
the local circuit rank does not control them.

## Ordinary predecessors do not supply bounded closure

[[theory/g0_cycles/shifted_gcd/L2773_predecessor_residue_core/_index|L2773 proves the necessary residue set A={0,2,3,8} modulo nine]], its forward invariance, and the existence of arbitrarily large positive ordinary predecessors in A. Both 102-row counterexamples can be chosen to lie in A throughout and to remain coprime to five. They then admit infinite positive ordinary pasts while retaining their new crossing targets. Independent positive pasts cannot replace a single bounded closing history.

Reducing both predecessors to minimal siblings and using a finite low-sibling
transfer gives the following necessary bounded-pair states:

| Original root | Necessary predecessor boundary |
|---|---|
| S(5,8048) | S(1,-19489) |
| S(5,10472) | S(1,-6561) |
| S(5,11176), u=0 modulo three | S(0,-2808) |
| S(5,11176), u=2 modulo three | S(0,-351) |

Each replacement has the actual cycle's future after one row; it need not
be a cycle phase itself. Each complete retained cover has a branch returning
to its original root. Thus the reduction is valid but does not exclude the
roots. Applying a same-orbit lag equation to such a replacement before its
shared successor would add an unproved premise.

## Endpoint height and the retained closing divisor

For a j-row word with F^j(u)=(3^j*u+c)/2^E, a true same-orbit relation
F^j(u)=8^l*u-a requires

    D*u=N,       D=2^(E+3l)-3^j,       N=a*2^E+c.

[[theory/g0_cycles/shifted_gcd/L2774_twisted_endpoint_height_bound/_index|L2774 refutes the relaxed small bound on the starting endpoint]]. The rational word P,4^163,1^763 has j=959, E=1505, starting u between 2^436 and 2^437, all values above 26, and the exact retained 90-bit paired prefix. It is not ordinary. The logarithmic product identity controls a segment minimum; dropping accumulated forcing does not control its endpoint.

There is an exact repair that retains integrality for a specified grammar.
For P,4^h,1^t with h,t>=1, write p=|P| and
F^p(u)=(3^p*u+C_P)/2^EP. Put

    A=13*3^p*a+8^l*(13*C_P-5*2^EP),
    X=A*2^t+5*3^(p+t),       E=EP+4h+t.

The exponent-four affine map has fixed point 5/13, while exponent one
multiplies U by 3/2. Composing these two blocks with P and collecting
their constants gives the exact identity

    13*3^p*N-(5*2^EP-13*C_P)*D = 2^(E-t)*X.

D is odd, so D|N implies D|X. Since t>=1, X is odd and nonzero. For
the exact rational countermodel, D has 1514 bits, X has 1264 bits, and
0<X<D. This rules out its ordinary integrality using the whole closing
divisor. With rho=(3^p/2^EP)*(3/16)^h*(3/2)^t/8^l, any integral
member with D>0 must satisfy

    1-rho <= |A|/(8^l*2^EP*16^h) + 5*rho/3^h.

This is a grammar-dependent necessary near-resonance inequality. Extending
it to actual unbounded return families remains open. Imposing a fixed run
grammar on arbitrary paths would simply move the missing premise.

The ordinary minimum is at least four in U: U=1 and U=3 have forbidden
next rows, and U=2 reaches U=3. Hence a same-cycle crossing after j rows
satisfies 2^(E+3l)*51^j<158^j. This bounds a finite lag search's exponent
budget; it does not bound arbitrary lag. No larger census is the proposed
replacement for the missing uniform return argument.

## Other tested limitations and controls

The primitive rational word 1^8,4,4 in this cell has exactly one geometric
crossing, with level one and offset 1140/499. Its U values are nonordinary.
It refutes a geometry-only assertion that two crossings must share a phase;
an additional ordinary-integrality supplier remains unproved.

The scalar entropy comparison 2H(13/60)<(33/20)ln2, where
H(mu)=(1+mu)ln(1+mu)-mu ln(mu), has an exact rational enclosure in the
replay. It is not an intersection or emptiness theorem. The rational periodic
pair (120/13,180/13) at S(1,60), with words (1,1,1,4,1) and
(1,1,4,1,1), is an explicit nonordinary control at mean exponent 8/5.
Neither a sign of a heuristic dimension nor bit-depth growth in unfinished
cylinders proves a barrier to a cyclic return argument.

All formulas use multiplier three, positive offset five, and the specified
permitted alphabet. The unit boundary, denominator-13 and denominator-47
near-controls, q5 word (1,1,3) at ratio 3/5, offset-five and offset-59
clearings, and sign- and multiplier-changed cycles retain their stated
outcomes in the shared replay. The path
169 ->32 ->48 ->72 ->108 ->162 ->243 is still nonclosed and has a
forbidden next exponent. Ordinary boundedness is used only where supplied;
rational controls and unrelated positive paths are not promoted to one cycle.

## Remaining implication and scope

The next useful construction is a symbolic family of entire first returns
to an original root, with the exact ordinary domain and closing equation,
allowing the new intermediate heads. Its initial tests remain unrefuted:
every retained unabsorbed crossing return decreases the full maximum, and
the recorded recurrent circuit contracts below its ordinary input domain.
Uniform control of excursions is missing. Increasing the graph-size or bit
cap alone supplies no such control.

The other sixteen fifth-level roots, higher crossings and other cells,
the arbitrary mixed-return divisor of L2761 beyond its necessary length
floor, and the ordinary crossing-free height bridge remain open. The
integer cells, including the q=1 scope of L2763, are not discarded.
The global bound is not proved or refuted by these returns.

Your result supplies only the precise link below, not all of L526.
A proof of G<=2q would exclude the L2180 all-phase class with q<M and
minimum greater than one. The further bridge covering every hypothetical
ordinary cycle remains open. The supplied partial links here are the local
signed-shadow bound, its exact failed finite-closure suppliers, and the two
new higher crossing exclusions. All have author standing only.
