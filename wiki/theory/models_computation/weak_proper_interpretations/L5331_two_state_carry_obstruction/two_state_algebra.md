---
name: theory/models_computation/weak_proper_interpretations/L5331_two_state_carry_obstruction/two_state_algebra
desc: "An elementary two-state classification and the obstruction for weighted affine canonical numeral values."
tags: []
sources: []
created: 2026-10-26T21:45:00Z
updated: 2026-10-26T21:45:00Z
---

# theory/models_computation/weak_proper_interpretations/L5331_two_state_carry_obstruction/two_state_algebra

***

The hypotheses are those of [[theory/models_computation/weak_proper_interpretations/L5331_two_state_carry_obstruction/_index|L5331]]. All transformed coordinates
may be signed; positivity is used only in the original representation.

## Common positive eigenvector

Suppose the six carry relations are equalities, and there is u>0 with
Fu=Tu=s u and Bc u=b u for c=0,1,2, where b>0. Row growth gives s>1.
The initial B1 inequality, applied to u, gives b>=s^2. Since B2 commutes
with T, the terminal inequality implies B2^k beta<=T^k beta for every k.
Bounding beta above and below by positive multiples of u gives b<=s.
Contradiction.

An alternative proof of the value obstruction needs no carry matrices:
beta comparable to u gives W(n) comparable, by fixed constants, to
s^floor(log2 n). For each k, the single positive integer 2^k-1 has k odd
shortcut steps ending at 3^k-1. Their binary-length difference tends to
infinity. This contradicts weakness and those two fixed comparison constants.
The starts vary with k; this is a certificate obstruction, not an assertion
that one orbit diverges. The 3x-1 control has the analogous finite prefixes
2^k+1 -> 3^k+1.

## Invertible digits

Assume M=F+T is irreducible and F,T invertible. All carry relations are
equalities by [[theory/models_computation/weak_proper_interpretations/L5328_carry_slack_rigidity/_index|the slack-sum theorem]]. B0 is nonzero because alpha B0>=alpha T and T has
positive row sums. Also

    B1=T B0 T^-1, B2=F^-1 B1 F,

so the three Bc have equal rank, trace and determinant.

### Rank one carries

Let the image of B0 be spanned by u>=0, u!=0. Commutation with F gives
Fu=f u with f>0. B1 has image span(Tu); the equality FB1=B0T then gives
F(Tu) proportional to u, so Tu=t u with t>0. Irreducibility of M implies
u>0. The three similar carries have Bc u=b u with b>0. Applying FB1=B0T
to u gives f=t=s. The common-vector argument above excludes this case.

### Invertible carries

The determinants of FB1=B0T give det F=det T. The equalities also give

    F T B0 = B0 T^2, B2 F^2 = T F B2.

Taking traces yields tr(F^2)=tr(T^2)=tr(FT). Together with equal
determinants and nonnegative traces this gives tr F=tr T. Thus F and T
have the same characteristic polynomial.

If its root is repeated, each nonnegative matrix has equal diagonals and
at most one nonzero off-diagonal. The trace-product identity prevents
opposite nonzero off-diagonals. Hence M would be reducible, a contradiction.

If the roots are distinct, diagonalize F over the reals (the eigenvalues of
a nonnegative two-by-two matrix are real). Write its eigenvalues a,d.
The common trace and tr(FT)=tr(F^2) force T's diagonal in this basis to
be a,d, and the common determinant forces the product of its off-diagonals
to be zero. Therefore F,T are simultaneously triangularizable.

If they commute, the same calculation gives F=T. The three Bc are then
equal and commute with the irreducible F. Its positive Perron vector gives
the situation of the common-vector argument above.

Otherwise use a common triangular basis:

    F=[[a,f],[0,d]], T=[[a,t],[0,d]], f!=t, a!=d,
    Bi=[[p,ki],[0,q]].

All a,d,p,q are nonzero. Put k=(p-q)/(a-d). Outer commutation gives
k0=f*k and k2=t*k. Two middle equalities give

    d*k1=k*(a*f-(a-d)*t)=k*(a*t-(a-d)*f).

If k=0, all three carries are pI, so FB1=B0T would give F=T. Thus
d=2a. Substitution into FB1=B0T gives (3p-q)(f-t)=0, so q=3p.
Nonnegative spectra and traces give a>0 and p>0.

Diagonalizing F while retaining the common triangular form gives

    F=a*diag(1,2), T=a*[[1,theta],[0,2]], theta!=0.

Consequently every scalar readout in this representation, even with signed
transformed rows and columns, has the exact form

    W(n)=a^L*(C+D*n+E*2^L), L=floor(log2 n),

with fixed real C,D,E. The weighted affine argument below excludes proper weak values of this form.

## Weighted affine numeral

Suppose a>0 and W(n)=a^L(C+D*n+E*2^L). Put r=2a and h(x)=D*x+E.
If r<=1, W is bounded, so not proper. Let r>1. Properness forces h(x)>=0
for every 1<x<2, by taking integers n close to x*2^L and dividing by r^L.

For L>=3, the odd n=2^L+1 and its shortcut image have the same binary
length. Their weakness inequality is exactly -a^L*D*(n+1)/2>=0; hence
D<=0. If h is not identically zero, h(3/2)>0 and h(2)<=h(3/2).
For n=2^(L+1)-1, its image is 3*2^L-1 and its length increases by one.
Divide this inequality by r^L and let L tend to infinity:

    h(2)>=r*h(3/2).

This contradicts r>1. If h is identically zero, properness of C*a^L
requires C>0,a>1, which the same length-increasing steps contradict.

The identical asymptotic argument applies to 3x-1, replacing the images
by (3n-1)/2. It excludes a value class and does not exclude bounded cycles.

## Singular digits

A nonnegative rank-one digit with positive row sums can be written u*v^T
with u>0 and v>=0 nonzero. A nonzero nonnegative matrix commuting with it
acts on u by a strictly positive scalar: if that scalar were zero, positivity
of u would force the commuting matrix to be zero.

If F=u*v^T and T is invertible, FB1=B0T forces rank B0=1 and image B0
equal to span u. The conjugacy B1=T B0 T^-1 gives image B1=span(Tu).
Since B1u!=0, the equality B1F=FB2 forces Tu proportional to u.
All three carries then act by the same positive scalar on u, and the
middle equalities force Fu=Tu=s u. The common-vector argument above applies.

If T=x*y^T and F is invertible, B2F=TB1 forces rank B2=1 and image B2
equal to span x. The conjugacy B1=F B2 F^-1 gives image B1=span(Fx).
Since B1x!=0, B1T=TB0 forces Fx proportional to x. The remaining
equalities give the same common-vector situation.

If F=u*v^T and T=x*y^T are both rank one, with u,x>0, the proportional
case is again the common-vector argument above. Otherwise u,x are independent. The nonzero
commuting carries give B0u=b0u and B2x=b2x with b0,b2>0. Thus FB2 and
TB0 are nonzero. The equalities B1F=FB2 and B1T=TB0 show that B1 has
both u and x as positive eigenvectors, with positive eigenvalues. Such
eigenvalues of a nonnegative matrix coincide (compare the maximum and
minimum component ratios). Hence B1=cI with c>0.

Now FB2=cF and TB0=cT. From B0T=cF, y=k*v for some k>0 and
B0x=(c/k)u. Commutation with F and TB0=cT give v^T B0=c*v^T.
Applying this row to x gives k*v^T x=v^T u, so the nonzero eigenvalues
of F and T coincide, say s>1. Initial B1, applied to u, gives c>=s^2;
terminal B2, applied on the left by y^T, gives c<=s because
y^T B2=c*y^T. Contradiction.
