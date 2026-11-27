---
name: theory/g2_divergence/L4916_arbitrary_exit_delayed_c_image/_proof
title: Proof of L4916
desc: |
  Complete author argument with explicit scope, original prices and finite controls.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L4916

***

**Standing.** Author-recorded arguments and finite exact checks, without independent review or Lean verification. The sourcewise L528 supplier remains open. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/_index|The evidence page states the computational scope]].

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/_index|the unweighted prefix model]]; all prices refer to the original coefficients.

Use e,K,k,b,w,L,M,Rw and m,C,D from [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/first_return|the first-return parameters and original pullback]]. The coefficients are restricted to positions e through k in this page.

## Complete image for an arbitrary actual exit word

Fix n>=1 and K>=n+1. Restrict coefficients to the C columns e,...,k,
and require F_0(y)=...=F_(n-1)(y)=0. The actual future of w is
UNRESTRICTED. Write its prefix pairs as

    2^s w_s=a_s w+E_s,
    Delta_s=2^s w_s-(w-1)-2^s, Delta_1=L.

Define, for 1<=i<n,

    r_i=((2^i-1)(w-1)-sum_(s=2..i)Delta_s*r_(i-s+1))/L,
    d_n=lcm(denominator(r_i):1<=i<n), d_1=1.             (P20)

The denominators are powers or divisors of powers of the odd integer L.
Put

    deltaJ_s=2^(s+1)-1-a_s-2E_s,
    H_n=1+2^(n+1)(w-1)+sum_(s=2..n)deltaJ_s*r_(n-s+1),
    J_n=d_n*H_n.                                       (P21)

Then d_n is the EXACT root conductor, J_n is an odd nonzero integer,
and the COMPLETE n-th image is

    F_n=(b u,-2^e u+2^k v),
    u-2v=J_n*tau, u odd, tau odd,
    F_0=b*d_n*tau*(1,-y).                              (P22)

This includes all C-only rows with the required zeros, not only one
selected lift. It does not classify early E heads or support after k.

Proof. Put rho=sum c_j. The first zero fixes
sum 2^j c_j=-2^k(w-1)rho. Comparing each actual exit column with a
fictional continuation of C gives

    F_i(y)/2^k=-(2^i-1)(w-1)rho
                     +sum_(s=1..i)Delta_s*c_(k-i+s).

This triangular system has pivot L; hence
c_(k-i+1)=rho*r_i for i<n. Precisely d_n|rho is necessary and
sufficient for these late coefficients to be integral. Genuineness makes
rho=d_n*tau with tau odd. The same comparison on u-2v gives (P21).
Its s=1 term is zero because a_1=3,E_1=0.

For paid sufficiency first set rho=d_n and the fixed late coefficients.
At j0=k-n+1 put

    c_j0=-2^(n-1)(w-1)d_n
                   -sum_(j>j0)2^(j-j0)c_j.

Let R=d_n-sum_(j>=j0)c_j, put c_e=2R,c_(e+1)=-R, and set the
others to zero. The positions are disjoint because K>=n+1. This
integer row c* has all n zeros. Write u*=A(F_n(c*))/b, which is odd.
The boundary circuit

    Dn=-2e_(k-n-1)+3e_(k-n)-e_(k-n+1)

has zero POLYNOMIAL outputs for i<n and output
(-2b,2^(e+1)-2^k) at n. Consequently every target in (P22) is given by

    c=tau*c*+alpha*Dn, alpha=(tau*u*-u)/2,              (P23)
    B(c)<=|tau|B(c*)+6|alpha|,
    every preimage has B>=Rw*d_n*|tau|.                (P24)

This proves sufficiency and, from odd leading coefficient, that J_n is
an odd nonzero integer. The bounds retain the original preimage price;
they do not assert its exact global minimum.

The next conductor obeys

    d_(n+1)=d_n*L/gcd(L,J_n).                           (P25)

Indeed another zero requires L*u=J_n*tau. All odd u are available,
so the least additional odd root multiplier is L/gcd(L,J_n). The
next realized construction requires the extra C column in its support
hypothesis; no extra column is silently assumed available.

For the SAME original m,C,D as in (P10), put

    h=(L*u-J_n*tau)/2.

Its full evaluation is D*h and its exact content and quality are
(P10)-(P11). The guaranteed unweighted precision is T+k, NOT T+k+n.
Changing u by2 changes h by the odd number L, so exact precision T+k
occurs for every delay n. The weighted banks with endpoint T+S+n are
a different coefficient model.

For primitive (A,B'), A odd and q0=(Az+B')/D integral, put

    lambda0=m/gcd(m,A), U0=lambda0 A/m,
    R0=L*U0-2lambda0*q0,
    ell=|J_n|/gcd(|J_n|,R0), lambda=lambda0*ell,
    tau=ell*R0/J_n, u=ell*U0.                          (P26)

Then (P23) pulls back to exactly lambda(A,B'). Its full gcd is lambda.
If q0!=0 this is a genuine nonzero first failure. Zero evaluations are
also represented but are not consumer certificates. No real limit is
used for nonvanishing.

There are 693 exact arbitrary-exit image checks through n=7 and 154
full-source scalar lifts. For example exit8 has d_3=225, while exit6
has d_2=d_3=11. Every added zero multiplying the root conductor by L
is FALSE on actual positive integer exits.

## Long-E delay and formal cancellation

When the exit has at least n E steps,

    d_n=L^(n-1), J_n=M^n.                              (P27)

Normalize each column to (u,v). On C and on E in this segment,

    (u-2v)_(i+1)=u_i-4v_i.

For a zero output v_i=-(w-1)u_i, this becomes
J_(i+1)=M*u_i and J_i=L*u_i. Since gcd(L,M)=1, each next zero
costs a factor L in the initial root. In particular

    B>=Rw*L^(n-1)*|tau|.                               (P28)

For n>=2 the canonical row in (P23) has EXACTLY

    B(c*)=4w*M^(n-1)-L^(n-2),
    F_i(c*)=b*M^i*L^(n-1-i)*(1,-y), 0<=i<n,
    F_n(c*)=-M^(n-1)
               *(b(2w-3),-2^e(2w-3)+3*2^k(w-1)).      (P29)

Its new factor M^(n-1) is FORMAL. After primitive reduction the output
does not depend on n, and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/second_zero|The selected second-zero calculation gives]] Q<1. On this selected family,
more delay gives no new primitive height. Also r>=n implies w>=2^n,
so the original root price in (P28) is already large.

The circuit (P23) is the TESTED repair: it changes the primitive
direction, with full additional price. The source 38 witness prevents
closing this repair from the canonical failure. For arbitrary exit words,
(P25) identifies exactly where the long-E conductor growth can cancel.
The tests cover 126 long-E image rows through n=8 and 56 source lifts.

Controls: for E(y)=p*y/2,C(y)=(y+beta)/2 the functional is
beta(p-2)u-(p-1)v, and its successive multipliers on a zero row are

    Lp=(p-1)w-beta, Mp=2(p-1)w-beta*p.

The signed ternary case has Lp=2w+1,Mp=4w+3. In the native quinary
lattice w=1 modulo3, gcd(4w-1,8w-5)=3. Transferring the ternary
coprime denominator without reduction is wrong. There are 829 control
identity checks. The signed fixed point0 and vanishing forms remain
outside nonzero integer consumption.

## The remaining sourcewise input

The first-return representation covers arbitrary positive-depth
anchors. On long C windows the delayed image has a paid construction
for arbitrary actual exit words. These remove representation assumptions,
not the useful-height gap.

H2 does not force K>=n+1 for growing n; bounded C-run anchors and
multiple-return supports remain part of the win. When long runs occur,
(P20)-(P26) supply exact arithmetic but no DIV+H2 estimate forces useful
simultaneous cancellation in m|u|+|Cu+Dv|, the FULL gcd, and the
original price (P24). The primitive precision still has no automatic
delay increment in this unweighted model.

All these images contain ordinary primitive precision-lattice directions
after odd scalar. In particular d=1 rounding approaches Q=z from below
on any positive integer source. That calibration is not an unbounded
supplier and does not prohibit a contradiction under DIV+H2.

The next mathematical input must select favorable d_n,J_n,u,tau and
full original content on the same moving prefix, or use wider coupled
supports to cover the bounded-K case. No sourcewise rate has been proved.
No new LD, irrationality or S-unit premise is asserted. The useful-height
supplier remains the whole-target equivalent interface, not a weaker K.
