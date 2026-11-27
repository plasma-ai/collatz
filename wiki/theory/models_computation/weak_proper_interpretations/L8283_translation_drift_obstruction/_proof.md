---
name: theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_proof
desc: "Actual long-ones tails force a fixed drift, then a positive scalar cycle contradicts weakness."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_proof

Write C(n)=n/2 for even n and (3n+1)/2 for odd n, and L(n)=floor(log2 n).
Consider actual leading initialization z(1)=s, and

    z(2m)=F z(m)+c,   z(2m+1)=z(m)+v,
    W(n)=L(n)+||z(n)||^2.

Suppose W(n)>=W(C(n)) for every n>=2. The norm is Euclidean; a fixed
positive definite quadratic form reduces to this by a real similarity.

## 1. The bounded odd-power case

More generally, if an affine odd map has a bounded orbit of the actual s,
the format fails. The integer n_k=2^(k+1)-1 has k odd digits after its
leading 1, so W(n_k)=k+O(1). Its k consecutive odd Collatz steps end at
2*3^k-1, whose length is k log2(3)+O(1). The structural lower bound W>=L
contradicts weakness for large k. This includes a contracting odd map,
an affine involution, and a bounded rotation with no translational drift.
It is a sequence of finite segments, not a divergent orbit.

In the displayed translation model v=0 is therefore impossible. Assume v!=0.

## 2. Two necessary tail families

The actual numbers (m+1)2^k-1 and their odd successors have states

    z(m)+kv,   z(3m+2)+(k-1)v.

Their length difference is independent of k. The quadratic slack is affine
in k. Its leading coefficient must be nonnegative, so

    <v,z(3m+2)-z(m)> <= ||v||^2                 (TC)

for every m>=1. No limit uniform in m is used.

Put a_j=||F^j v||^2, j>=0. Applying even weakness to the numbers with word
1^N 0^j gives a_(j+1)>=a_j by the coefficient of N^2.

For each fixed integer h>=0, the states at

    n_N=2^N-(2h+1),   C(n_N)=3*2^(N-1)-(3h+1)

have, for all sufficiently large N, the exact forms

    N F^popcount(h) v + constant,
    N F^popcount(3h) v + constant.

Indeed the long ones run is followed by the binary complement of 2h at
the source, and of 3h at the target. Each zero after this run contributes
one F; the bounded initial 10 at the target changes only its constant.
The leading norm comparison is therefore

    a_popcount(3h) <= a_popcount(h).

Choose h=(4^j-1)/3. Its digits are j separated ones, while 3h=4^j-1
has 2j ones. Thus a_(2j)<=a_j. Monotonicity now makes a_j constant for
every j>=1: the intervals [j,2j], j>=1, overlap and cover the positive
integers. Notice that this argument does not yet make a_0 equal to them.

Next put b_j=<v,F^j v>. Apply (TC) with m_N=2^N-(h+1). The two states
z(m_N) and z(3m_N+2) have leading coefficients F^popcount(h)v and
F^popcount(3h)v. Dividing (TC) by N gives

    b_popcount(3h) <= b_popcount(h).              (PC)

The exact integers h=5,23,11 give count pairs (2,4),(4,3),(3,2).
They yield b_2=b_3=b_4. For each j>=2, the low block 2^j-1 has count
pair (j,j). Concatenating it with any of 5,23,11 with a sufficiently
large zero gap adds the pairs without carries under multiplication by 3.
For example h*2^(j+3)+(2^j-1) works. It gives

    b_(j+2)=b_(j+3)=b_(j+4).

Consequently b_j is constant for all j>=2. These count identities are
exact, including their leading zeros and separation gaps.

## 3. Invertible F forces a fixed drift vector

If F is invertible on K=span{F^j v:j>=0}, every scalar matrix-coefficient sequence of F on K satisfies
a linear recurrence with nonzero last coefficient, and that recurrence can
be run backward. The same holds for F tensor F. Thus the eventual constant
sequences b_j and a_j are constant also at j=0 and j=1. More explicitly,
apply Cayley--Hamilton to F and F tensor F to the first-difference sequences,
which vanish at all sufficiently large indices, and recurse backward.

Hence

    ||Fv||^2=||v||^2,   <v,Fv>=||v||^2,

and ||Fv-v||^2=0. Therefore Fv=v.

With Fv=v, apply the even comparison to 2*((m+1)2^k-1). Its states are
Fz(m)+c+kv and z(m)+kv. Its coefficient of k says

    <v,Fz(m)+c-z(m)> >= 0.

Define u(m)=<v,z(m)>/||v||^2. The actual state recursion and (TC) now give

    u(2m)>=u(m),
    u(2m+1)=u(m)+1,
    u(3m+2)<=u(m)+1=u(2m+1).

Thus u itself is weak on every actual Collatz edge n>=2 and has the exact
odd-digit increment one. This is impossible on a finite set of integers.

The checker writes a positive cycle of difference inequalities. One explicit
cycle, with each arrow meaning u(target)>=u(source)+weight, is

    47 ->31 ->62 ->41 ->20 ->13 ->26 ->53 ->107 ->71 ->47.

All weights are zero except 41->20 has weight -1, 26->53 has +1, and
53->107 has +1. The zero arrows are reverse actual Collatz edges. Summing
gives u(47)>=u(47)+1. This is an elementary finite contradiction.

Therefore the displayed quadratic format has no weak realization when the
odd map is a translation and F is invertible on K, in any finite dimension.
In particular this holds for every invertible F, and also when F is singular
but v lies in its stable image (the image of F^d in dimension d).
No spectral theorem, probabilistic rate premise, or earlier qualified
counter argument is used. This includes every orthogonal F. Singularity
is a real boundary of the backward-recurrence step, not an omitted case.

## 4. A singular boundary model and the remaining lower-order inequality

An exact surviving boundary of the leading-tail filters is

    F(a,b,c)=(a+c,-b+c,0),   G1(a,b,c)=(a,b,c+1),   s=(0,0,0).

Here v=(0,0,1), Fv=(1,1,0), F^2v=(1,-1,0), and the latter two alternate.
Thus a_j=2 for every j>=1 and b_j=0 for every j>=1; Fv!=v. The eigenvalues
are 1,-1,0, so F is neither invertible, nilpotent, nor idempotent. This
explicitly tests the boundary of the backward-recurrence inference.

All actual states lie in a>=|b|, c>=0. The two digit maps preserve that
cone, and

    ||F(a,b,c)||^2-||(a,b,c)||^2 = 2c(a-b)+c^2 >= 0.

So the even inequalities and uniform properness hold globally. The last
coordinate is the number of trailing ones, except that an all-ones numeral
omits its leading one. Since trailingones(3m+2)=trailingones(m), and
3m+2 is never all ones, (TC) has slack 1 for ordinary m and slack 0 for
all-ones m. It also holds globally.

Nevertheless 3->5 has identical state v at both endpoints and length gain
one, so W(3)-W(5)=-1. In fact every all-ones family has this same constant
failure. The remaining lower-order odd slack is essential even after the
entire leading-tail system, the even invariant cone, and properness hold.
This counterexample does not exclude changing the initialization, translations,
or other singular mixed-mode maps.
