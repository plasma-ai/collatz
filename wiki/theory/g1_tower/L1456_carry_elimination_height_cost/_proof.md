---
name: theory/g1_tower/L1456_carry_elimination_height_cost/_proof
desc: |
  Proof of L1456: Bank elimination and complete carry elimination on proportional linear-ramp
  windows require logarithmic coefficient costs linear in selected depth.
tags: []
sources: []
created: 2026-10-24T21:10:00Z
updated: 2026-10-24T21:10:00Z
---

# theory/g1_tower/L1456_carry_elimination_height_cost/_proof

***

The g=1 recurrence is 2^(d_(j+1)+1)m_(j+1)=3^d_j m_j+1. Compose k rows
from i, put D=sum_(a=i..i+k-1)d_a, and write

```
2^K m_(i+k)=x_0+sum_(l=1..k)x_l,
x_0=3^D m_i,
x_(l+1)=3^(sum_(i+l<a<i+k)d_a)
         *2^(sum_(i<=a<i+l)(d_(a+1)+1)),  0<=l<k.     (1)
```

Adjacent carry coordinates satisfy
x_(l+2)/x_(l+1)=2(2/3)^d_(i+l+1). Assume rho=2(2/3)^d_(i+1)<1, as
holds on every sufficiently late ramp. If E is their sum, then

```
E <= x_1/(1-rho)=3^(D-d_i)/(1-rho).                  (2)
```

For an integer relation with nonzero bank coefficient a_0 and height H,
positivity gives x_0<=|a_0|x_0<=H E. Consequently

```
H >= x_0/E >= (1-rho)3^d_i m_i.                      (3)
```

This includes primitive relations obtained by clearing rational denominators;
no restriction on their coefficient signs is imposed.

For every positive-integer realizer of the finite ramp prefix, positive
carries give m_i>=3^S_i/2^T_i, where
S_i=i d_0+i(i-1)/2 and T_i=S_i+2i. Set k=i and
F=sum_(a=i+1..2i)d_a. Then S_i/F tends to 1/3, d_i/F and i/F tend to zero,
and rho tends to zero. Taking logarithms in (3) gives

```
liminf log2 H/F >= (log2 3-1)/3 > 0.                 (4)
```

The finite-prefix seeds may vary with i. Every finite parity prefix has
positive integer lifts, so the statement is not vacuous; it does not
construct one integer realizing the infinite ramp. If k/i tends to infinity,
this particular lower bound can be sublinear in F. No conclusion about all
possible selections follows from (4).

## Carry-only elimination

For k>=2 the vector x=(x_1,...,x_k) in (1) is primitive: x_1 is a pure
power of 3 and x_k a pure power of 2. Let A be a (k-1)-by-k integer
matrix whose rows are independent relations among these coordinates.
Its signed cofactor vector is nonzero and lies in its one-dimensional
kernel. It is therefore a nonzero integer multiple of x. To see that
the multiplier is integral, use an integral Bezout combination of the
primitive coordinates of x.

Hadamard's determinant inequality on each cofactor then yields

```
product_r ||A_r||_2 >= max_l x_l,
sum_r log2 ||A_r||_infinity
 >= log2(max_l x_l)-(k-1)log2(k)/2.                  (5)
```

On a sufficiently late ramp x_1 is the largest coordinate. Its logarithm
is (log2 3)sum_(a=i+1..i+k-1)d_a. For k=i this is
(log2 3-o(1))F, whereas the subtracted term in (5) is o(F).
Thus eliminating all but one carry coordinate by independent integral
relations has linear cumulative logarithmic height even without the bank.

The adjacent relations attain the same leading cost:

```
2^(d_(i+l+1)+1)x_(l+1)-3^d_(i+l+1)x_(l+2)=0.
```

For depth at least 2 their sup norm is 3^d, and the product of these
sup norms is x_1. Also E is odd, since only x_1 is odd, and is not
divisible by 3, since only x_k survives modulo 3. Hence its outside-{2,3}
factor is exactly E and log2 E>=log2 x_1. Merging the positive carry cluster
into one coefficient therefore retains the same linear scale of height.

## Limits and controls

These calculations refute paying a sublinear sum of ordinary coefficient
heights on the specified windows, and refute replacing the entire carry
cluster by a coefficient of sublinear height. They do not prove that the
constant of L1452 grows superlinearly on actual reset chains: its true
losses involve S-adic normalization, denominators and possible cancellation.

The bank lower envelope in (3)-(4) uses positive offset and positive banks.
It is not transferred to 3x-1. The cofactor argument is sign-insensitive
and supplies no cycle exclusion. Multiplier-5 analogues of the coordinate
identities do not supply the multiplier-3 concentration comparison. All
infinite conclusions here concern coefficient costs, not orbit divergence.
