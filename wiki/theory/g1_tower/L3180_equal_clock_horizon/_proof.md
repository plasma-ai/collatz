---
name: theory/g1_tower/L3180_equal_clock_horizon/_proof
desc: |
  A midpoint curvature bound on first-zero offsets controls the total
  zero count and hence the complete length of an equal-clock window.
tags: []
sources: []
created: 2026-10-26T10:13:00Z
updated: 2026-10-26T10:13:32Z
---

# theory/g1_tower/L3180_equal_clock_horizon/_proof

***

Write z_j=c_j+d_j for the zero after run j. Then

    z_(j+1)-z_j=d_(j+1)+1.

For every boundary n=0,...,N define

    f_n=z_(i+nq)-t-nL.

The first n macros contain exactly nq zeros. Thus z_(i+nq) is
the first zero at or after their ending boundary. For n>=1, the
previous zero lies strictly before that boundary. Consequently

    0<=f_n<=d_(i+nq)<=d+hnq.                         (1)

At n=0, the same inequality follows from c_i<=t<=c_i+d_i.
In particular (1) holds at n=N, although no further macro is assumed.

The first differences are

    f_(n+1)-f_n=sum_(j=1..q)(d_(i+nq+j)+1)-L.

Moving n forward by m increases each depth in this sum by at least
mq, because every increment is at least one. Summing over n=0,...,m-1
therefore gives

    f_(2m)-2f_m+f_0>=m^2 q^2.                       (2)

Here 2m<=N. By (1), f_0<=d, f_(2m)<=d+2hmq and f_m>=0.
Combining these bounds with (2) yields

    (mq)^2<=2d+2h(mq).

Completing the square gives mq<=h+sqrt(h^2+2d). Since N>=2 and
m=floor(N/2), one has N<=3m. It follows that

    Z=Nq<=3(h+sqrt(h^2+2d)).                         (3)

There are Z zeros in [t,t+NL), so its right endpoint is at most
the next zero z_(i+Z). Using t>=c_i and the upper increment bound,

    NL<=z_(i+Z)-t
      <=d+sum_(j=1..Z)(d_(i+j)+1)
      <=d+Z(d+1)+hZ(Z+1)/2.                        (4)

Equations (3)-(4) give O_h(d^(3/2)) for d>=1. This proves the
claim uniformly over all its parameters. If the common zero count
is zero instead, the entire window stays in the starting run and
has length at most d; this separate case is not needed in the statement.

For example, the linear ramp beginning with depths 100,101,102,...
has three consecutive length-207 macros with two zeros each. Their
boundary offsets are 100,98,100,106. This illustrates why the final
boundary and the q^2 curvature must both be retained.

## Arithmetic scope

For context, suppose an integer local affine form Xy_t+Y has a
specified divisibility 2^W, with W=NL. At multiplier three its
original-x-seed pullback has slope 3^o X, where o is the complete
prefix odd count. Assume gcd(X,Y)=1, X!=0, and that the pullback
content has no factor three. At every odd prime other than three
the prefix matrix is invertible, so its entire content is a power
2^b. At the nominal primitive precision K=t+W-b, its coefficient
height is at least 3^o |X|/2^b. Thus its nominal surplus is at most

    W-(o log2(3)-t)-log2|X|.                         (5)

On the stated ramps, o log2(3)-t grows quadratically in the run
index, while (4) grows at most to order d_i^(3/2). Indeed, if
t=c_i+r with 0<=r<=d_i, then

    o log2(3)-t
      =(log2(3)-1)(sum_(j<i)d_j+r)-i,

and d_0+i<=d_i<=d_0+hi. Hence (5) tends to minus infinity for fixed
d_0,h at late starts.

This conditional consequence uses the specified nominal precision.
It gives no upper bound on the exact valuation of a direction chosen
using additional future data. It also assumes away the three-part
of the content. Neither restriction can be silently dropped.
