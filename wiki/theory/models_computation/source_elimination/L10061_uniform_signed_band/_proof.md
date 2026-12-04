---
name: theory/models_computation/source_elimination/L10061_uniform_signed_band/_proof
desc: "Uniform signed native maps and their exact nearest-integer correspondence, with the necessary ceiling-offset range."
tags: []
sources: []
created: 2026-10-28T22:00:38Z
updated: 2026-10-28T22:00:38Z
---

# theory/models_computation/source_elimination/L10061_uniform_signed_band/_proof

Put lambda=p/q and theta=q/p. The norm denotes distance to the nearest
integer. The strict inequality matters at both boundaries.

## The signed map and the offset range

The two classes modulo 2q are disjoint. Their images are odd, M is odd,
and M(sigma)-sigma=2(p-q)j. Hence sigma modulo 2h is invariant.
For sigma>1 in the domain, j>=1 and the image strictly increases.
For sigma<-1 it strictly decreases. The only bounded infinite integer
orbits are the fixed points 1 and -1.

For sigma=2h*u-(2r+1), its delta=-1 branch has induced image
(pu-r)/q and its delta=1 branch has image (pu-r-1)/q. Since h=p mod q,
the branch conditions are pu=r or r+1 modulo q. When
1-q<=r<=-1, both subtracted remainders lie in [1-q,0], so both images
are exactly ceil(pu/q). No arbitrary-r assertion is used. For example
p=9,q=8,r=0,u=9 gives sigma=17, M(sigma)=19 and induced image10,
whereas ceil(81/8)=11.

## From one positive integer orbit to the band

Write sigma_n=2q*g_n+delta_n. The nontrivial positive orbit has g_n>=1.
Its exact recurrence is

    q*g_(n+1)-p*g_n=d_n=(delta_n-delta_(n+1))/2.

The nonzero d_n alternate in sign. There are infinitely many: an
eventual zero tail would imply q^k divides a fixed positive g_n for
every k, since p and q are coprime. The bounded recurrence gives a real
limit eta=lim g_n*lambda^(-n), and telescoping gives

    f_n=eta*lambda^n-g_n
       =sum_(k>=0)d_(n+k)*q^k/p^(k+1).

The first nonzero summand has sign delta_n; later nonzero summands
alternate with strictly smaller absolute values. There are infinitely
many such terms. Therefore 0<delta_n*f_n<1/p, including tails that
begin with zero digits. In particular eta>=1-1/p>0. Because 1/p<1/2,
g_n is the unique nearest integer and the required strict band holds.

## From the band to ordinary integers

Take eta>0 with the asserted band and let g_n be its unique nearest
integer and f_n=eta*lambda^n-g_n. The integer

    d_n=q*g_(n+1)-p*g_n=p*f_n-q*f_(n+1)

has absolute value <1+q/p<2 and so belongs to {-1,0,1}.

No g_n is zero. If it were, the positive real value would be <1/p
and its successor <1/q<=1/2, forcing the next nearest integer also
to be zero. Applying the global band again repeats this argument,
contradicting the unbounded growth of eta*lambda^n.
No f_n is zero either: it would force d_n=0 and f_(n+1)=0 because
q/p<1. Then every q power divides the fixed positive integer g_n.

For d_n=1, the equations and strict bounds give f_n>0 and
f_(n+1)<0; for d_n=-1 the signs reverse; for d_n=0 the sign is
preserved. Put delta_n=sign(f_n). Thus

    d_n=(delta_n-delta_(n+1))/2.

The integers sigma_n=2q*g_n+delta_n are greater than1 and follow M
exactly. This proves the converse and its physical positivity.
No assumption p<2q, eventual periodicity or rationality of eta is used.

## Scope

The correspondence ranges over all invariant classes of M. An exclusion
in one chosen class need not exclude every eta in the band. The
[[research/models_computation/native_quotient/_arithmetic_survivors|three native block specializations]]
state explicitly which one is an equivalence and which implications
are only one-way. The case p=3,q=2 has full odd domain and positive
infinite orbits, so the correspondence itself is not an exclusion.
