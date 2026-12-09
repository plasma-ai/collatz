---
name: theory/spine_potential/L8960_full_window_fourier_concentration/_proof
desc: "An affine fractional-moment bound and a ternary divisor moment prove both Fourier limits."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L8960_full_window_fourier_concentration/_proof

***

Fix 0<beta<1 and write
phi_beta=(2^(-beta)+(3/2)^beta)/2<1. The strict inequality follows
from strict concavity, since the two branch multipliers average to one.

Over n in B_h the first h parity bits epsilon_i are uniform over all
binary words. This follows by successive parity lifting: each specified
word has exactly one initial residue modulo 2^h. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Let c_i be 1/2 or 3/2
according to that bit. The exact affine formula is

```text
z_h(n)=n lambda_h(n)
       +(1/2)sum_(i=0)^(h-1)epsilon_i product_(j=i+1)^(h-1)c_j.
```

Subadditivity of x^beta and n/N<2 give

```text
E_(B_h)[(z_h/N)^beta]
 <=2^beta phi_beta^h
   +2^(-beta(h+1))sum_(j=0)^(h-1)phi_beta^j
 ->0.                                                  (FC)
```

This does not treat n as independent of its word: n/N is bounded
before averaging. The affine terms use only the exact word marginals.

For x>=0, abs(exp(2*pi*i*x)-1)<=2*pi*x^beta. Applying this to (FC)
proves the flat Fourier limit.

For the weighted limit put a(n)=2^v_3(n+1). For
1<q<log_2 3, expansion by divisibility gives

```text
sum_(n=1)^(2N-1)a(n)^q
 =(2N-1)+(2^q-1)sum_(j>=1)2^(q(j-1)) floor(2N/3^j)
 <=4N/(3-2^q).
```

The normalized v average of any nonnegative f is at most
2^(5/4) E_(B_h)[a(n)f(n)]: the denominator is at least
N(2N)^(-5/4), whereas the numerator is at most
N^(-5/4)sum a(n)f(n). Take q=3/2, its conjugate exponent 3, and
beta=1/4. Holder bounds the v average of (z_h/N)^beta by

```text
2^(5/4)[4/(3-2^(3/2))]^(2/3)
             *E_(B_h)[(z_h/N)^(3/4)]^(1/3),
```

which tends to zero by (FC). The same exponential inequality now proves
the normalized v-weighted Fourier limit.

Neither measure here conditions on surviving a half descent. Conditioning,
changing to the transported weight, or retaining a nonuniform main term
changes the hypothesis. The theorem gives no obstruction to those
different estimates or to their iteration with the original threshold.
