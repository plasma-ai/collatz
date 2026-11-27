---
name: theory/models_computation/growing_burst_arithmetic/L8178_cofinal_rectangular_image_rank/_proof
title: "Proof of L8178"
desc: "Complete author argument with native source and height qualifications."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: "2026-10-27T00:00:00Z"
---

# Proof of L8178

***

## The finite rank implication

Let M have rows (u_{h+j})_{0<=j<=n}, for h=1,...,t, and let K be its
rational kernel. If the displayed affine map on K has rank below two,
there are x,y in Q, not both zero, and b_1,...,b_t in Q such that

\[
x+yq_{t+1+j}=\sum_{h=1}^t b_hu_{h+j},\qquad 0\le j\le n. \tag{1}
\]

Indeed a nonzero functional on Q^2 annihilates the image; its pullback
annihilates K and therefore belongs to the row space of M. Subtract
successive equations and put ell=j+1. This gives

\[
yu_{\ell+t}=\sum_{h=1}^t b_h(u_{\ell+h}-u_{\ell+h-1}),
\qquad 1\le\ell\le n. \tag{2}
\]

The polynomial

\[
R(z)=yz^t-(z-1)\sum_{h=1}^t b_hz^{h-1}
\]

is nonzero. If y is nonzero, R(1)=y. If y=0, the b_h cannot all be
zero, since (1) would also give x=0. Its degree is at most t<n.
Equations (2) make the first t+1 columns of the stated n by n Hankel
matrix dependent. This contradicts its nonsingularity. The same argument
also shows that the leading minor of order t+1 is sufficient when n>=t+1.

No integer-height assertion is used in this finite linear algebra.

## Common cofinal orders

Suppose V is rational and W has the two limits in the statement. An eventual rational
recurrence for u=(E-1)W would give one for W by multiplying its nonzero
recurrence polynomial by z-1. The two-place argument of
[[theory/models_computation/growing_burst_arithmetic/L8177_two_place_hankel_nonvanishing/_index|L8177]]
excludes this: remove every factor z-1 using the two-adic limit, then take
the nonzero real limit. The leading-minor argument in that claim, applied
to the shifted sequence u_1,u_2,..., gives infinitely many nonsingular
leading minors. That argument is purely algebraic and only needs the
absence of an eventual recurrence; it does not require a nonzero limit
for u itself.

Every one of these n works for every 1<=t<n. Thus an aspect t(n) may be
chosen after inspecting the finite native data without intersecting
unrelated cofinal sets. There is no estimate for the next good n.

## Native construction and its prices

Use [[theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows/_index|L8176's exact full-source normalization]]:

\[
W_j=V+q_j=2^{a_j}v_j/3^{K_j},\quad V=v_0,
\quad a_{j+1}=a_j+e_j+k_{j+1},\quad K_j=\sum_{i<j}k_i.
\]

Here every v_j is positive odd and every k_j,e_j is the actual complete
conductor of the same original. For the finite-rank theorem take
qbar_j=q_{2j}, u_j=qbar_{j+1}-qbar_j. On a divergent integer trajectory
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
bounds the carry on distinct literal prefixes. L8177 consequently gives
W_{2j}->L>0 in R and W_{2j}->0 in Q_2. This use of L6000 retains its
author standing and distinct-state hypothesis. For e_j=1, k_j in {2,3},
the geometric estimate in L8177 supplies the real limit directly.

To construct integer rows, fix any nonzero lambda in Q, T=n+t+1, and
d_j=u_j/lambda^j. Choose integers p_i satisfying

\[
\sum_{i=0}^n p_i d_{n+h-i}=0\quad(1\le h\le t).
\]

Then w_j=p_{n-j}lambda^{n-j} is an invertible rational change of variables
to the displayed kernel. The affine output is exactly

\[
A_p=\sum_i p_i\lambda^i,\quad
B_p=\sum_i p_i\lambda^i q_{2(T-i)},\quad
A_pV+B_p=\sum_i p_i\lambda^i W_{2(T-i)}. \tag{3}
\]

For lambda=128/243, all A_p,B_p have odd denominators. If m is their
least common denominator, g=gcd(mA_p,mB_p), and (a,c)=(mA_p,mB_p)/g,
the primitive row has the certificate

\[
b=\min_{p_i\ne0}\{v_2(p_i)+7i+a_{2(T-i)}\}-v_2(g).
\tag{4}
\]

Its paid gain is b-log_2(|a|+|c|). Clearing rational kernel constraints,
changing lambda, or saturating a rational span is not a free operation:
all resulting coefficients and gcds still enter (3)-(4). At good orders
integer kernel vectors with two independent images exist by clearing
denominators of rational vectors. Their useful heights remain unknown.

## Controls and integrality

The finite rank implication is map-independent. Its native application
uses one ordinary positive integer, actual conductors and positive carry.
The normalized sequences on the positive 3x-1 cycles through 5 and 17
have real limit zero; those on the positive 5x+1 cycles through 13 and 17
do not have a finite real limit. They therefore miss a two-place
hypothesis. Finite five-map traces establish no divergence. A formal
two-adic word or a changing family of CRT originals does not supply the
one-source height estimate.
