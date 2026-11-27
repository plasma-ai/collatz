---
name: theory/models_computation/growing_burst_arithmetic/L8181_finite_signed_window_descent/_proof
title: "Argument for L8181"
desc: "Complete author argument and exact scope."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T00:55:24Z
---

# Argument for L8181

***

## Finite identities

Write u_k(c)=sum_i c_i epsilon_(i+k), extending the finite digit word by
zeros for identities involving a terminal expansion. Summing the m-step
recurrence against c kills every digit term and gives

\[
Q^m\sum_i c_i y_{i+m}=P^m S(c).
\]

Since P and Q are coprime, Q^m divides S(c). Expanding from the common
terminal point gives

\[
C_L=y_0+\frac RP\sum_{j<L}\lambda^j\epsilon_j,
\qquad
S(c)=C_Lc(\rho)-\frac RP\sum_{k\ge m}\lambda^ku_k(c).
\tag{1}
\]

Both sums are finite. Since R=P-Q, the infinite geometric sum bounding
the first remainder is one, with strict inequality for a finite word.
The second remainder has absolute value at most ||c||_1 lambda^m.
If y_0|c(rho)| exceeds that bound, S(c) is nonzero. Divisibility and (1)
then give the strict upper price in the statement. No unspecified infinite
tail or limiting real value is used.

## Exact root division and its qualification

If c(rho)=0, the primitive polynomial Qz-P divides c in Z[z] by Gauss's
lemma. Write c=(Qz-P)d. The kernel equations become

\[
Q u_{k+1}(d)=P u_k(d)\quad(0\le k<m),
\qquad S(c)=R u_0(d).\tag{2}
\]

Thus u_k(d)=rho^k u_0(d) and Q^m divides u_0(d). The next window kernel
requires every u_k(d), 0<=k<=m, to vanish; by (2) this is equivalent to
S(c)=0. Exact root vanishing alone is insufficient.

The reverse triangle inequality on coefficient l1 norms gives

\[
\|(Qz-P)d\|_1\ge(P-Q)\|d\|_1=115\|d\|_1.\tag{3}
\]

For a concrete failure of unqualified descent take epsilon=(1,0,1),
y_0=29744511, d=(128,243) and c=(-31104,-42665,31104), at m=1.
These are an exact native finite path in the coset y_0=106 mod 115.
Here c(rho)=u_0(c)=0 but u_0(d)=128 and S(c)=14720.

## Two simultaneous smallness conditions

Let H=||c||_1. The first condition in the statement, together with
|c(rho)|<=H rho^(J-1), makes |S(c)|<Q^m, so S(c)=0.
The second and (1) make the integer N=Q^(J-1)c(rho) have absolute value
less than y_0/C_L<=1. Hence N=0. When J>=2, divide as in (2).
Under (m,J,H)->(m+1,J-1,H/115), each normalized smallness inequality
improves by the factor 1/(115P). Repetition reaches a nonzero constant
with zero value at y_0, impossible. For J=1 that contradiction is direct.
No bound on the dimension J is needed for this implication.

Multiplying the two conditions gives

\[
2\frac{y_0+1}{y_0}H^2 P^{J-1-m}<1.
\]

For a nonzero integer c this forces J<=m. Consequently this valid finite
descent theorem does not supply a vector in a generic wide kernel.

## Decoder operation and good dimensions

For a source-zero relation there are integral d and N with

\[
Q^{J-1}c=(Qz-P)d+N,\qquad
N=Q^{J-1}c(\rho),\qquad
Ny_k=-R u_k(d)\quad(0\le k\le m).\tag{4}
\]

Indeed the shifted source sums obey S_(k+1)=rho S_k for k<m, so they
vanish throughout this range. Substitution of the polynomial division
then proves (4). For two independent source-zero relations c_1,c_2
with nonzero N_1,N_2, let g=gcd(N_1,N_2). Their combination

\[
h=(N_2/g)c_1-(N_1/g)c_2=(Qz-P)d
\]

descends to the next kernel and satisfies

\[
\|d\|_1\le
\frac{|N_2|\|c_1\|_1+|N_1|\|c_2\|_1}{115g}.\tag{5}
\]

The output d need not remain source-zero. This is an operation with a
price, not an estimate for its initial inputs or its eventual useful height.

If the (m+1)-square leading digit Hankel matrix is nonsingular and
J>=m+2, the source functional cannot vanish on the entire rational window
kernel. Otherwise y_i=sum_(h<m) b_h epsilon_(i+h) for 0<=i<J.
The source recurrence then makes the nonzero polynomial
(Qz-P)sum_(h<m)b_h z^h-R annihilate the first m+1 digit rows. It is
nonzero because its value at rho is -R, contradicting the good minor.
In particular all relations with

\[
\big((y_0+1)\rho^{J-1}+\lambda^m\big)\|c\|_1<Q^m
\tag{6}
\]

are source-zero, but they cannot span the whole kernel at such an order.
Their exact-root or near-root status does not construct the last direction.

On a hypothetical infinite positive path, an eventually periodic digit
tail is impossible: a period of length ell gives Q^ell Y'=P^ell Y+B
with B>=0. The positive integer Z=(P^ell-Q^ell)Y+B then obeys
Z'=rho^ell Z, forcing Q^(ell r) to divide fixed Z for every r.
A rational recurrence on a finite alphabet is eventually periodic, since
its finite window state determines the next state. These are qualitative
observations; they give no height for a short escaping relation.

## Native scope and controls

For the balanced paired-burst calibration, y=115v-9, x=36v-5 and
y_0=106 mod 115. Its original is x_0=(36y_0-251)/115. Exact transition
guards y_j=-epsilon_j mod 128 are retained. The finite signed estimate
uses positivity of this ordinary integer, not just a two-adic word.
Its proof algebra also holds with other coprime P>Q and positive carry
P-Q; that fact alone cannot distinguish the Collatz target from controls.
The shared evidence checks the actual signed and quinary affine maps.
No statement here excludes every infinite calibration path or proves L529.
