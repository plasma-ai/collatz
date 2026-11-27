---
name: theory/g2_divergence/L4771_charged_periodic_power_bound/_proof
title: "Proof of the charged periodic power bound"
desc: "The original power and canonical periodic point give two coordinates, with every prefix and denominator height displayed."
tags: []
sources: []
created: 2026-10-27T20:36:00Z
updated: 2026-10-27T20:36:00Z
---

# Proof of the charged periodic power bound

***

The only imported arithmetic estimate is
[[theory/g2_divergence/L4770_paid_two_coordinate_valuation/_index|L4770, with its classical Subspace-Theorem premise]].
All following cut identities concern the same positive ordinary source.
Put L=log_2(3).

## Literal periodic comparison

For a literal prefix W U^r, U nonempty, let (T_W,O_W,E_W) and
(t,o,E) be the affine data, Q=3^o-2^t>0. The negative rational point
with itinerary W U^infinity is

    rho=-(2^T_W E+E_W Q)/(3^O_W Q).

Its negative lies in [8/11,4], by the invariant interval of the two real
inverse affine maps. For a positive ordinary source x,

    N=3^O_W Q x+2^T_W E+E_W Q>0,
    3^(ro)N=2^(T_W+rt)(Q z_end+E),
    2^(T_W+rt) divides N,
    N<=3^O_W Q(x+4).

Consequently T_W+rt<=O_W L+log2 Q+log2(x+4), with no uncharged O(1).

The real inverse maps preserve [-4,-8/11] and contract there; their
periodic fixed point and every finite inverse prefix remain in that
interval. This supplies the stated comparison for rho. No rational
orbit is substituted for the positive ordinary orbit.

## Paid moving target

Put B_W=B*3^O_W+D*E_W.

Here A,D are positive integers, B is an integer, M>=0 is an integer, and
x=(A3^M+B)/D is the same positive ordinary source throughout. Reduce
E/Q=e/q to lowest terms. Then q is positive, odd and coprime to
three; e>0, 3 does not divide e, and 8/11<=e/q<=4. Define

    X=A q 3^(M+O_W),
    Y=q B_W+D e 2^T_W,
    S=X+Y.

For the same fixed ordinary root and every actual cut,

    S=D2^T_W(q z_W+e)>0,
    3^(ro)S=D2^(T_W+rt)(q z_end+e).                       (P)

Thus v2(S)>=v2(D)+T_W+rt, whereas v2(X)=v2(A). The complete paid
bound from MT is

    T_W+rt <=v2(A)-v2(D)+log2 kappa(A)+log2 q
      +log2 kappa(Y)+epsilon log2 max(|X|,|Y|)+C_epsilon.  (P1)

The case Y=0 gives T_W+rt<=v2(A)-v2(D) directly. No prefix bank has
been replaced by zero, no parameter is changed between cuts, and no
period coefficient is treated as an S-unit.

There is also a fully explicit height envelope. Set H_c=|B|+8D. Since
E_W<4*3^O_W and 2^T_W<=3^O_W,

    |Y|<=q H_c 3^O_W,
    max(|X|,|Y|)<=q3^O_W max(A3^M,H_c).

Consequently, including the elementary Y=0 case,

    T_W+rt <= v2(A)-v2(D)+log2 kappa(A)+log2 H_c
      +(1+epsilon)O_W L+(2+epsilon)log2 q
      +epsilon log2 max(A3^M,H_c)+C_epsilon.              (P2)

This constant is independent even of A,B,D: those coefficients and the
dyadic normalization are displayed. For Z_a take (A,B,D,M)=(7,-7,22,3a+2).
For a periodic-past endpoint take (C,-E_u,Q_u,no). The literal original
root (C2^(nt)-E_u)/Q_u and its repeated past are checked separately by
the existing first-boundary guard; a different C is not chosen at a cut.
Growing original primitive pasts pay kappa(C), E_u+8Q_u, the dyadic
normalization and their displayed height. No zero-cost uniformity over
them is asserted.

At a near-power source x=4*3^m*h0-4, h0 odd and prime to three, the same
calculation gives, uniformly in h0,m,W,U,r,

    T_W+rt <=(1+epsilon)log2 h0+epsilon m L
      +(1+epsilon)O_W L+(2+epsilon)log2 q+C'_epsilon.      (P3)

The ordinary core is charged once. This is stronger than merely bounding
the number of exceptional solutions, but it still pays the prefix height.

## Restricted exact-power cubes

For Z_a, (P2) simplifies to

    T_W+rt <=(1+epsilon)O_W L+(2+epsilon)log2 q
             +epsilon M L+C''_epsilon.                 (Z)

Consider actual prefixes W U^3 with T_W<=t/3 and whose total time reaches
the source-height scale: M L<=T_W+3t+O(1), with a fixed O(1). Their
period U may have arbitrarily many switches. Since O_W<=3T_W/4,
log2 q<oL<=3tL/4 and L<8/5, choose epsilon=1/10 in (Z). It gives

    T_W+3t <=(71/50)T_W+(141/50)t+C,
    (9/50)t-(21/50)T_W<=C,
    t/25<=C.

Thus t, then M, are bounded. There are only finitely many such literal
exact-power prefixes. The initial-cube case W empty is included. Reaching
b(Z_a)+1, where b(z)=floor(log_2 z), supplies the stated source-height
condition with a fixed additive adjustment. This excludes a real class of height-reaching
futures with unbounded internal period complexity. It is not a full
boundary exclusion: no theorem forces an arbitrary future to contain
such a cube. No unrestricted-H2 conclusion is asserted.

## Controls

For 3x-1 the fixed point z=4 with period 2 gives N=S=0, exactly
violating nonvanishing. For 5x+1 the literal prefix 332223 from
14743768 to 214550063188 retains the periodic identity, while the
ternary consumer does not apply. These are included in the evidence.
