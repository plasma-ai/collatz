---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/exact_boundaries
desc: "Complete source and target boundary equations, exact finite exchange failures, and the open ordinary integer selector."
tags: []
sources: []
created: 2026-10-28T19:10:21Z
updated: 2026-10-28T19:10:21Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/exact_boundaries

Target: L526 through the strict primitive-rank consumer in [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/_index|the conditional cycle-exclusion sketch]].
These are author derivations. No ordinary source is constructed or excluded
by a finite test, and no independent or K standing is asserted.

## Complete source and target boundary equations

Let a mixed positive ordinary binary source have word e, length K, total A,
b=A-K twos and O=2K-A ones. Its determinant is D=2^A-3^K>0.
Choose as free edges every old one and either no old two or one old two.
In cyclic order, let ell_j be the number of nonfree edges immediately
before free edge j, and let delta_j be zero at an old-one free edge and
one at the retained old-two edge. A block therefore consists of ell_j
old twos followed by its free edge. Indices below are cyclic.

At the start of source block j define

    v_j=(x_j-1)/2^(2ell_j+1).

Every v_j is a positive integer. It is odd when delta_j=0, and is
divisible by four when delta_j=1. The complete source equations are

    3^(ell_j+1)v_j + (1-delta_j)
      = 2^(2ell_(j+1)+1+delta_j)v_(j+1).             (B1)

Indeed a source-two row sends x-1 to 3(x-1)/4. At a following source
one, v_2(x-1)=1; at a following source two, v_2(x-1)>=3. Transport
through ell_j twos gives exactly the asserted divisibility and parity.
The last source-one row sends x-1 to 3(x-1)/2+1; a last source-two
row sends it to 3(x-1)/4. Substituting gives (B1), including the seam.
Conversely these equations and parity reconstruct the prescribed binary
source, so no local or separate-source relaxation has been introduced.

For the target, fix exponent one at every nonfree edge and write its
free exponent as 1+k_j, with k_j>=0. Same totals mean sum k_j=b.
Set

    u_j=(y_j+1)/2^(ell_j+1).

The target is a positive ordinary cycle exactly when positive integers u_j
and nonnegative integers k_j of that total satisfy

    3^(ell_j+1)u_j + 2^k_j-1
      = 2^(k_j+ell_(j+1)+1)u_(j+1).                (B2)

For necessity, a target-one row sends y+1 to 3(y+1)/2. Oddness at
the end of the forced run makes 2^(ell_j+1) divide y_j+1. At its end,
the odd value is 2*3^ell_j*u_j-1. Applying the free step gives (B2).
For sufficiency, reconstruct each forced-run value as

    y_(j,i)=3^i*2^(ell_j+1-i)*u_j-1,  0<=i<=ell_j.

These are positive odd integers. Every nonfinal row has exact valuation
one. Equation (B2) says that the final numerator equals
2^(k_j+1) times the next positive odd boundary, so its valuation is
exactly k_j+1. All blocks and the final seam close.

The number of variables is O, or O+1 after one old exit is freed. The
product of the powers of two in (B2) is 2^A and that of the powers of
three is 3^K. Hence the coefficient determinant is, up to sign, the
original D. Nothing has replaced full-D admission by a smaller divisor.
For fixed k, the right side forcing 2^k_j-1 is nonnegative and is
positive somewhere. The positive cyclic inverse, since 2^A>3^K,
therefore gives positive rational u. Integrality is the missing property;
when it holds, positivity and literal reconstruction need no extra choice.

There are at most O, or O+1, presented target exits. If this number is
less than b, admission strictly lowers primitive lexicographic rank
(A-K, exits). A proper power lowers the first coordinate; otherwise
the second falls. A<2K excludes a presentation of the trivial cycle.
This uses a globally least source, not a minimum restricted to binary
words: the target may be nonbinary.

The face-size inequality misses no possible ordinary binary source.
For K>=6, the exact inequality 3^12>2^19 implies
2b-K>(2log_2(3)-3)K>1, hence O+1<b. Below six, the only mixed
positive-determinant cells where it can fail are (K,A)=(3,5),(5,8).
Their binary rotation representatives are (1,2,2), (1,1,2,2,2) and
(1,2,1,2,2), with (D,rho)=(5,23),(13,283),(13,319).
None is ordinary. The constant-two source is the base cycle, and the
constant-one source has negative determinant. Thus ordinary binary
selection, if established, covers this whole source class.

The source equations themselves have the same determinant D. The
natural choice

    k_j=ell_(j+1)+delta_j                            (B3)

has sum b and makes the target coefficient matrix identical to the source
matrix. It replaces the source forcing 1-delta_j by 2^k_j-1. An integral
solution to the first forcing does not establish an integral solution to
the second. That is the exact defect in the natural allocation.

There is also an exact deterministic return formulation, without a search
over k at each boundary. Rearrange (B2) as

    3^(ell_j+1)u_j-1
      =2^k_j*(2^(ell_(j+1)+1)u_(j+1)-1).          (B4)

For positive integer u_j, the left side is positive. Its exact binary
valuation fixes k_j. Its odd part must be congruent to -1 modulo
2^(ell_(j+1)+1), and then uniquely fixes u_(j+1). A cyclic return,
every intervening congruence and total valuation b are all required.
This is another complete formulation of target admission, not an
existence argument. The source v_j has not supplied a starting u or a
closed invariant set for these return maps. For changed odd forcing c,
replace both subtracted ones in (B4) by c. The retained nine- and
fifteen-letter witnesses verify the full return, including valuations.

For a positive odd changed forcing c, the formulas replace x-1 by x-c,
y+1 by y+c, the source forcing by c(1-delta_j), and the target forcing
by c(2^k_j-1). Target positivity must then be checked as well. Such tests
do not establish the c=1 selector.

## Natural allocation, exchanges, and their exact failures

The primitive source (1,2,1,2,1,2,2,2,2,2) has K=10,A=17,
D=72023,G=gcd(D,rho)=7 and minimal integer forcing c=10289.
For the seven choices of retained old two, in position order, the natural
target cofactor residues modulo G are 2,4,3,5,6,5,2. Thus none is
admitted. This refutes the forcing-uniform natural allocation, not the
ordinary-only implication from (B1).

The 22 retained empty-complement sources provide a bounded first test:
15 have an admitted natural allocation; allowing one unit of k to move
between two free edges repairs 21. The same one-unit family supplies
strict targets on E29 and E17, where common-phase and strand rounding
fail. Those successes use G=39409 and G=71 respectively, not ordinary D.

The remaining control is

    e=(1,1,2,2,2,2,2,2,2,2,2,2,1,2,2),
    K=15, A=27, D=119868821, G=241, c=497381.

All twelve one-retained-exit faces have 455 allocations. Their admitted
counts, at retained sites 2,3,4,5,6,7,8,9,10,11,13,14, are
2,0,1,1,0,4,1,1,2,1,0,1. Across this complete family, the least number
of unit transfers from a natural allocation is three. Thus a second
unit transfer still does not repair this constructor. At retained site 7,

    free=(0,1,7,12), k_natural=(0,5,5,2), k=(0,4,3,5),
    f=(1,5,1,1,1,1,1,4,1,1,1,1,6,1,1).

The target states are

    (1373647,2309161,232027,596731,1143787,1964371,3195247,
     5041561,976379,1713259,2818579,4476559,6963529,334187,749971).

They satisfy every 3y+c=2^f*y_next and lower primitive rank from
(12,12) to (12,3). The three-transfer minimum is a complete finite
statement for this source. It neither proves unbounded distance nor
provides a uniform three-transfer supplier.

For the nine-letter empty-complement guard, retain site 1 and take
f=(1,2,4,1,1,3,1,1,1), forcing 2617. In the free-edge order
(0,1,2,5), the exact compressed data are

    ell=(3,0,0,2), delta=(0,1,0,0), k=(0,1,3,2),
    v=(143,7100,5325,581), u=(642,26001,20155,1231).

These give a direct complete-row test of (B1)-(B2). The boundary
equations retain an actual paid repair rather than merely a residue
intersection with no reconstructed states.

## Lowest binary digit of the integral shadow

Use the source-paid shadow of [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/poles|the source-paid pole shadows]]:
E=2^b-1, B_i=sum_(h<i)e_h, and

    P=sum_(i:e_i=1)2^(B_i-i),
    V_i=2^i(P+E*P_i),
    P_i=sum_(j<i,e_j=1)2^(B_j-j).

Extracting its lowest binary digit means T_i=2^v_2(V_i), with exponents
f_i=v_2(V_(i+1))-v_2(V_i) and the twisted final term +A.

This word is legal if and only if the source has no cyclically adjacent
ones. To prove it, cut after a two. Let a_t count the ones following
t source twos, 0<=t<b. Before a one at level t, after u earlier ones
at that level,

    P+E*P_i=(a_t-u)2^t + sum_(s>t)a_s2^s + 2^b P_i.

Its valuation is at least t, and equals t exactly when a_t-u is odd.
If a_t is even and positive, its first one drops the valuation to t,
so f<=0. If a_t>=3 is odd, the second one does so. If every a_t is
zero or one, removing its single term moves the lowest digit to the next
occupied level; every such exponent is positive. Old-two edges simply
double V, giving target exponent one. The cyclic seam obeys the same
argument, since the removed prefix is shifted by b levels.

This sharp legality statement is about the constructor, not about
nonexistence of a source. Its legal domain is already the least-source
subclass handled by L2926, whose stated least-source exclusion applies.
Even legality does not preserve admission: the nine-letter guard gives
f=(2,1,3,1,1,4,1,1,1), whose cofactor is nonzero modulo 5.

## Coordinatewise congruence does not repair extraction

One sufficient way to preserve the shadow cofactor would be T=aV+DZ
for an integer vector Z and common scalar a prime to D; for changed
forcing use G instead. But a power of two is a unit modulo the odd
modulus, so every V_i must be a unit. In addition all V_i/V_0 must
belong to the subgroup generated by two. These are necessary conditions
only; they do not enforce the exponent budget or legal cyclic order.

The nine-letter guard has V_3,V_4,V_5 divisible by 5. E29 has no
nonunit coordinate modulo 39409, but V_1/V_0 is outside the power-of-two
subgroup, whose order is 9852. E17 has the same coset failure modulo71,
whose power-of-two subgroup has order35. E10 has a coordinate divisible
by13. Thus neither a common unit rescaling nor arbitrary coordinatewise
multiples of the full admission modulus supplies this lift on these
changed-forcing controls. General integer corrections through Y-3,
equivalently the coupled boundary equations, remain outside this failure.

## Remaining obligation and post-mortem

[GAP B] From the actual c=1 source (B1), including its integer v,
parity, positivity and all cyclic rows, construct nonnegative k of total b
for which (B2) has an integral solution on a strict face. Nonbinary least
sources remain a separate gap. This restricted binary implication has
unknown strict strength; the unrestricted strict-rank supplier is
equivalent to L526 by leastness and vacuity.

The maximum-return alternative is developed in [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/maximum_returns|the maximum-return experiments]].
It allows different clocks and multiple laps, so it uses a globally least
maximum and the target's own literal integer closure. It cannot be silently
substituted for the fixed-count rank proof. The direct larger-pole shadow
repair is classified in [[theory/g0_cycles/L2948_dominating_pole_literal_classification/_index|the direct pole classification]], including common odd
scalar normalization; it supplies positivity but not a new literal target.

The digit and congruence lifts lose necessary information before reaching
the target family. The natural allocation preserves the coefficient
matrix but changes its right-hand side without paying the determinant.
Short transfers repair some controls and provably miss the stated
fifteen-letter case. Increasing a fixed exchange radius is not a proof
strategy. The live next construction is a source-conditioned integer
carry between the free boundaries, using (B1) to choose the entire k
profile and its complete cyclic seam, or to force a closed return of
(B4) with the correct valuation total. The nine- and fifteen-letter
reconstructions are its first tests; they do not supply a uniform theorem.

The modulus-one forcing hypothesis must do additional work: allowing
arbitrary c gives the exact failed natural and short-transfer examples.
The native 3x-1 cycle through5 has D<0 and fails the strict-rank domain;
the other native 3x-1 and 5x+1 controls lie outside the binary
multiplier-three hypotheses. They are not excluded by this argument.

Open questions and minimal hard instances: ordinary supply in (B1)-(B2),
the complete G=241 allocation above, and nonbinary coverage. No implication
to or from a recognized external open problem other than the cycle target
is known. No RH, prime-gap or other connection follows from the vocabulary.
