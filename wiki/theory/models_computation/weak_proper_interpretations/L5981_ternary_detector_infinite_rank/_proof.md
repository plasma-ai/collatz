---
name: theory/models_computation/weak_proper_interpretations/L5981_ternary_detector_infinite_rank/_proof
desc: "Distinct ternary residue roots isolate every binary zero-suffix function."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L5981_ternary_detector_infinite_rank/_proof

***

## 1. An exact odd-step value

For a parameter 1<lambda<=2, write n+1=3^v u with 3 not dividing u and set

    F_lambda(n)=lambda^v u.

This replaces each factor 3 in n+1 by lambda. With alpha=log_3(lambda)>0,

    F_lambda(n)=(n+1)^alpha u^(1-alpha)>=(n+1)^alpha.

It is therefore uniformly proper, even without a separate length clock.
If n is odd, then u is even and C(n)+1=3(n+1)/2, so

    F_lambda(C(n))=(lambda/2) F_lambda(n).

Thus every odd weak comparison holds, with equality at lambda=2. This is
an exact arithmetic identity. At lambda=2, for example, F(3^K-1)=2^K.

The even comparisons fail: F_lambda(8)=lambda^2<=4<5=F_lambda(4).
The challenge is to preserve the odd inequality while restoring every
halving comparison.

## 2. Two natural repairs both fail for the whole parameter interval

First take the infimum over doublings,

    M_lambda(n)=inf_(j>=0) F_lambda(2^j n).

It is proper by the same lower bound. The infimum is attained, because
F_lambda(2^j n)>=(2^j n+1)^alpha tends to infinity. Moreover
M_lambda(2n)>=M_lambda(n), since the former infimum omits the j=0 term.
This really is an infinite-family even-weak value; a truncation is not
being mistaken for it.

Nevertheless, for every 1<lambda<=2,

    M_lambda(13)=lambda^3,
    M_lambda(20)=min(lambda^4,7lambda)>lambda^3.

For 13 the j=1 term has 2*13+1=27. Its j=0 value is 14. Every j>=2
has 2^j13+1>=53, and the general bound

    F_lambda(m)>=lambda^floor(log_3(m+1)),       1<lambda<=3,

puts all those terms at least lambda^3. For 20, j=0,1,2 give 7lambda,
41 and lambda^4. Every j>=3 has 2^j20+1>=161 and therefore value at
least lambda^4. Finally lambda^4>lambda^3 and 7lambda>lambda^3 on the
whole stated interval. The actual odd edge 13->20 refutes the repair.

Second take the maximum down the finite halving chain,

    H_lambda(n)=max_(0<=j<=v2(n)) F_lambda(n/2^j).

It is proper, since it includes F_lambda(n), and satisfies every even
weak comparison. But

    H_lambda(5)=2lambda<=4<5=H_lambda(8),

because the latter chain has F values lambda^2,5,lambda,2. The actual
odd edge 5->8 refutes this repair for every 1<lambda<=2.

The failure is structural: the even closure can expose a new cheap
ternary valuation at a doubling of the source, or a new large value at
a halving of the target. The one-step identity does not control those
different integers. Iterating alternating closures has no proved finite
stabilization or uniform properness bound. Naming its fixed point would
not supply a certificate.

## 3. Exact ternary compression cannot be a finite signed linear series

This checks a specific proposed escape through signed matrices. It does
not exclude arbitrary signed readouts.

Fix 0<lambda<3 and kappa=lambda/3, so kappa!=1. The functions

    f_e(n)=F_lambda(2^e n),          e=0,1,2,...,

are linearly independent over the reals, in every finite selection of
distinct e. Here F_lambda(m)=(m+1)kappa^v3(m+1).

To prove it, suppose sum_e c_e f_e(n)=0 for every positive integer n,
with finitely many coefficients. Fix e=i. Choose k greater than all
v3(2^i-2^j), j!=i, and choose a positive integer n_k with

    2^i n_k+1 = 3^k modulo 3^(k+1).

For j!=i the valuation v3(2^j n_k+1) is a fixed integer r_ij, independent
of k; this follows by subtracting the distinct 3-adic roots -2^(-i) and
-2^(-j). Both n_k and n_k+3^(k+1) have the same valuations in every term.
Subtract the alleged relation at these two positive integers and divide
by 3^(k+1). The result is

    c_i 2^i kappa^k + sum_(j!=i) c_j 2^j kappa^r_ij = 0.

Do this also at shell k+1 and subtract. All terms other than i cancel,
leaving c_i 2^i kappa^k(kappa-1)=0. Hence c_i=0, for each i.

If F_lambda(n) were alpha A_(b(n)) beta in dimension d, then
f_e(n)=alpha A_(b(n)) A_0^e beta would lie in a vector space of functions
of dimension at most d. The independence contradicts this. This includes
signed real and algebraic linear series, and exact polynomial readouts
of finite linear states after their finite tensor lift. It says nothing
about a general nonlinear readout of a state storing n, or another
signed series which suppresses the relevant family without equalling F.

The evidence constructs exact rational isolating differences for
lambda=2 and selections of 2,4,8,12 such functions. The argument above,
not the finite ranks, supplies the all-dimension statement.

## 4. Scope

The finite evidence checks the displayed identities with rational parameters,
the exact infinite infima, and the native bounded cycles of 3x-1 and 5x+1.
The representation argument excludes exact finite signed linear realization
of this detector; it is not a theorem about every signed readout.
