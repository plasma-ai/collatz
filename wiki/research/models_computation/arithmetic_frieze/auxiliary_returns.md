---
name: research/models_computation/arithmetic_frieze/auxiliary_returns
title: "Mutable units and complete return tests"
desc: "Prime-local integrality, identity returns, terminal overshoot and exact failures of local-unit and coupled-gate decoders."
tags: []
sources: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:20:01Z
---

# Mutable units and complete return tests

***

Use independent X_0,...,X_(n-1),U with

    F_i=m U X_(i-1)+1,     F_U=1+product X_i,

specializing U=1 at the literal source. Coefficient m and scalar unit 1
remain frozen. Intermediate U values need not describe a native orbit.
The initial polynomials are irreducible. Mutating U first gives
V=1+product x_i and F_i'=mX_(i-1)+V. The next X_i value is
Y_i+product_(j!=i)x_j, a positive odd integer for odd input labels.
This escapes the finite inventory obstruction.

## Integrality has a precise conditional supplier

Suppose every cluster variable is Laurent with integer coefficients in
every reachable seed. If for every prime p some seed specializes to
p-adic units in all its slots, every rational cluster value is integral:
the Laurent expression in that seed is p-integral, for every p.

For a literal positive odd integer mx+1 cycle the initial seed covers
p=2. For an odd p let A={i:p divides x_i}. Adjacent indices cannot
both lie in A, since x_iY_i=mx_(i-1)+1. Mutate exactly those X_i,
leaving U fixed. Each is replaced by its original Y_i, a power of two,
and all remaining slots are p-units. After an independent subset A,

    F_U=product_(i in A)Y_i+product_(i not in A)X_i.

Setting U=0 in the next independent exchange numerator gives 1.
Substitution in F_U clears exactly the new Y denominator, and an
unmutated independent vertex retains its literal partner. No extra
auxiliary normalizer occurs. This proves the required finite prime
cover directly; the evidence checks every independent subset through
n=6. The displayed formula for F_U in fact extends to every proper
mixed chart, and the terminal chart has F_U=D+1.

The unbounded conclusion is **conditional on the general LP Laurent
property**, whose source scope is recorded separately. Global positivity
does not follow from Laurentness and is open here. Rational calibrations
do not have the required initial prime-unit cover at denominator primes.
The two native 5x+1 controls do have the cover, as they should.

The same argument works with several units U_a in every literal exchange
F_i=m(product U_a)X_(i-1)+1 and auxiliary polynomials G_a(X) independent
of the units, provided these polynomials form a legitimate LP seed.
After independent X mutations, specializing any U_a to zero gives 1,
so the updated G_a remain independent of all units. This retains the
same prime cover. It supplies conditional integrality, not a native
return operation.

## Identity returns and the first detour

At an initial pair (X_i,U), put a=mX_(i-1), b=product_(j!=i)X_j.
The alternating word U,X_i,U,X_i,U has successive new variables

    V=(1+bX_i)/U,
    Z=(a+V)/X_i,
    W=(Z+ab)/V,
    R=(W+b)/Z=U,
    S=(1+aR)/W=X_i.

At U=1, W=Y_i and R=1. The unit has moved slots; it is the original
unit, and the full seed is merely permuted. Full symbolic checks in
n=2,3,4 include the other exchange polynomials.

At a terminal chart order retained Y_1,...,Y_d, d=n-1, and set
Q_r=Y_1...Y_r. The two exchanges are

    D X=f(U),  f(U)=sum_(r=0)^d m^(d-r)U^(d-r)Q_r,
    U V=D+1.

The complete alternating faces at n=2,3,4 are a pentagon, hexagon and
octagon. The pentagon swaps D and U; the other two restore the original
full seed and rational functions. These formal identities cannot give
cycle descent by reading the endpoint data.

For n>=5 there is an author pole-order obstruction to a formal periodic
return along this two-direction face. Localize the retained Y's, so their
Laurent monomials are coefficient units. The exchange degrees are d and
1 and remain so under reversal and substitution. Set the original U
near zero, with D and Y generic. Successive outward U-type variables
have pole orders e_1=1, e_2=d-1 and

    e_(j+1)=(d-2)e_j-e_(j-1).

The leading degree-d term has unique greatest pole order; the following
linear exchange subtracts the previous U pole. For d>=4 these orders
are positive and strictly increasing (1,3,5,... at d=4). Coefficient
monomial normalizations do not affect U poles. This excludes a formal
period along that ray. It does not exclude numerical coincidences at
U=1, other mutation directions or nonliteral decoders. A normalized
rank-two numerical model alone is not a claim about all full-seed values.

The first terminal exit mutates U then D and produces

    V=D+1,  Z=[sum_(r=0)^d m^(d-r)V^r Q_r]/D.

The [[theory/models_computation/L5622_terminal_auxiliary_exit_overshoot/_index|coefficient-three overshoot theorem]]
proves Z>max x_i and Z>V for n>=3, and controls its adjacent outgoing
mutations. It blocks this nonincreasing exit, allowing larger intermediate
excursions. At the native 5x+1 cut (13,33,83), it instead gives Z=43,
then W=17; this is precisely where a coefficient-blind bound would fail.

The elementary full word U,X_0,...,X_(n-1),U also fails to return.
Its endpoint is (2771,1081,36257;235112) on (13,33,83),
(1169,461,20177;32042) on (17,43,27), and (5,5,49;76) on
repeated terminal (1,1,1). Its exchanges are integral, but the final
unit is absent and the labels do not form the proposed native cycle.

## Separate units at every diamond

Take F_(X_i)=m U_i X_(i-1)+1 and F_(U_i)=X_i+1, initially U_i=1.
An isolated initial U_i,X_i,U_i beginning gives X_i'=Y_i+1 and
U_i'=Y_i. The complete interleaved word through all three sites gives:

| Source and coefficient | Final X slots | Final U slots |
|---|---|---|
| (13,33,83), m=5 | (33,3,67) | (32,2,3) |
| (17,43,27), m=5 | (9,3,19) | (8,2,3) |
| (1,1,1), m=3 | (5,5,53) | (4,4,37) |

Every exchange is positive integral in these tests. The first proposed
edge on the first control has divisor 166/3, so this is no native return.
The final X polynomials are U_0+1, U_1+1, U_0 U_1+U_2; their
numeric values equal the X slots, so another individual X mutation gives
1. This is again an auxiliary unit without terminal-fiber transfer. The
layered word (all U, all X, all U) gives (33,3,172;163,67,3) on
the first control and also fails. The last U retains the closure D.

## A coupled product and sum gate really contains a new control cycle

For n=3 take

    F_i=m U V X_(i-1)+1,
    F_U=1+X_0 X_1 X_2,
    F_V=X_0+X_1,

with U=V=1. On the native (13,33,83) control, the word X_1,X_2,U,X_0
has endpoint (X_0,X_1,X_2,U,V)=(43,2,2,17,1). The decoder

    (U, X_0, 1+X_1(U-X_1 X_2))

gives (17,43,27), with exact outgoing divisors (2,8,8). It is a
different closed positive integer cycle of smaller whole maximum. The
third label 27 is also a genuine cluster variable of this same object,
reached by the alternate word V,X_1. The finite-inventory obstruction
therefore must not be extended to enlarged constructions.

This decoder is false as a uniform return. On (17,43,27) it gives
(33,107,35), with first ratio 166/107. On repeated terminal input it
gives (17,637,5), with first ratio 4/49. On (19,31,49)/5 it gives
(39,189,43)/5, with first ratio 122/189. The failure precedes any
claim of native closure or strict descent.

Artificially closing the literal prefixes (7,11,17) and (11,17,13)
gives final X values 223/7 and 547/11. The (3,5,3) trap gives
3283/27. These are not closed literal input cycles, so these failures
are not counterexamples under a closed-source premise. The rational
length-two (5,11)/7 case gives even X=8 and U=19/7. Both complete
3x-1 controls were tested with their actual unit -1; the adjacent-sum
gate gives new values 9 and 33, outside a positive-unit conclusion.

## Why the source maximum rule cannot be imported unchanged

The rank-two LP seed F_x=y^2+m, F_y=x^2+m is invariant under mutation.
At m=3 the positive integral sequence 2,1,2,7,26,97,... has
a_(j+1)=4a_j-a_(j-1) and invariant (a^2+b^2+3)/(ab)=4. At (2,1)
mutating the maximum 2 returns 2, not a smaller number. At m=5,
(3,2) similarly has invariant 3 and sequence 3,2,3,7,18,47,... .
Thus the strict maximum argument needs its original coefficient and
geometric hypotheses. This does not refute trivial-coefficient unitarity.

No tested complete return above supplies a smaller positive integer
3x+1 cycle. An arbitrary larger quiver or decoder remains open; it
would need a new native-return identity, not merely more integral labels.
