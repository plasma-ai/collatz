---
name: theory/g0_cycles/L12168_rational_reset_admission/controls
desc: "A finite ordinary window and a prime-local rational closure retain a target pole; the thirty coefficients cannot be joined by formal clock redistribution."
tags: []
sources: []
created: 2026-10-29T11:35:00Z
updated: 2026-10-29T11:35:00Z
---

# theory/g0_cycles/L12168_rational_reset_admission/controls

***

These controls delimit the [_proof.md](_proof.md) construction. They
do not supply a positive ordinary nonfixed unit source or refute the
complete ordinary implication.

## The common prime can survive local admission

For the unbounded family at r=7, $q=2059=29\cdot71$. The orders of
$2^{40}3^{-25}$ modulo 29 and 71 are respectively 28 and seven.
Odd J therefore does not remove 71. At J=21, m=1, the conductor is
positive and $\gcd(D,q)=71$.

The coefficient is $H=3612669114632303458/55593$. The exact ordinary
finite label-eleven window

$$
Z=9966459953319617216592,\qquad Z'=131223398404391584874937
$$

has $Z,Z'\equiv184\pmod{251}$, $81\mid Z,Z'$ and reconstructed
positive integers

$$
N=415349367710271268662597896192,\qquad
N'=5468697592860249418776070128977.
$$

It has $v_2(N)=11$ and pays the prime 29, yet its proposed low-anchor
target is $183203441943986455105183756848859993/71$.
This window is not a closed ordinary source.

The pole also survives complete rational closure at that prime. Take
the order of $J-m$ fours followed by m elevens, where
$J=47518826196569$ and $m=1398020$. J is odd and divisible by seven,
and $rm=1398020\cdot7$. Its conductor is positive since $2rm<J$ and
$2^{81}>3^{51}$ make

$$
\left(\frac{2^{40J+rm}}{3^{25J+rm}}\right)^2
=\left(\frac{2^{81}}{3^{51}}\right)^J
 \left(\frac32\right)^{J-2rm}>1.
$$

For a normalized affine composition $Z\mapsto AZ+B$, exact powering
modulo $71^3$ gives $v_{71}(1-A)=v_{71}(B)=1$ and
$B/(1-A)\equiv50\pmod{71}$. The rational source is a 71-adic unit,
so $HZ+Y$ still has a pole at 71. The same powering for N gives units
with residues 7,6,37,34485,96 modulo 11,13,191,36791,251 respectively.
These selected prime-local admissions do not make N an ordinary
integer. Other denominator primes remain unexamined. The test defeats
automatic clearance by this prime and the aggregate resonance alone,
not a whole-source ordinary argument.

## Restrictions on assembling the finite pool

For each of the thirty retained coefficients, the exact positive-word
decoder tests the two anchors at labels $0,\ldots,34,64,128,256$.
It finds a word with an odd integer successor correction from both
anchors only at four and the coefficient's own reset label. Destinations
may leave the anchors in this test. Its finite range and integer
successor condition are essential; it is not a classification of all
partial suppliers or rational correction sets.

Changing clocks does not join this pool through a formal identity either.
If a source block has totals $(n,b)$ and its target has totals
$(n+u,b+v)$, comparison of coefficients of Z in
$z_i=(H_iZ_i+Y_i)/251$, with corrections independent of Z, forces

$$
H_{i+1}/H_i=3^u/2^v.
$$

Removing all powers of two and three from each rational H leaves thirty
different rational numbers. No two of these coefficients can therefore
be joined by such a clock redistribution. Periodicity would also require
the sums of u and v to vanish. New coefficients in the same rational
class, different states, or corrections chosen from the actual source
remain outside this obstruction.

Native $3x-1$ cycles through 5 and 17 and $5x+1$ cycles through 13
and 17 are retained as controls. The fixed rational cycle
$(5(1/3)+1)/8=1/3$ prevents transferring the power-three admission
argument to multiplier five. Lack of a native primitive even-even
template antecedent would not itself separate signs or multipliers.
