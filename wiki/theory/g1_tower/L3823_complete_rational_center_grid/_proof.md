---
name: theory/g1_tower/L3823_complete_rational_center_grid/_proof
desc: "Every cheap positive rational-center pair lies in an explicit finite convergent and divisor grid with all prices retained."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L3823_complete_rational_center_grid/_proof

***

## Unique reduced divisor data

Write q0=p/q in lowest terms, q>0, and define

    d=gcd(q,b0), e=gcd(r0,p+Mq),
    f=r0/e, c0=b0/d, tau=q/d, k=(p+Mq)/e.                (1)

Since gcd(p+Mq,q)=1 and gcd(r0,b0)=1, these data satisfy
gcd(k,f d tau)=1 and gcd(tau,e c0)=1. Reducing
(b0/r0)(p+Mq)/q-m gives exactly the formula for qj.
Conversely the displayed gcd conditions make both center fractions
reduced and recover (1). For example gcd(d tau,b0)=d and
gcd(r0,e k)=e. This proves existence and uniqueness.

Since gcd(f,d)=1, the least common denominator is L=f d tau.
Multiplication gives

    L(M+q0)=r0 k, L(m+qj)=b0 k.                          (2)

Their full common content is therefore k, without a primewise
relaxation. Let H0=H(q0), Hj=H(qj). The inequalities

    e k<=M d tau+|e k-M d tau|<=(M+1)H0,
    Hj>=f tau

give F>=(r0 k tau). Interchanging endpoints gives
(m+1)H0 Hj>=b0 k tau. Thus both k and tau have already been paid.

With R=b0/r0 and alpha=e k/(d tau), exact substitution gives

    H0=d tau max(1,|alpha-M|),
    Hj=f tau max(1,|R alpha-m|),
    F=r0 k tau Psi(alpha).                              (3)

For all alpha>0, alpha<=M+|alpha-M|<=(M+1)max(1,|alpha-M|),
so Psi(alpha)>=1, even away from admissible rational grid points.

## Exact continuous minimum

Psi tends to infinity at zero and infinity. Its formula changes at
the positive members of {M-1,M+1,(m-1)/R,(m+1)/R}.
On each intervening interval, if at most one capped absolute value
is active, Psi is constant plus a constant divided by alpha and
is monotone or constant. If both are active, its varying part is
plus or minus R alpha+Mm/alpha. Opposite signs give a maximum at
any stationary point. Equal signs could give a minimum only at
sqrt(Mm/R), which lies between the roots M and m/R, outside the
equal-sign region. Hence some breakpoint attains the minimum Z.
All breakpoints are rational, so Z is exact rational arithmetic.
A minimizing real alpha need not satisfy the divisor constraints.

## Full smooth content and the saturated boundary

Because gcd(r0,b0)=1, the full gcd of 3^S r0 k and 2^N b0 k is

    g=k 2^min(s,N) 3^min(z,S).                           (4)

The price uses out(Q), not |Q|, before the boundary is checked.
Since F>=r0 k tau, W<2^N forces s<N. If z>=S, the endpoint
inequality after (2) instead gives

    W>=F>=(M+1)b0 k tau/(m+1)>=(M+1)3^S/(m+1).          (5)

The boundary matters. At M=m=1,N=6,S=1,q0=0,qj=2,
r0=1,b0=3, Q=63 and W=28<32, but z=S. This is a positive
arithmetic-row control, not an actual floor-word claim.

In the interior s<N,z<S put r=r0/2^s and b=b0/3^z. Equation
(4) gives Q=2^(N-s)b-3^(S-z)r. The first summand is even and
the second odd, and exactly one is divisible by three; hence Q
is prime to six. Equations (3)-(4) give the claimed W/2^N identity.

## Complete convergent cover

If W<2^(N-1), (3) implies 2r|Q|<2^(N-s), or

    |b/r-3^(S-z)/2^(N-s)|<1/(2r^2).                    (6)

The elementary strict Legendre criterion makes b/r a convergent.
One proof chooses, by the Euclidean best-approximation property,
a convergent p/q with q<=r and |qx-p|<=|rx-b|. If p/q differs
from b/r, its determinant with b/r is a nonzero integer of absolute
value at most (q+r)|rx-b|<1, impossible. The best-approximation
property follows from consecutive convergents' determinant one:
expressing an integer pair in that basis gives no smaller linear
error before the next convergent denominator. Q nonzero excludes
the final exact convergent of this rational x. Canonicality is
gcd(2^s r,3^z b)=1; no independent smooth content is discarded.

For the stated integer threshold T, (5) rules out z>=S, and (6)
covers every remaining W<T. For each canonical direction,
(3) and integer W<=T-1 give

    k tau<=floor((T-1)/(r0 |Q| Z)).                      (7)

There are finitely many axes, proper convergents, divisors e,d,
and positive k,tau under (7). Imposing the two gcd conditions
and computing H0,Hj exactly therefore enumerates every permitted
center below T, with no center-height cutoff. A minimum below T
is the global minimum, since omitted pairs have price at least T.

These are rational identities for fixed ordinary integers M,m.
They do not themselves constrain the recurrence selecting m from M,
produce a cofinal saving, or discriminate positive multipliers.

**Verification record.** This is an author-recorded proof, tier 0. Its external inputs and finite computational scope are explicit above. No independent review or solution of L527 is claimed.
