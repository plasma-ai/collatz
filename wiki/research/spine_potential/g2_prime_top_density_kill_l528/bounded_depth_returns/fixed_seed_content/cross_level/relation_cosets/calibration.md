---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/calibration
title: Globally pd combs with long contact and growing deletion index
desc: |
  An explicit convergent positive-integer family has arbitrary common-future length, odd deletion index 9^m and computable full maximal content.
tags: []
sources: []
created: 2026-10-26T18:15:00Z
updated: 2026-10-26T18:15:00Z
---

# Globally pd combs with long contact and growing deletion index

**Standing.** Author derivation and exact finite tests of an explicit
family. The sources vary and converge. This is a calibration for the
[moving-bank selection problem](_index.md), not a counterexample to L528.
It complements the [single-bank cofactor obstruction](optimization.md).

## Ordinary positive realization and global pd

For $m\ge1$ put $a=9^m$, $b=8^m$, and $B=110$.
Take the finite word

$$
B^m0\,B^m00\,B^m000\,B^m0000.
$$

Its length is $n=12m+10$ and its odd count is $8m$.
Let $E$ be its deposit, so its complete affine map is
$(3^{8m}Z+E)/2^n$.
Choose a sufficiently large nonnegative $K$ satisfying

$$
2^K\equiv E2^{-n}-1\pmod{3^{8m}},\qquad
z_0=\frac{2^n(2^K+1)-E}{3^{8m}}.
$$

The target residue is a unit modulo three: the last five bits are zero,
giving $E2^{-n}-1\equiv1\pmod3$. Two generates the units modulo powers
of three. Indeed, induction by cubing gives
$v_3(2^{2\cdot3^j}-1)=j+1$, so the order modulo $3^\ell$ is
$2\cdot3^{\ell-1}$. An exponent can also be found by lifting one
ternary digit at a time; adding its period makes $z_0$ positive.

Backward evaluation of the word gives integer intermediate values:
the terminal congruence is exactly the odd-divisibility condition on
all inverse odd steps. Inverse zero steps have odd predecessors,
and inverse odd steps have even predecessors. Thus this positive
integer follows the prescribed word, reaches $2^K+1$, then follows
$K$ zero steps to $2$ and the $2,3$ cycle.

There are at most two consecutive ones anywhere in this full orbit.
Hence all depths are at most two. At cuts

$$
(\tau_0,\tau_1,\tau_2,\tau_3)=(0,3m+1,6m+3,9m+6)
$$

the depth is exactly two, so each is globally pd. Their adjacent
contacts are $3m+1,3m+2,3m+3$: after the common block, the successively
longer zero strings separate the cuts in that order.

## Exact minors and relation indices

Use the common initial scale $N=9m+6$.
The block map is $(aZ+4(a-b))/b$. If $u_j=z_{\tau_j}$, and $u_4$
is the terminal value, the successive maps are

$$
u_{j+1}=
\frac{a u_j+4a+(2^{j+1}-5)b}{2^{j+1}b},
\qquad j=0,1,2,3.
$$

Multiplying these affine maps gives the four initial columns.
The absolute three-by-three minors, divided by $2^N$, are

$$
80b^2(a-b),\quad
10b(a-b)(a+12b),\quad
10b(a-b)(3a+4b),\quad
20ab(a-b).
$$

Their gcd is $10b(a-b)$, since $\gcd(a,b)=1$, $a$ is odd and
the remaining integer factors have gcd one.
The minor after deleting the earliest cut is $20ab(a-b)$.

The full value-difference gcd is exactly $2b$, and the deleted one
is exactly $4b$. Their two-primary parts follow from the contacts.
To exclude odd factors, each value-difference gcd divides its
corresponding scaled minor gcd. Possible odd primes are therefore
divisors of $5(a-b)$, and also three for the deleted bank.

If an odd prime divides $a-b$, the displayed maps fix $1$ modulo
that prime. Equality of successive selected values forces this
common value to be $1$. The same conclusion holds for the prime
five: for two successive transition denominators the fixed-point
conditions differ by an invertible power of two, so their common
solution is $1$. In either case the terminal value would be $1$
modulo the prime, contradicting $u_4=2^K+1$.
For the additional prime three, the first two deleted values satisfy
$u_1\equiv0$ and $u_2\equiv2\pmod3$, so their difference is a unit.
No odd factor remains.

[[theory/g2_divergence/L4308_singleton_relation_coset/_index|L4308's saturated minor formulas]]
now give

$$
d=5(a-b),\qquad q=2a,\qquad I=d_{\rm del}/d=a.
$$

In particular $I$ is odd and grows without bound, while the common
future length grows linearly with $m$.

## Complete maximal content

At the first singleton split the branch form is

$$
W=2^{N+1}(a,4(a-b)),
$$

whose displayed direction is primitive. The common-future multiplier
is $a$, and the singleton is even. Thus the complete genuine coset is

$$
a d(1,-z_0)+(r+2aj)\,2^{N+1}(a,4(a-b)).
$$

The deletion identity gives $\gcd(r,2a)=2$.
Every singleton coefficient is therefore a unit modulo three.
The raw first coefficient is odd; the raw second coefficient is a
unit modulo three.

Put $\nu=az_0+4(a-b)$. In unimodular coordinates the determinant is
$-ad\nu$, while the step has only two and three as prime factors.
The block ends at an odd state, so $v_2(\nu)=3m$.
Also $\nu$ and $d$ are units modulo three.
The full determinant has two-primary part $b$ and three-primary part
$a$. The maximal-content formula therefore gives exactly

$$
G=\frac{d\nu}{b}
 =\frac{5(a-b)\bigl(az_0+4(a-b)\bigr)}b.
$$

This is an integer with no factor two or three. It retains the
contribution of the ordinary source; it is not a bound using only
the index or a three-primary surplus.

The [evidence entry point](evidence/main.py) checks the exact scaled
minors, source congruences and value gcds at
$m=1,2,3,4,8,12,20,40$.
At $m=1$ it also reconstructs the full source and saturated lattice
and checks $G$ directly. For larger $m$, modular arithmetic computes
only the source residues needed for the minors and gcds; the complete
source is defined by the displayed formula, not by a floating estimate.

## Consequence for a proposed supplier

Long common futures, an arbitrarily large odd deletion index, and large
full numerical content coexist on globally-pd convergent orbits.
These features do not by themselves distinguish a divergent fixed-source
orbit. A successful selection theorem must account for their height
cost using additional same-source information.
The finite family does not rule out such a theorem.
