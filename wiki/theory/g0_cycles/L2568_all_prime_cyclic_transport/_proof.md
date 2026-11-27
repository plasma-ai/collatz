---
name: theory/g0_cycles/L2568_all_prime_cyclic_transport/_proof
desc: "Cyclic-order multiplication is exactly the mass-row system at every prime, including primes dividing the odd period."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2568_all_prime_cyclic_transport/_proof

***

Let w=(a_0,...,a_(K-1)), with a_i positive integers, s_0=0 and
s_i=sum_(j<i) a_j. For odd m>=3 and odd nonzero b, set

    D=2^A-m^K,
    N_w=sum_i m^(K-1-i) 2^s_i,
    x_0=b N_w/D,   2^a_i x_(i+1)=m x_i+b.

Here D is nonzero, odd and coprime to m. Composition proves closure. Each
rotated N is odd, so every phase is an odd rational with odd denominator and
every displayed exponent is its exact valuation. The reduced denominator q
is common to the phases and divides |D|. Positivity is a separate sign condition.

In R, expanding (lambda-m)gamma_w and using the literal rows telescopes all
terms, including the seam lambda^K=2^A. This proves (lambda-m)gamma_w=b u_w.
Multiplication by lambda-m is invertible over Q because D is nonzero.
The order Z[lambda] has the free basis 1,lambda,...,lambda^(K-1). Its gamma
coefficients are integers exactly when every 2^s_i x_i is an integer. Since
the phase denominators are odd, this is equivalent to all phases being
integers. Equivalently b u_w is divisible by lambda-m in this order. It
does not assert x_i in bZ: b=5 and w=(1,1,3) give (19,31,49).

The coefficient of lambda^(K-1-i) in u_w P is

    sum_j 2^s_(i+j) c_j / 2^s_j = (M c)_i.

Reducing a power of lambda by K contributes exactly 2^A, explaining the
extended prefix. This proves the asserted equivalence with no Fourier
inversion, division by K, coprimality hypothesis or invertibility of M.
For singular M it remains an equivalence of solution sets. Since 2^s_j is a
unit in Z[1/2], c is dyadic exactly when all coefficients of P are dyadic.
The same argument holds over Z_(ell) for every odd prime ell, including ell|K.

For a solution c define, using periodic source phases,

    y_i=2^(-t_i) sum_j c_j 2^(s_(i+j)-s_j) x_(i+j).

The source rows and M c=d give
2^(t_(i+1)-t_i)y_(i+1)=m y_i+b. The final row returns to y_0 because both
prefix totals are A. These are therefore the unique literal target phases.
If c is dyadic, their denominators divide q times a power of two. Closed
target denominators are odd, so their common conductor divides q. For
m=3 the same conclusion holds for c in Z[1/6], because closed denominators
are also prime to 3. Integer admission follows when q=1; neither positivity
nor rank follows from this argument.

For the counterexample, K=5,A=11,D=1805 and

    c=(-128,124,-65,173,-64)/40,
    M c=(1,2,4,8,16),   sum c_j=1.

All denominators of c use only 2 and 5, but the source conductor is 361 and
the target conductor is 1805. Thus omitting the prime 5|K loses a necessary
condition. The evidence checks every row, the polynomial product and the
literal source-to-target value. No separate factorwise criterion away from
2K is promoted to an all-prime criterion here.
