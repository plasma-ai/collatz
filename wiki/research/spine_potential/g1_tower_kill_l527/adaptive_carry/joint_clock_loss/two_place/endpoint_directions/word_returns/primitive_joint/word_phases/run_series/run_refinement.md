---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/run_refinement
desc: "Exact run refinement, the toll-one H1 subclass, and a fixed-window inequality with its starting-depth and dimension charges retained."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/run_refinement

***

For shortcut T, an odd step is x -> (3x+1)/2 and an even step is
x -> x/2. The shifted coordinate y=x+1 obeys y -> 3y/2 at an odd
letter and y -> (y+1)/2 at an even letter. Split the full parity word
as 1^r_0 0 1^r_1 0 ..., allowing r_l=0. With x_l+1=2^r_l m_l,
each m_l is odd and

    2^(r_(l+1)+1)m_(l+1)=3^r_l m_l+1.

Every shallow step is retained. Grouping these identities recovers the
original raw complete-word toll A_i; it does not turn a grouped toll
into one for free. Put sigma_l=sum_(h<=l)r_h and
c_l=2^(l+sigma_l)/3^sigma_l. Composition gives

    2^(J+sigma_J)m_J
      =3^sigma_(J-1)(X+1)
       +sum_(l<J)2^(l+sigma_l)3^(sigma_(J-1)-sigma_l).

Thus Psi=sum c_l=-(X+1) in Q_2. The initial factor 2^r_0 is essential.
For r_l tending to infinity, c_(l+1)/c_l=2(2/3)^r_(l+1) tends to zero,
so the real series converges too. No general theorem that divergence
alone implies real convergence is used.

## Toll-one H1 words

Suppose d_i>=1, d_i tends to infinity, and 3d_(i+1)<5d_i+2. Consider
the formal word with odd runs d_i and single even gaps. If it has one
positive integer realizer, put tau_(i+1)=tau_i+d_i+1 and
f(t)=3v2(x_t+1)-2t. Along a climb,

    f(tau_i+k)=f(tau_i)-5k,
    f(tau_(i+1))-f(tau_i)=3d_(i+1)-5d_i-2<0.

The integral anchor scores strictly decrease to minus infinity. The next
anchor beats the preceding even exit by 3d_(i+1)-2>0. Therefore every
climb start is pd, no exit is pd, and the pd points within climb i are
exactly those with remaining depth h satisfying 5h>=3d_(i+1)-2.
Their minimum depth tends to infinity. The positive integer realizer
would diverge, since its anchor values are at least 2^d_i-1 and every
odd climb increases its value.

For this subclass A_i=1, K_i=d_(i+1)+1, D_i=d_i, and
Q_i=3d_(i+1)-2 lies in (0,5d_i]. The supplier problem is already present
here, but proving its exclusion would settle only this subclass. Formal
words and their changing finite positive realizers are not divergent
positive integer histories.

## Fixed-dimensional window bound

Write a=log2 3. For a fixed r-window let
L=sum_(l=i+1..i+r)(d_l+1). Its eliminated right side has r+1 positive
terms and sum 2^L m_(i+r). [[../library/evertse_1984_sums_of_s_units/_index|Evertse 1984]] Theorem 2, display (14), with
number field Q, S={infinity,2,3} and T={2}, gives

    L-log2 m_i <= epsilon log2 H+c_r(epsilon).

Using the prime-to-six part of m_i only strengthens this bound.
There is no vanishing nonempty subsum, because every term is positive.
Since sum_(l=i..i+r-1)d_l<=d_i+L,

    log2 H <= log2 m_i+a d_i+(1+a)L+log2(r+1).

Consequently, for 0<epsilon<1/(1+a),

    [1-epsilon(1+a)]L
       <=(1+epsilon)log2 m_i+epsilon a d_i
         +epsilon log2(r+1)+c_r(epsilon).

The starting depth d_i and the dimension-dependent constant remain.
This is an application of the published fixed-dimensional theorem,
not a uniform result as r grows. It does not exclude every possible
fixed-dimensional representation.

The evidence checks 16,000 complete identities on 2,000 positive sources,
including 8,862 occurrences of a zero run. These are algebraic controls,
not evidence for an unproved infinite supplier.
