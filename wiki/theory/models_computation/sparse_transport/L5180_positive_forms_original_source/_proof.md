---
name: theory/models_computation/sparse_transport/L5180_positive_forms_original_source/_proof
title: "Proof: Positive forms with the original source retained"
desc: "A positive approximation criterion, exact changing-code transfer and ternary-content pullback identify the missing short-vector estimate."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: Positive forms with the original source retained

***

## Positive approximation and negative rationals

Put m=2^V. The minimum exists because (m,0) is feasible. If H=-p/r,
then pA+rB is a strictly positive integer divisible by m. Hence
m<=max(p,r)(A+B), giving the asserted bound.

For the converse let Lambda={(A,B) in Z^2:AH=B mod m}, an index-m
lattice. Choose a shortest nonzero vector u. It is primitive in Lambda,
so complete it to a basis u,v and reduce v by an integral multiple of u
until |u dot v|<=|u|^2/2. Shortness gives |v|>=|u|, and therefore

\[
m^2=|u|^2|v|^2-(u\mathbin{\cdot}v)^2\ge3|u|^4/4.
\tag{1}
\]

A nonzero vertical vector has length at least m, impossible in (1)
for m>=2. Change sign so u=(r,b) has r>0. If b>=0, then
r+b<=2 sqrt(m), which gives mu_V>=V/2-2 with room to spare.

Otherwise u=(r,-p), p>=1. Orient the second basis vector so its
determinant with u is m. Its coset along u lies on pA+rB=m.
The nonnegative-quadrant segment has A-length m/p. Since
pr<=|u|^2/2<=m/sqrt(3)<m, that segment is longer than its spacing r.
If p>=r, choose its largest allowed A<=m/p; then A>0, 0<=B<p,
and A+B<=m/p+p<4m/p by (1). If r>p, choose its least positive
A<=r; then B>=0 and A+B<=r+m/r<4m/r. Thus either

\[
\mu_V\ge V/2-2,
\quad\text{or}\quad
u=(r,-p),\quad \mu_V\ge\log_2\max(p,r)-2.
\tag{2}
\]

If mu_V is bounded by c at arbitrarily large V, the second alternative
provides p,r<=2^(c+2). One positive pair recurs at unbounded precision,
forcing rH+p=0 in Z_2. Contraposition proves mu_V tends to infinity
for every H outside the negative rationals. The finite Euclidean
candidate algorithm in the evidence is not claimed to compute this minimum.

## Actual source transfer

Let C=16679, Z_t be the actual positive states, K_t=sum_(i<t)k_i,
M_t=K_t+11t and g_t=K_t log2(3)-M_t. The exact inequality
100(3^19-2^30)>C2^19 gives
Z_t+100<=2^g_t(Z_0+100). A code tail associated with this execution
has H_t=1-2048Z_t/C; a sufficiently long finite prefix gives the same
identity modulo the required 2^V. Here Z_t>=2^19. For A>0,B>=0
with AH_t=B mod2^V, the integer

\[
J_t=(C-2048Z_t)A-CB<0
\]

is divisible by 2^V. Therefore

\[
2^V\le |J_t|<2048(Z_t+100)(A+B),\qquad
\log_2(Z_0+100)>V-\log_2(A+B)-g_t-11.
\tag{3}
\]

An infinite actual code and a finite prefix are not interchangeable:
in the latter case V must be within the tail precision supplied by
that prefix. For the natural entry with j=15,
Z_0=3^14 v+7 and R=2^15 v, one has Z_0+100<256R, so (3)
implies log2 R>mu-g_t-19. The actual prior exponent is never omitted.

## Exact pullback with both primes

Write rho_k=2^(k+11)/3^k. The recurrence H_i=1+rho_(k_i)H_(i+1)
pulls (A,B,V) back one step to
(3^k A,3^k A+2^(k+11)B,V+k+11). At depth t it gives

\[
H_0=S_t+\frac{2^{M_t}}{3^{K_t}}H_t,\quad
S_t=\sum_{i<t}\frac{2^{M_i}}{3^{K_i}},\quad D_t=3^{K_t}S_t\in\mathbb Z,
\]

\[
A_{\rm raw}=3^{K_t}A,\qquad
B_{\rm raw}=D_t A+2^{M_t}B.
\tag{4}
\]

These are nonnegative, but a raw height bound is not a primitive height
bound. An odd common divisor can be removed without losing precision.
Impose the second congruence B_raw=0 mod3^K_t. Together with the
binary tail congruence it defines an index 2^V*3^K_t lattice.
After canceling 3^K_t, put a=A and b=B_raw/3^K_t. Exactly

\[
aH_0=b\pmod {2^{V+M_t}},\qquad a>0,\quad b\ge S_ta.
\tag{5}
\]

Conversely (5) makes
B=(3^K_t b-D_t a)/2^M_t a nonnegative integer: reduce (5)
modulo 2^M_t and use the prefix identity. Multiplying (5) by
3^K_t and dividing by 2^M_t gives AH_t=B mod2^V.
The ternary congruence follows from the same formula. Thus the repair
is a bijection with the original binary lattice restricted by a real
slope inequality. It supplies no automatic height gain.

For completeness, let Gamma_V be the binary form lattice and let
Lambda be a rank-two sublattice with v2([Z^2:Lambda])=V. Then
[Gamma_V:Lambda] is odd, so an odd multiple of every Gamma_V vector
lies in Lambda. Conversely an odd multiple in Lambda implies the
vector is in Gamma_V, since odd multiplication is invertible modulo
2^V. Hence the odd saturation of Lambda is exactly Gamma_V.

The positive quadrant remains essential after saturation. For H=-5/7,
V>=6, m=2^V, choose a=3m mod7 in {1,...,6} and b=(m-5a)/7.
The positive vectors (a,b),(a+7,b-5) have determinant -m and
generate Gamma_V. Nevertheless every admissible vector obeys
5A+7B>=m, so mu_V<=log2 7. Thus even a positive basis of full
binary index does not imply a positive vector of square-root height.

Only the transfer paragraph uses the literal 3,+1 recurrence; the
lattice statements hold for general 2-adic H. The negative rational
control prevents them from proving convergence without an arithmetic
height construction for the actual target.
