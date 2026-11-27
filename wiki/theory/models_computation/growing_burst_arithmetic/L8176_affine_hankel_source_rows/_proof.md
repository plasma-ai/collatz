---
name: theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows/_proof
title: "Proof of L8176"
desc: "Author proof with all source, content and height qualifications."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T19:52:10Z
---

# Proof of L8176

***

## All original identities

The complete burst recurrence is

\[
2^{e_t+k_{t+1}}v_{t+1}=3^{k_t}v_t+(2^{e_t}-1).
\]

Multiplication by 2^{a_t}/3^{K_{t+1}} and summation prove

\[
W_t=V+q_t=\frac{2^{a_t}v_t}{3^{K_t}},\qquad
v_2(W_t)=a_t.
\tag{1}
\]

This equality uses odd positive v_t and all native intermediate valuations.
Only powers of three occur in q_t's denominator. A shifted window b uses
these same q_t; it does not introduce a new original at time b.

## Affine degree and primitive coefficients

In the determinant defining D_{r,b}, all occurrences of X multiply the
same all-ones column. By column multilinearity, selecting X in two or
more columns gives zero. Thus D=AX+B. Neither A nor B is asserted small.
All coefficients lie in Z[1/3], so their least common denominator m is an
odd power of three. If A=B=0 there is no row to use.

For a nonzero polynomial divide mD by its full positive content g.
Then gcd(a,c)=1, and substituting V=(n_0+1)/2^{k_0} gives

\[
L(n_0)=\frac{2^{k_0}m}{g\eta}D_{r,b}(V),\qquad
\eta=\gcd(a,2^{k_0}c)=\gcd(a,2^{k_0}).
\tag{2}
\]

Consequently eta is a power of two and L has coprime integer coefficients.
The earlier content g may have primes other than two and three; replacing
it by its two-part in coefficient calculations is not justified.

## Precision and the paid integer inequality

Each term in the native determinant has two-adic valuation
sum_i a_{b+i+pi(i)}. The ultrametric inequality and (2) give

\[
v_2(L(n_0))\ge\nu+k_0-v_2(g)-v_2(\eta).
\tag{3}
\]

Cancellation can increase this valuation; a negative lower bound is simply
uninformative. When D(V) is nonzero, L(n_0) is a nonzero ordinary integer,
so

\[
2^{v_2(L(n_0))}\le |L(n_0)|\le H n_0.
\tag{4}
\]

The last inequality uses n_0>=1 and pays both original coefficients. The
exponent of the original remains one, independently of r. This contrasts
with a product of r positive affine forms, which ordinarily pays n_0^r.
It does not by itself control H, g, or the excess valuation in (3).

## Coherent determinant identity and its scales

Desnanot--Jacobi applied to the Hankel matrix gives the polynomial identity

\[
D_{r+1,b}D_{r-1,b+2}
 =D_{r,b}D_{r,b+2}-D_{r,b+1}^2,\qquad D_{0,b}=1.
\tag{5}
\]

For each nonzero determinant write D=s\ell with s=g/m and primitive
ell=aX+c. Then the scale products s_{r+1,b}s_{r-1,b+2},
s_{r,b}s_{r,b+2}, and s_{r,b+1}^2 remain in (5).
The polynomial identity includes zero determinants without division.
Removing the scales is false on native positive prefixes, as the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/height_gap|explicit coefficient counterexample]] shows.

## Scope and controls

One fixed positive original enters both (1) and (4). Rational or two-adic
realizers do not satisfy the nonzero ordinary-integer inequality (4).
Every finite test replays the actual intermediate parity and tail valuations.
No new original is substituted when r or b changes.

For a general odd multiplier q and carry c in {1,-1}, use
V=((q-2)n_0+c)/2^{k_0} and the signed carry c(2^{e_t}-1).
The same algebra retains the original coefficient q-2. On actual positive
3x-1 and 5x+1 cycles the selected affine rows can vanish at the source.
They are excluded by the explicit nonzero condition before any valuation is
taken. A full-target estimate must additionally exploit the native positive
ternary dynamics; determinant algebra alone transports to these controls.
