---
name: theory/g0_cycles/L2833_least_cycle_jacobi_selector/_refutation
desc: "An explicit forcing-1753 cycle, complete least-period bounds and an empty 126-word half cell."
tags: []
sources: []
created: 2026-10-27T10:00:13Z
updated: 2026-10-27T10:00:13Z
---

# theory/g0_cycles/L2833_least_cycle_jacobi_selector/_refutation

***

## Witness and half-cell failure

Take $d=1753$ and the word

$$
w=(1,1,1,1,1,1,1,4,1,3,1,4).
$$

It gives the positive ordinary cycle

$$
2599,4775,8039,12935,20279,31295,
47819,72605,13723,21461,8267,13277.
$$

The exact recurrence $2^{w_i}x_{i+1}=3x_i+1753$, including its closing
edge, is checked directly. All twelve values are distinct and exceed
1753. Here $t=6$, $a=10$, $D=2^{10}-3^6=295$ and
$M=2^{10}+3^6=1753$. The height sequence is nonconstant and
$\gcd(1753,295)=1$. Every $(1753/x_i)=+1$, and each adjacent pair is
coprime. Hence both local identities that would hold at unit forcing,

$$
\left(\frac{x_{i+1}}{x_i}\right)
=\left(\frac2{x_i}\right)^{w_i},\qquad
\left(\frac{x_i}{x_{i+1}}\right)
=\left(\frac{-3}{x_{i+1}}\right),
$$

hold at every phase. They follow generally with the additional forcing
symbols $(d/x_i)$ and $(d/x_{i+1})$ by reducing the ordinary recurrence
modulo the two adjacent values. The evidence computes the symbols by
the exact Jacobi algorithm, without factoring the cycle values.

There are $\binom95=126$ positive words of length six and total ten.
The evidence enumerates all of them and checks that none has
$295\mid1753\rho(v)$. Positivity and exact ordinary integrality of
a half target would require this divisibility, so the half cell is empty.

## Complete leastness reduction

For any positive ordinary forcing-$d$ cycle of primitive period $n$,
minimum $m$ and total exponent $k$, multiplication of the recurrences
gives

$$
2^k=\prod_{i=0}^{n-1}(3+d/x_i)
\le(3+d/m)^n,\qquad 2^k>3^n.
$$

Thus $k\ge k_0=\lfloor\log_2(3^n)\rfloor+1$ and

$$
(3m+d)^n\ge2^{k_0}m^n.
$$

The ratio $(3+d/m)^n$ decreases strictly to $3^n<2^{k_0}$.
There is therefore a finite largest integer bound $B_n$ satisfying
this inequality. The evidence computes it by exact integer binary
search, verifies the inequality at $B_n$ and its failure at $B_n+1$,
then follows every odd starting value $m\le B_n$ for $n$ exact steps.
A return is retained only if the $n$ values are distinct and $m$ is
their minimum. Every primitive positive $n$-cycle must occur in this
finite enumeration; no upper bound on other values of the cycle is
assumed.

At $d=1753$, the bounds for $n=1,\ldots,12$ are

$$
1753,1753,10028,4821,55769,10028,
6230,20764,10028,55769,16110,10028.
$$

The only cycle at period one is the fixed point 1753. There are no
primitive cycles at periods two through eleven. At period twelve the
enumeration gives 25 cycles, all of total exponent twenty, including
the displayed witness. This proves the required global leastness
within the changed map.

The same reduction at $d=59$ gives bounds
$59,59,337,162,1877,337$ for periods one through six. Only the fixed
point occurs below six, and there are six primitive six-cycles, all of
total exponent ten. Thus the familiar forcing-59 controls also retain
least nontrivial period. The forcing-11 eight-cycle has no such
leastness: $1\to7\to1$, word $(1,5)$, is a shorter two-cycle.

These are finite computational deductions with the displayed complete
reduction, at author-recorded standing. None supplies an ordinary unit
source. The tested characters and leastness are insufficient substitutes
for that missing premise.
