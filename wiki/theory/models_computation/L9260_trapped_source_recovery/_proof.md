---
name: theory/models_computation/L9260_trapped_source_recovery/_proof
title: "Proof of exact source recovery from a trapped relation"
desc: "A trapped relation selects the source inside the prescribed affine solution family."
tags: []
sources: []
created: 2026-10-28T20:30:00Z
updated: 2026-10-28T20:30:00Z
---

# Proof of exact source recovery from a trapped relation

Write (Dz)_i=q z_(i+1)-p z_i for 0<=i<d, so Dw=q Delta eps. Let r_j
be the rows of M and G(gamma)=sum gamma_i rho^i, so gamma.g=q^d G(gamma).
The map D sends Q^(d+1) onto Q^d with kernel Qg. The vector g is primitive,
since g_0=q^d and g_d=p^d are coprime, so Qg meets Z^(d+1) in Zg. Since S
lies in K, each r_j annihilates S, so row(M) lies in S^perp.

## Recovery

The preimage under D of D(row M)+Q Delta eps is row(M)+Qw+Qg, because
q Delta eps=Dw. Let z=r+aw+bg lie in S^perp with r in row(M). Since r and w
lie in S^perp, so does bg, and 0=gamma*.(bg)=b q^d G(gamma*). Hence b=0.
Conversely, row(M)+Qw lies in S^perp and satisfies the equation.

Let w lie outside row(M) and let z=r+aw lie outside row(M), so a!=0. Then
D(z-r)=aq Delta eps, which gives a decomposition with mu=aq!=0 and
q(z-r)/mu=w. Suppose two decompositions satisfy
Dz=D r_1+mu_1 Delta eps=D r_2+mu_2 Delta eps. Then
r_1-r_2-((mu_2-mu_1)/q)w lies in ker D=Qg and in S^perp, so it is zero by
gamma*. Since w lies outside row(M), mu_1=mu_2 and r_1=r_2.

Every rational solution w~ differs from w by an element of Qg. The condition
gamma*.w=0 determines that element, because gamma*.g!=0. Every integer
solution differs from w by an integer vector of Qg, hence by an element of Zg.

The equation is linear in (w,eps), and Delta kills constants. So the pair
(-w,c0-eps), for an integer c0, is again a solution with the same K, row space and S, and the
recovery returns -w.

## Wrong bases

Assume S^perp=row(M)+Qw and p'/q'!=p/q. Put (D'z)_i=q'z_(i+1)-p'z_i.
A vector z in S^perp outside row(M) has the form r+aw with a!=0. Since
D'(row M) is already in the target span, D'z lies in D'(row M)+Q Delta eps
exactly when D'w does. The difference equation gives
w_(i+1)=rho w_i+Delta eps_i, so (D'w)_i=(q'rho-p')w_i+q' Delta eps_i with
q'rho-p'!=0. The criterion is therefore that w on 0..d-1 lies in
D'(row M)+Q Delta eps. Writing that membership as
w_i=sum_j c_j(q'r_j(i+1)-p'r_j(i))+lambda Delta eps_i gives
w_i=sum_(k<=m) a_k eps_(i+k) for i<=d-1, with

~~~text
a(X)=sum_j c_j (q'X-p')(X^j-1)+lambda(X-1).
~~~

Substituting into the difference equation for 0<=i<=d-2 gives
sum_k e_k eps_(i+k)=0 with e(X)=(qX-p)a(X)-q(X-1). Its degree is at most
m+1, and e(rho)=-q(rho-1)=-R, so e is nonzero.

## Degenerate vectors

Let beta have integer coefficients and gamma=(qX-p)beta lie in K with column value t, and put
B_j=sum_k beta_k eps_(k+j). The constant columns give
qB_(j+1)-pB_j=t for 0<=j<m. With c=-t/R, B_j-c=rho^j(B_0-c), and
R(B_0-c)=RB_0+t is an integer. If B_0!=c, then
|B_m-B_0|=(rho^m-1)|B_0-c|>=(rho^m-1)/R. But
|B_m-B_0|<=A||beta||_1, where A bounds |eps_(k+m)-eps_k|. Under the stated
bound, B_j=c for all j<=m. Then gamma.z=beta.(Dz)=q beta.Delta eps
=q(B_1-B_0)=0 for every solution z of the difference equation.

The integer-coefficient hypothesis is essential. For p=3, q=2, m=d=2,
eps=(0,0,1,0) and w=(0,0,1), the row of M is (0,1,-1). The set
S={(1,0,0)} traps w and has a member with nonzero value at rho. But the
rational polynomial beta=(5+2X)/100 has norm 7/100<5/4, while
gamma=(2X-3)beta=(-15+4X+4X^2)/100 lies in K and satisfies
gamma.w=1/25. Rational scaling cannot enter the integer-lattice argument.

## Scope of the affine constraint

Recovery takes the intersection of S^perp with the affine defect condition;
it does not make that condition automatic on S^perp. For p=3, q=2, m=2,
d=3, take eps=(0,0,1,0,0), w=(4,6,10,14), and
S={(-4,1,1,0)}. Its member lies in K, annihilates w, and has value -1/4
at rho. The vector z=(0,0,0,1) also lies in S^perp. However,
D z=(0,0,2) is outside the span of D(row M)=(2,-5,3) and
Delta eps=(0,1,-1). Thus the intersection can be proper. If one additionally
knows S^perp=row(M)+Qw, every annihilator vector satisfies the condition.
