---
name: theory/g2_divergence/L4893_signed_lag_mass_decomposition/_proof
title: "Signed lag mass: proof and boundary terms"
desc: "The half-unit coordinate telescopes exactly, and its terminal boundary is the completed original defect."
tags: []
sources: []
created: 2026-10-28T12:30:00Z
updated: 2026-10-28T12:30:00Z
---

# Signed lag mass: proof and boundary terms

***

Use the statement's notation, with f_t=X_t mod2 and e_t=Y_t mod2.
Write r_t=3^f_t/2 and d_t=3^a_t-1. The half-unit coordinate has

    T(x)+1/2=(3^(x mod2)/2)(x+1/2)+1/4.

Since a_(t+1)=a_t+f_t-e_t, subtracting the two such recurrences gives

    D_t=4[(X_t+1/2)-3^a_t(Y_t+1/2)],
    D_(t+1)=r_t D_t-d_(t+1).                         (1)

The same identity follows algebraically from the integer-carry
transducer, without an ordinary infinite realization. Divide (1) by
G_(t+1)=r_t G_t and telescope. For every finite H>=t,

    sum_(u=t+1)^H (G_t/G_u)d_u
      =D_t-(G_t/G_H)D_H.                             (2)

No terminal boundary has been discarded. This identity applies also to
convergent ordinary pairs.

## The completed boundary

Suppose both ordinary tracks diverge. L4880 supplies finite positive
completion limits and E_H/G_H tending to Delta. Both homogeneous
multipliers tend to infinity. If P_Y(H)=3^s_h(H)/2^H, then

    3^a_H/G_H=3/P_Y(H) -> 0,
    D_H/G_H -> 4Delta.                               (3)

For a track Z starting at clock t, let Phi_Z(t) be the sum of reciprocal
homogeneous multipliers over offsets v>=1. Ordinary completion and its
total-mass identity give Phi_X(t),Phi_Y(t)<infinity. The exact multiplier
relation at u>=t gives

    (G_t/G_u)3^a_u=3^a_t P_Y(t)/P_Y(u).

Consequently

    sum_(u>t) (G_t/G_u)|3^a_u-1|
      <= Phi_X(t)+3^a_t Phi_Y(t) < infinity.

Taking the limit in (2) now proves

    L(t)=D_t-4G_t Delta.                             (4)

The initial state is (a,c)=(1,0), so G_0=1 and D_0=4. Hence
L(0)=4-4Delta. Under Delta=0 and |a|<=K, the bounded additive term
2(3^a-1) and 1<=q<=3^K show that cofinally bounded |L| and cofinally
bounded |c| are equivalent. This reformulation supplies no bound.

On a convergent ordinary pair the individual Phi and Lambda quantities
may diverge. Even when the two tracks merge and D vanishes thereafter,
one must use (2), rather than subtract two infinite completions.

## Closed excursions and valuation locking

Between consecutive zero-lag visits with a nonempty interior, the
interior lags have one strict sign: the lag changes by at most one per
step. Positive weights make the excursion mass have that same sign.
For a zero-to-zero window of length L, with X odd counts S_v over its
first v steps and S=S_L, (2) gives

    3^S c_t-2^L c_(t+L)
      =(3^S/4) sum_(v=1)^L (2^v/3^S_v)(3^a_(t+v)-1). (5)

This is the full affine carry identity, without an extra height bound
or divisibility gain. For equal nonzero endpoint lag A, the boundary
also retains 2(3^A-1)(1-G_t/G_(t+L)). Bounded lag need not return to
zero, so closed excursions may leave an initial portion and an
infinite final excursion.

At lag zero with c!=0, the next v2(c) steps have equal parities and
zero lag: each common step multiplies c by 3^f/2 and removes exactly
one factor of two. The following step has unequal parities, producing
the first nonzero lag at offset v2(c)+1. There is no bound here on the
remaining signed mass. At (a,c)=(0,0), the actual values already agree.

If all future lags are nonpositive and bounded, put
N(t)=sum_(u>t,a_u<0)G_t/G_u. Then

    (2/3)N(t)<=-L(t)<=N(t).

For nonnegative lags bounded by K, the corresponding bounds are
2N(t)<=L(t)<=(3^K-1)N(t), using the positive-lag support instead.
Neither comparison bounds N(t). Monotonicity in the finite summation
horizon is not monotonicity across renormalized starting clocks.

## Mass of a companion odd burst

Let Y be odd for d consecutive steps starting at lag A, and let
0<=i_1<...<i_m<d be the offsets where X is even. Put z=2/3 and
j(v)=#{k:i_k<v}. Then

    a_(t+v)=A-j(v),
    G_t/G_(t+v)=z^v 3^j(v),
    B_d=sum_(v=1)^d z^v(3^A-3^j(v)).                 (6)

Use 3^j=1+2 sum_(k=1)^j 3^(k-1) and sum the geometric tails
v=i_k+1,...,d. Equation (6) becomes

    B_d=2(3^A-1)-4 sum_(k=1)^m 3^(k-1)z^i_k
        +2(3^m-3^A)z^d.                            (7)

If |a|<=K on the block, then m<=2K and 3^A<=3^K. Taking absolute
values directly in (6), and using sum_(v>=1)z^v=2, proves

    |B_d|<=2(3^K+3^(2K)).                            (8)

The bound is independent of burst length, measured from that burst's
own beginning. Referred to any earlier original clock it still carries
the factor G_original/G_start. The preparation and its boundary terms
are not included in (8).

## Controls and integrality

For T_(m,b)(x)=(mx+b)/2 on odd x and x/2 on even x, the native
coordinate is U=x+b/(m-1), with kick k=b/[2(m-1)]:

    U'=m^f U/2+k.

For 3x-1 the positive cycle 5,7,10 has all-step future potentials
18,26,38 and U-Phi/4=0 at each phase. Its kick is negative.
For 5x+1, U=x+1/4 and k=1/8; this affine algebra proves no
quinary convergence. The positive inverse-chain distinction remains:
repeating the odd inverse gives -1+(2/3)^j(y+1) for 3x+1, eventually
negative, but 1+(2/3)^j(y-1) for 3x-1, positive when y>=1.

Ordinary integrality enters the finite original-source realizations
and the distinct-state completion premise. Formal integer carries
alone do not give one infinite positive ordinary source. The
[finite controls](controls.md) retain precisely this distinction.
