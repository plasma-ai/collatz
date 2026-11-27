---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/source_identity
title: Source identity and complete normalization
desc: The original endpoint identity and parameter-Hardy Jensen step distinguish the direct mass route from bidisk polynomial normalization.
tags: []
sources: []
created: 2026-10-29T06:39:14Z
updated: 2026-10-29T08:02:58Z
---

# Source identity and complete normalization

Fix one original positive integer n throughout. For odd A>=3 and c in
{-1,1}, the shortcut map is x/2 on even x and (Ax+c)/2 on odd x. Put
F_N(s,u)=sum_(t<N)s^t u^(x_t), and let E_N and O_N restrict this sum
to even and odd input states. Directly summing the next-state rule gives

    F_N(s,u^2)=u^(2n)+s[E_N(s,u)+u^c O_N(s,u^A)]-s^N u^(2x_N).

The last term is part of the identity. For v_t=(A-2)x_t+c>0, put
Z_N=sum_(t<N)s^t chi(v_t) and w=s chi(A/2). Here chi(q) is the
product of prime-circle characters with exponents v_p(q); integration is
normalized product Haar measure on those circles and an independent time
circle. Each finite expression uses finitely many coordinates of the same
fixed measure. M(P) means integral log(1+|P|^2). The signed fixed state
with v=0 is handled by its original periodic graph, outside this chart.
The odd branch multiplies
v by A/2 and the even branch sends v to (v+c)/2. With
eta_j=s^(h_j)chi(v_(h_j)), at a complete head cut,

    Z_N=sum_j eta_j D_(b_j)(w),
    R_N=(1-w)Z_N=sum_j eta_j(1-w^(b_j)).

Removing the common unit chi(v_0) replaces each head character by its
relative version without changing mass or boundary energy. Conditional
lattice orders always use this relative convention.

Here the blocks contain each odd run and its first following even input;
consecutive even inputs give separate blocks of length one. The two endpoint
terms at a head can have the same time and different prime characters.
Consequently the time-zero Fourier row of |R_N|^2 need NOT be constant in
the prime variables. Every computation below retains that entire row.

For time-Hardy h with integral log|h_0|>=0, time Jensen and then concavity
of log give

    log integral |h|^2(1+|Z_N|^2)
       >= 2 integral log|h| + M(Z_N) >= M(Z_N).

If |G_N|^2=1+|Z_N|^2 is the time outer factor, the parameter-Hardy choice
h=exp(M(Z_N)/2)/G_N attains exp(M(Z_N)) and has zero integrated initial
logarithm. It is not automatically a bidisk-origin-one polynomial. The
integer-Hardy consumer is used with its parameter normalization, or the
original graph with its own normalization; these are not conflated.

The residual comparison follows in both directions from |1-w|<=2 and
integral log|1-w|=0:

    |M(R_N)-M(Z_N)|<=log4.

For the reverse direction, write M(Z_N) as the integral of
log(|1-w|^2+|R_N|^2)-log|1-w|^2 before bounding the numerator. No pointwise
lower bound for |1-w| is needed.

These steps are proved. The held L11124 tail and normalization construction
reduces the intended sufficient estimate to

    H1(n) implies A^R_J<=C(n) along cofinal complete head cuts.       (H)

Here every baseline and every retained signed harmonic remains included.
Together with the consumer, (H) excludes a divergent H1 source. The consumer
also says that at any hypothetical divergent source M tends to infinity.
This is the contradiction the upper estimate seeks; it is not a no-supplier
theorem. The conditional statement (H) and the target are equivalent by the
bounded-orbit consumer and vacuity, as detailed in target_and_lattice.

Standing: (H) remains open. Its price has not been replaced by a prime-count
statement below.
