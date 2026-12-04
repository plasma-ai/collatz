---
name: theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction/_proof
desc: "Squared odd-tail comparisons force a postzero translation subsystem, where an exact prefix-preserving transfer defeats properness."
tags: []
sources: []
created: 2026-10-27T22:25:00Z
updated: 2026-10-27T22:25:00Z
---

# theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction/_proof

Assume a weak value W of the stated form exists. If N=0, the odd
map is a translation and A^2=A implies A^5=A. The finite-period
transfer in
[[theory/models_computation/weak_proper_interpretations/L8284_finite_zero_period_transfer/_index|L8284]]
excludes every uniformly proper length-and-state readout in that case.
Otherwise rank(N)=1: im(N) is contained in ker(N), so in dimension
three its rank is at most one. If Nc1!=0,
[[theory/models_computation/weak_proper_interpretations/L8292_quadratic_odd_projection_obstruction/_index|L8292]]
applies. It remains to exclude Nc1=0.

The actual reached affine hull is invariant under both digit maps.
If it has dimension at most two, restriction and completion of the
positive quadratic form contradict
[[theory/models_computation/weak_proper_interpretations/L8289_two_dimensional_unipotent_obstruction/_index|L8289]],
with dimension one also covered by L8288 and dimension zero failing
3->5. We may therefore assume the reached affine hull is R^3.

## 1. A scalar squared-tail constraint

A linear coordinate change puts N=E12. Because Nc1=0, write

    G1(x,y,z)=(x+y+u,y,z+d).

Let M be the positive definite matrix of Q in these coordinates.
For a fixed prefix state, G1^k has linear leading vector
(y+u,0,d). The actual odd native comparison of the numeral
(m+1)2^k-1 with its successor compares G1^k z(m) to
G1^(k-1) z(3m+2). Its leading squared-norm coefficient gives

    Q(y(3m+2)+u,0,d)<=Q(y(m)+u,0,d).

Complete the scalar square. With

    theta=u+M13*d/M11,

the constant term cancels, leaving

    (y(3m+2)+theta)^2 <= (y(m)+theta)^2.                       (1)

The length contribution is bounded as k increases and has no effect
on this coefficient comparison. This uses native edges of positive
integers with their fixed actual prefix states.

## 2. Normalize the zero projection

Rank(A)<=1 is excluded by
[[theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/_index|L8288]].
If A=I, the y coordinate has an increment kappa at every zero
and is unchanged at every one. More generally the same holds whenever
the second row of A is the identity row. Then y=y(s)+kappa Z,
where Z counts zeros after the leading one. For
m=(4^j-1)/3, j>=2, the input and output zero counts under m->3m+2
are j-1 and 2j-1. The leading coefficient of (1) gives
4*kappa^2<=kappa^2, hence kappa=0. Every reached state would then
have the same y, contrary to the full reached affine hull.

Thus A has rank two. By the reached-space spectral transfer in
[[theory/models_computation/weak_proper_interpretations/L8291_unipotent_mod_three_visibility/_index|L8291]],
the word matrices A J^k and A J^(k-1) have equal clipped spectral
radii for every even positive k. Their characteristic polynomials,
independently of translations, are

    chi_(A J^t)(z)=z(z-1)(z-(1+t A21)).

This is the rank-two projection calculation in L8292, Section 1.
It forces A21=0. Write A=I-v ell, with ell(v)=1. Then
v2*ell1=0. The alternative v2=0 would make the second row the
identity row, which was just excluded. Hence ell1=0, and

    A=[[1,r],[0,P]],  P^2=P, rank(P)=1, rP=0.

The shear x->x+r(y,z), commuting with N, removes r. It changes
u and the quadratic form but preserves the shape of G1 and the
scalar conclusion (1), with its corresponding theta. The normalized
maps have the form

    G0(x,q)=(x+p,Pq+c),
    G1(x,y,z)=(x+y+u,y,z+d),
    q=(y,z), e=(0,d).

## 3. Two numeral families collapse the y coordinate after a zero

Put a=(Pe)_y and b=(Pc)_y. For every numeral containing a zero
after its leading one, direct expansion of the bottom affine maps gives

    q=Pq(s)+O Pe+(Z-1)Pc+c+r(e-Pe),
    y=C+aO+bZ-a r,                                           (2)

where O counts ones after the leading digit, Z counts zeros, r counts
trailing ones, and C=(Pq(s))_y+c_y-b. The formula includes the
actual seed before its first zero.

For m=(4^j-1)/3 the respective (O,Z,r) values of m and 3m+2 are

    (j-1,j-1,1),  (1,2j-1,1).

For m=4(4^j-1)/3 they are

    (j-1,j+1,0),  (2j,1,0).

All these numerals contain a zero for j>=2. Substituting (2) into
(1) and comparing the j^2 coefficients gives

    4b^2 <= (a+b)^2,   4a^2 <= (a+b)^2.

Adding them gives (a-b)^2<=0, hence a=b. Since O+Z=L, equation
(2) becomes y=C+a(L-r). Now choose m=2^k with k>=2. Both m and
3m+2 have r=0, and their lengths L are k and k+1. Equation (1)
would therefore require

    (C+theta+a(k+1))^2 <= (C+theta+ak)^2

for all k. The difference has leading coefficient 2a^2 k, so a=0.
Thus a=b=0, and every actual numeral containing a zero has y=C.

This need not collapse the whole reached affine hull: the initial
all-ones states may lie outside y=C. The following argument uses
only the invariant hull after a zero, and keeps the common prefix.

## 4. A transfer inside the actual invariant affine hull

Let S be the affine hull of all reached states whose numerals contain
a zero. Appending either digit preserves this set, so both affine
maps preserve S. On S the odd map is the fixed translation by
v=(C+u,0,d). In affine coordinates on S the zero map is
x->Fx+c0', with F^2=F inherited from A^2=A.

Fix the actual state s0 after the prefix 10. A suffix with O ones,
Z>=1 zeros and r trailing ones produces the exact state

    F s0+(Z-1)F c0'+c0'+(O-r)Fv+r v.                         (3)

Every earlier translation has either passed a zero and been acted
on by F, or lies in the final one run. This proves (3). Therefore
two such suffixes with the same O,Z,r have equal states.

The matched-prefix transfer from L8288 is, for every even b>=22,

    n_b=5*2^b+3774,
    C^6(n_b)=1215*2^(b-6)+14336=:y_b.

Both y_b and n_(b+2) begin with 10. Their complete numerals have
length L=b+4, ten ones after the leading one, b-6 zeros, and no
trailing ones. Removing the common prefix 10 leaves suffixes with
O=10, Z=b-7>=1, r=0. Thus (3) gives identical actual states, and
their lengths also agree. Hence

    W(n_b)>=W(y_b)=W(n_(b+2)).

Induction bounds W(n_b) above by the finite value W(n_22). But
W(n_b)>=L(n_b)=b+2 tends to infinity. This contradiction proves
the remaining case and therefore the claim.

## Scope and controls

The reduction uses a rank-two projection and a square-zero odd
shear in three dimensions. It does not address a size-three Jordan
block or arbitrary higher-dimensional projections. The matched-prefix
equalities compare distinct integers; they do not form a divergent
native orbit. All scalar inequalities and carry identities belong to
the positive 3x+1 map. Bounded 3x-1 and 5x+1 cycles allow constant
weak values, and no finite growing prefix is called divergence.
