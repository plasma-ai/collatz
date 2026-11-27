---
name: theory/models_computation/sparse_transport/L5162_paid_excursion_extension/_proof
title: "Proof: full excursions with an eighth-power record budget"
desc: "The exact excursion formula extends below s=d, and the larger domain 4s>=3d pays its full correction against original source records."
tags: []
sources: []
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T19:30:00Z
---

# Proof: full excursions with an eighth-power record budget

***

Since x is core, t is a positive multiple of four. Hence u is
positive, v2(u)=1 and 3 does not divide u. Put

\[
n_i=1+4^i3^{d-i}u\quad(0\le i\le d).
\tag{1}
\]

Then n0=H(x); for i>=1 the complete literal burst OE sends n_i to
n_(i-1). The finite fibers in L5150 give pi(n_d)=P and Q^d P=x.
The canonical representative H(P) has the literal word
O^(s+1) E (OE)^(d-1) to H(x), for every s>=0. Directly,

\[
H(P)+1=(2/3)^s(2+4^d u)
=\rho t+2(2/3)^s\bigl(1-(4/3)^d\bigr)<\rho t.
\tag{2}
\]

For s>=1, P has first coordinate at least two and its ternary
numerator is 3 mod 4, so P is core. The other d-1 predecessor
states have first coordinate one and distinct units. None is the
absorber. Telescoping gives

\[
\delta_x-\delta_P=(I-L)k,\qquad
k=-\sum_{i<d}L^i\delta_P,\qquad \|k\|_1=d.
\tag{3}
\]

For any output P=(h,w), set N=3^(h-1)w-1. Necessarily
v2(N)=2d is positive even; then u=N/2^(2d-1) and t=2+3^d u
recover x uniquely, proving injectivity also when s=0. Conversely,
for h>=2 these formulas reconstruct a preimage
exactly when the resulting x=(v2(t),t/2^v2(t)) is core and obeys
the desired domain or height test. Since h>=2, N is a ternary unit,
and the recovered u has binary valuation one. Its secondary valuation
is h-1. There is no restriction d<=h-1 for this extended formula.
For h=1 the same converse additionally checks that N is a ternary unit.
For s=0 the formula remains literal, though its output is not core.

## Positive exponent classes

Write r=1+2*3^(d-1)m. The condition of secondary valuation at least
s is exactly

\[
4^{3^{d-1}m}\equiv1-3^d4^{-d}\pmod {3^{d+s}}.
\tag{4}
\]

The base B=4^(3^(d-1)) has v3(B-1)=d and normalized leading
ternary digit one, by induction using (1+3^a z)^3. At each lift
of m modulo 3^k the next three choices change the next digit
bijectively. Thus (4) specifies one m class modulo 3^s, starting
with m=2 mod 3. This last condition preserves exact first depth d.
Two of its next three lifts have exact secondary valuation s, giving
infinitely many positive odd r. No step requires s>=d. Each (r,1)
is core. In particular r=919 has d=4,s=3.

## Contraction and its exact payment

Equation (2) contracts uniformly if rho<1, equivalently

\[
s>\frac{d\log(4/3)}{\log(3/2)}.
\tag{5}
\]

The least such integer is the floor of the right side plus one.
Equality cannot occur, by unique factorization of powers of two and
three. This is an asymptotic threshold for fixed d,s and growing u;
small-u exceptions must use the exact height test.

Raising rho to the eighth power gives

\[
\rho^8\le(8/9)^d
\quad\Longleftrightarrow\quad
2^{13d+8s}\le3^{6d+8s}.
\tag{6}
\]

If 4s>=3d, the ratio of the left integer power to the right is
at most (2^19/3^12)^d<1; 524288<531441. Equations (2) and (6)
prove the strict eighth-power guard when the record is t. At an
evolved state the guard must still be checked against that label's
stored record, which can be smaller than the current t.

For arbitrary admitted rules let g be a positive integer charge,
||k||_1<=g, and 9^g R_new^8<=8^g R_old^8. Original labels remain
distinct after physical mergers and retain their weights a(x).
Multiplying the guards for one label gives

\[
\sum g\le\frac{8\log(H(x)+1)}{\log(9/8)}.
\tag{7}
\]

Records are positive integers and do not increase during actual Q
steps. Each label therefore has finitely many resets. Summing (7)
with its original weight bounds the total correction by 8J/log(9/8).
The moment estimate from L5157 follows also by
sum j2^-j=2, sum v^-2<=2 and sum_(v>=2)(log v)/v^2<=2,
giving J<=4log 2+2.

For clarity, write k_(-1) for all initial corrections and k_t for
corrections after the step to time t+1. Absolute convergence gives
f0=a-(I-L)k_(-1) and f_(t+1)=Lf_t-(I-L)k_t. Consequently

\[
w_N(a)-\sum_{t<N}f_t
=(I-L^N)k_{-1}
 +\sum_{s=0}^{N-2}(I-L^{N-1-s})k_s.
\tag{8}
\]

The killed pushforward contracts ell1; taking norms in (8) gives
twice the total correction bound, also in ell2. This compares whole
vectors and retains every unequal-time merger. Scaling each old
L5157 charge c to g=8c makes its norm bound and guard imply the
new ones; the new excursion has g=d by (3).

## Exact limitations and controls

For d=4,s=3,u=58 the source is x=(2,1175), P=(4,275).
Although rho=2048/2187<1, 4400>(8/9)^4*4700, so the old
charge-d test cannot be applied unchanged. For d=7,s=5,u=4558,
x=(2,2492087) and P=(6,153659) have heights 9968347 and 9834175.
This is a contraction, but 9^7*9834176^8>8^7*9968348^8. Thus
rho<1 alone does not imply this payment rule. On the least s in
(5), -log rho remains bounded while d grows; there is no uniform
linear charge bound from that coefficient's logarithmic contraction.

A nonterminating original atom cannot be killed by a literal reset.
After its finitely many admitted resets it still follows an actual
tail with its original positive weight. The residual energy estimate
is therefore unresolved. The abstract bookkeeping also applies to
control maps when valid rules exist, but their cycles retain quadratic
energy and a simple ray retains linear energy. The new arithmetic
content is the literal 3,+1 identity (1), not a universal norm decay.
