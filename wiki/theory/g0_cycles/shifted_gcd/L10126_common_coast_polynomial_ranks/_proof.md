---
name: theory/g0_cycles/shifted_gcd/L10126_common_coast_polynomial_ranks/_proof
title: "Universal contexts and the polynomial rank obstruction"
desc: "A complete cyclic construction with arbitrarily large phases forces every polynomial rank on the unrestricted finite context graph to be constant."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Universal contexts and the polynomial rank obstruction

***

Use the actual constants K,a=3^266,b=2^422,alpha=a/b,beta=3a/(2b)
from the statement. Let A(Z)=alpha Z+K and B(Z)=beta Z+K. Write
L_A=-ln(alpha)>0,L_B=ln(beta)>0. Their ratio is irrational: a rational
relation would make ln3/ln2 rational, since the exponent determinant
422*267-266*423=156 is nonzero.

## Complete high cycles containing prescribed contexts

First omit additional prime conditions. For any fixed binary prefix C,
let c0,c1 count its letters. Irrational rotation supplies arbitrarily large
r,n with delta=r L_A-n L_B positive and arbitrarily small. The word

    C A^(r-c0) B^(n-c1),    r>c0,n>c1,

has the same total multiplier exp(-delta)<1 as A^r B^n. Its exact
cyclic formula at every cut is

    Z_i=K*(S_i/Q)/(1-exp(-delta))>K/delta,

because its positive affine intercept sum S_i/Q includes the final
term 1. Thus every phase exceeds any prescribed real floor. Choosing
C to contain every required context gives the desired finite language
inside one complete positive rational cycle. A sufficiently long A-tail
is the unique longest cyclic zero run, so the word is primitive.

All its denominators divide D=Q-P, which is prime to six. The unique
least dyadic term in each cyclic sum gives the exact letter valuations
422 or 423. This is consistent rational dynamics, not an arbitrary
collection of independent word prefixes.

## Simultaneously preserving full local integrality

The unconditional part of
[[theory/g0_cycles/shifted_gcd/L10123_common_coast_finite_places/_index|the finite-place construction]]
provides base counts r0,n0 and a modulus M. For r=r0 R,n=n0 S with
R=S=1 mod M, each chosen prime p>=5 has a fixed exact denominator
valuation d_p, and the raw affine intercept has valuation at least
d_p-v_p(K). These are full local divisibility conditions.

The construction of these progressions is useful here. Choose a common
unit-order multiple E for alpha,beta at the selected primes. At a given
p, at least one of alpha-1,beta-1 is a unit, since their difference is
alpha/2, a unit. Increase the p-part of one run count until its valuation
of slope-minus-one exceeds the other by enough to offset either center
denominator. Binomial expansion raises that valuation by exactly one
per p-factor. At distinct primes these adjustments do not change the
chosen valuation. Multipliers R,S congruent to one modulo M preserve
all these values, giving the specified bases and d_p.

The same progressions have arbitrarily large counts with delta>0 tending
to zero. Indeed, for rho=r0 L_A/(n0 L_B), R=1+M u,S=1+M v,

    delta/(M n0 L_B)=(rho-1)/M+rho*u-v.

The fractional parts of the irrational rotation rho*u are dense, also
on each tail. Pigeonhole differences give arbitrarily small nonzero
rotation steps; their successive multiples meet any fixed interval,
which proves the needed density. This yields positive small delta
and unbounded positive u,v in the required progressions.

Now choose k_p>d_p and a finite cyclic word C containing every binary
factor of length ell. Let T>=2 be divisible by the cardinalities of
the affine groups over Z/p^k_p Z, namely p^k_p*phi(p^k_p). Work with
the raw maps A_0(Z)=alpha Z+1,B_0(Z)=beta Z+1. Their slopes are
units, so the maps belong to those finite groups. Each element raised
to T is the identity. If c0,c1 are the counts of C^T, then C^T,
A_0^c0 and B_0^c1 are all identities at every chosen precision.

Choose the above progression counts beyond c0,c1 and form

    W=C^T A^(r-c0) B^(n-c1).                       (1)

The total counts, and hence the exact D, agree with A^r B^n. The
whole raw affine map of (1) agrees with that two-run map modulo
every p^k_p. Since k_p>d_p, the exact denominator valuations and
required numerator valuations survive. Every following phase remains
p-integral, since each slope is a p-adic unit and K is integral.
At two and three D is a unit already. The complete high-cycle bound
above still holds, since it depends only on the total multiplier and
positivity. The two tail counts can exceed every run length in C^T;
the unique longest A-run makes W primitive.

This proves the universal-context, finite-prime and real-floor assertion.
It does not assert that these cyclic rational values are ordinary integers.

## Original-source condition and ordinary edges

The
[[theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/_index|physical normal form]]
uses Z=2^17*(3^82*u+N), where

    N=11839660693375499763094865902530833059878748532867040171455559530,
    K=50005*3^82+2^17*N.

Every cyclic phase has Z=K mod3^266 and the prescribed dyadic valuation.
Consequently u is integral at two and three and u=50005/2^17=2 mod243.
For an ordinary phase with an ordinary next return, u,u_next are ordinary
integers and the exact return formula is

    u_next=3^(s-238)*(3^82*u+N)/2^s+50005/2^17.

Its integral-output class is exactly the physical cylinder of that return;
all intermediate bridge, coast and source rows are forced. Positivity
holds above a fixed real threshold. Thus the source condition is retained
on the ordinary local edges used below, and the rational construction
retains its corresponding congruences. No extra independent source test
has been discarded or counted twice.

## Polynomial potentials on the full context graph

Fix j. The unconditional
[[theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/_index|two-sided residue construction]]
gives a least representative rho_w and modulus M_w for every radius-j
context. Each length-(2j+2) extension defines an unbounded arithmetic
progression of ordinary edges. Explicitly its carry equation has the form

    b' h_next=a' h+c,  a'=3^r_old, b'=2^s_new,

with c integral and a' invertible modulo b'. Thus h is one residue
class modulo b'. For large members, every finite prescribed past/future
value and physical row is positive. These are ordinary local edges,
including the source boundary, without assuming they close globally.

Suppose real polynomials V_w satisfy the stated edge inequalities in
every sufficiently large ordinary edge. For each extension e set

    W_e(Z)=V_next(lambda Z+K)-V_current(Z).

A nonzero polynomial nonpositive on an unbounded positive arithmetic
progression has negative leading coefficient. It is strictly negative
on the whole real tail after its largest real zero. A zero W_e vanishes
identically. There are finitely many edges, so choose a common tail
threshold for all of them.

The complete construction (1), without needing its prime conditions,
gives a positive rational cycle above that threshold containing every
length-(2j+2) extension. Evaluate the same W_e on these real values.
Their sum round the full cycle telescopes to zero. Every term is
nonpositive; any nonzero W_e occurs and gives a strictly negative
term. Hence all W_e are polynomial identities equal to zero.

The all-A context has an A self-loop. Its polynomial satisfies
V(alpha Z+K)=V(Z). Since 0<alpha<1, comparison of leading coefficients
forces that polynomial to be constant. The binary context graph is
strongly connected: appending a target context reaches it. The edge
identities propagate that same constant to every context.

An affine change h=(Z-rho_w)/M_w at each state preserves polynomiality,
so the conclusion also holds for polynomial carry potentials. In
particular weak inequalities on all ordinary edges cannot coexist with
a strict inequality only at a small zero-source edge.

With additional fixed finite-prime residue labels, (1) still obstructs
strict decrease on every sufficiently large admissible edge: each
labeled edge has an unbounded CRT progression, and the labeled rational
cycle closes. The same-constant conclusion is asserted only for the
unaugmented context graph; no coverage of every augmented residue state
is assumed.

## Exact compressed control and scope

The asset `evidence/assets/universal_word.json` gives r,n with 4046 and
4047 bits, in the progressions r0=300,n0=8580,M=5005. Exact 9000-bit
log intervals certify 0<delta<2^-4000 and every phase >2^4229.
Its prefix C is a binary de Bruijn word of order eight, with 128 of
each letter. It uses T=lcm((p-1)*p^15 : p=5,7,11,13). Modular
binary powering of the entire compressed word checks

    p       v_p(D)   v_p(S)   v_p(K)
    5          2        2        1
    7          1        1        0
    11         1        1        0
    13         1        1        0.

The checker verifies all 4,16,64,256 extension edges at j=0,1,2,3,
including integral physical u,u_next, their source residues, and their
exact return equation. Conservative ordinary edge thresholds have at
most 1271,2117,2963,3810 bits, below the rational floor. Every such
rational edge is also between two adjacent positive ordinary lifts,
giving a direct convex-combination check against affine potentials.

The universal construction and polynomial obstruction are unconditional.
If nonordinarity of this particular retained control is desired, it has
a separate qualified proof: a length-L window either stays inside one
of its three blocks or crosses one of three boundaries, so
p_w(L)<=256+2+3(L-1)=3L+255<=258L for L<m; for L>=m the bound is
immediate. L10124's complexity exclusion applies, with its explicit
published Rhin/L328 qualification. That input is unnecessary for the
rank obstruction, which needs only complete rational closure.

A certificate restricted to states actually reachable from an ordinary
zero source lies outside this theorem: that subset need not contain
an entire tail arithmetic progression. Global word-dependent arithmetic
also remains outside its scope. The theorem is not a cycle exclusion
and does not refute the shifted-gcd bound. All standing is author-recorded,
tier 0; no independent examination is asserted.
