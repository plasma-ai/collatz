---
name: theory/g0_cycles/nonlinear_supported_generation/L9109_anchored_cross_ratio_rows/_proof
desc: "Reduced signed gaps, nonconsecutive constant-run rejection and the supported anchored ordinary character escape."
tags: []
sources: []
created: 2026-10-28T15:32:45Z
updated: 2026-10-28T15:32:45Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9109_anchored_cross_ratio_rows/_proof

***

Write T_d(n)=(3n+d)/2^{v_2(3n+d)} for nonzero odd integer inputs
with nonzero top. A row is primitive when gcd(3n,d)=1 and 3 does
not divide n. For d=1 write T=T_1. Freeze a set S of odd primes other
than 3 before generation. A row is accepted when its input and actual
successor have absolute values supported on S and its input is prime
to 3. Signed rows are allowed as coordinates; the desired target is
still positive and ordinary.

## All six signed orientations

For the quartet in the statement, A+B=(c-a)(e-b). Cancellation of
the common factor d/3 in differences of r(n)=1+d/(3n) gives W/U
as one cross-ratio. Its permutations give the stated six values.
U,V,W are pairwise coprime. A primitive row has coprime numerator
3x+d and denominator 3x, so the absolute difference of the two
signed reduced parts is |d|. For positive cross-ratios this is U or V;
for negative cross-ratios it is U+V=W. This gives necessary gaps,
not automatic integer input, parity or support.

At each prime the two lowest valuations of A,B,A+B agree. Dividing
by g therefore leaves a nonzero valuation in at most one of U,V,W,
corresponding to the adjacent, nested or crossing matching in real
order. This is an identity, not a distribution or independence law.
At ordinary offset 1, W>=2 rules out both negative values. A positive
ordinary row needs one summand 1 and the other 3x, with x odd and
prime to 3; the remaining support test is unchanged.

The negative-ratio option matters in other worlds. The native 3x+5
cycle through 187 contains (187,427,643,1327), with (U,V,W)=(2,3,5).
The ratio -2/3 is the literal paid row -1->1, whose gap is W=5.
Thus a statement allowing signed crossing but only gaps U,V is false.

## Every selection within one constant branch

For n_j=f+h(3/2^a)^j, select four distinct indices with positive
successive gaps u,v,w. Put F_t=3^t-2^{at}. After subtracting f,
geometric differences give

    A/B = (3*2^a)^v F_u F_w / (F_v F_(u+v+w)).

Reversing real order does not change the adjacent/nested pairings.
Every F_t is odd and prime to 3. In the reduced ratio, v_2(U)=av
and v_3(U)=v, while V and W are prime to 6. For the four positive
orientations, the only possible 3-divisible input numerator is U,
whose quotient by 3 is even. W is not divisible by 3. For the two
negative orientations, the same only candidate U/3 is even. No
primitive odd input survives in any odd world d prime to 3.

This is stronger than the four-consecutive-state obstruction but
does not apply to mixed-exponent inputs or the added anchors. Long
native cycles cannot substitute for the ordinary premise: words
(1^(k-1),b), with D=2^{k-1+b}-3^k>0, have C=3^k-2^k.
Dividing C,D by their gcd produces a positive primitive native cycle
whose k states form one such string before its last return. Its word
has one exponent b>1, so it is not a repeated shorter word. Arbitrarily
large k therefore do not force an eligible unanchored quartet.

## Literal ordinary halves

Both -1 and 1 are ordinary fixed states accepted on every S. If a=1,
then y=(3x+1)/2>x and the sorted quartet (-1,1,x,y) gives

    A=x+1,   B=3(x-1)(x+1)/2,
    (U,V,W)=(1,3(x-1)/2,3(x-1)/2+1).

If a=2, then 1<y=(3x+1)/4<x and (-1,1,y,x) gives

    A=(x-1)/2,   B=3(x-1)(x+1)/4,
    (U,V,W)=(1,3(x+1)/2,3(x+1)/2+1).

The exact source exponent gives x=3 mod 4 or x=1 mod 8,
respectively, so z is an odd integer. The orientation W/(3z) is
exactly (3z+1)/(3z). This proves the unit gap; 3 not dividing z and
support of z,T(z) are separate conditions. On an ordinary cycle,
n_i=(-1)^{a_(i-1)} mod 3. Hence for a_i in {1,2}, z_i is prime
to 3 precisely when a_(i-1) and a_i have the same parity.

In the ordinary path from 2639 to first 5, the quartet
(-1,1,215,323) has (U,V,W)=(1,321,322), giving 107->161.
The exact scalar charges are v_2(322/321)=1 and v_3(322/321)=-1.
Both endpoints lie on the original path support. On square classes
represented by 3n(3n+1), the parity functional v_37+v_107 is zero
for every original path row and both anchors, but one for 107.
The retained exact path check verifies each value. The paid
continuation 107->161->121->91 rejoins the original path. Character
escape therefore does not itself create a new closed component.

Support is not automatic: the same path has 337->253 of exponent 2,
so z=169=13^2 is paid, while T(169)=127 introduces an unpaid prime.

## The pointwise junction limitation

Put H_1(n)=(n-1)/2 and H_2(n)=(n+1)/2. Inside a run of a=1 or 2,
3H_a(n_i)+1=2^a H_a(n_(i+1)). At switches the identities are

    1 to 2: 3z_i+1=2(z_(i+1)-1),
    2 to 1: 3z_i+1=4(z_(i+1)+1).

The first cannot equal 2^b z_(i+1) for any b>=1 and positive
integer z_(i+1). For the second, equality requires b=3 and
z_(i+1)=1, hence original n_(i+1)=3, impossible on an ordinary
cycle. Thus adjacent half-states cannot be joined at those switches,
even by changing the target exponent. Whole-block and nonadjacent
matching are outside this limitation.

**Verification.** Author-recorded algebra and exact finite witnesses.
The evidence checks supports, characters and native controls. No
finite path or cleared native word supplies an ordinary cyclic source.
