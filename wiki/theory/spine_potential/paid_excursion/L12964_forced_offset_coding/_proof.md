---
name: theory/spine_potential/paid_excursion/L12964_forced_offset_coding/_proof
title: "L12964: Forced offset coding and rational controls"
desc: "Forced offset coding and rational controls."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12964: Forced offset coding and rational controls

***

## Conventions and the forced branch

The shortcut map is T(x)=(3x+1)/2 on odd integers and x/2 on even
integers. A word's odd positions are u_0<u_1<..., and o_u counts its
ones before time u. Work in the strict window 0<t_u<3/2 at every time.
An odd letter requires 3t/2<3/2, hence t<1. An even letter requires
(t-1)/2>0, hence t>1. Neither continues from t=1. Both indicated
branches preserve the window on their indicated domains.

For a larger window (0,A), A>3/2, both next-step branches are allowed
on (1,2A/3). Thus 3/2 is the largest window with this local uniqueness;
this observation makes no assertion about every larger-window branch's
infinite continuation.

## Return map and convergence

After a zero, 0<t<1/4. Three odd steps still give t<27/32, so at least
four odd steps precede the next zero. For k>=5 the open interval
((2/3)^k,(2/3)^(k-1)) is inside (0,1/4); its return map is

    f_k(t)=3^k t/2^(k+1)-1/2,

and its image is (0,1/4). The k=4 domain is the intersection with
(0,1/4), and its image is (0,17/128). The excluded lower endpoint
would hit t=1. Every positive point has a next zero: otherwise its
offset is repeatedly multiplied by 3/2 and leaves the window.

Apart from a finite initial segment, at least four fifths of the
letters are odd. Hence lambda_u grows exponentially. Telescoping the
offset branches gives

    t_0=t_N/lambda_N+sum_(v<N, letter 0) 1/lambda_v.

The first term tends to zero. Also telescoping reciprocal coefficients
gives sum_(v<N, letter 1)1/(3lambda_v)
=1-1/lambda_N+sum_(v<N, letter 0)1/lambda_v. Passing to the real limit
proves F_R=1+t_0. The 2-adic sum converges since its terms have
valuations u_k tending to infinity. Solving each branch modulo 2^N
shows that -F_2 has precisely the prescribed first N parities, for
every N. The forward map on F at either place is

    F(shift w)=(3^e F(w)-e)/2.

The sign is minus. On an admitted ordinary orbit, F_2(shift^u w)=-x_u;
when a finite positive normalized limit Gamma is present,
F_R(shift^u w)=Gamma lambda_u-x_u=1+t_u. The displayed real difference
from the ordinary integer representative -x_u is Gamma lambda_u.

## Rational and boundary controls

For an eventually periodic word, the real and 2-adic geometric tails
converge to the same rational expression: the real ratio is
2^s/3^r<1 and its 2-adic norm is 2^-s. Thus psi(t_0)=-(1+t_0) lies
in (-5/2,-1). Its only possible integer value would be -2, requiring
the excluded t_0=1. Finite inverse prefixes preserve equality of the
two rational expressions.

In particular W=(1^k0)^infinity, k>=5, has

    t*=2^k/(3^k-2^(k+1)),      psi(t*)=-(1+t*).

These points are valid full-branch fixed points. The strictly
preperiodic t=64/537 maps in one odd step to 32/179; its admitted
source is -601/537. It is not periodic from time zero, although its
carry generating series is rational. Eventual periodicity is the
relevant distinction.

Set t_j=(2/3)^j (32/179). These are valid preperiodic points and
psi(t_j)=-1-t_j tends 2-adically to -1. The latter is not in the
image: its all-odd word requires t_0=0. Thus the strict-window image
is not closed, and hence not compact in Z_2. A compact closure needs
additional boundary itineraries.

## Integer ceiling recurrence

Now x_u is an ordinary integer and all future offsets satisfy the
window. Put y=x+1+t and N=floor(y/2). At an odd letter, x=2N-1 and
y=2N+t. The next state is 3N-1, and its next branch is odd exactly
when N is even. The forced offset rule at that next time therefore
gives N even iff t<2/3. Consequently
floor(3N/2+3t/4)=ceil(3N/2).

At an even letter x=2N-2 and y=2N+t-1. The next offset is below
1/4, so the next integer state N-1 is odd and N is even. Thus N'=N/2.
These also give {y/2}<1/2 always, <1/4 at even letters, and the
odd-letter parity threshold {y/2}<1/3. These floor statements require
ordinary integrality and the next branch; they are not formulas for
an arbitrary 2-adic state or an unpaid final endpoint.
