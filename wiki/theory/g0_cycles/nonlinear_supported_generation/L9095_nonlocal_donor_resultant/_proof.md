---
name: theory/g0_cycles/nonlinear_supported_generation/L9095_nonlocal_donor_resultant/_proof
desc: "Proof and exact scope of L9095."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9095_nonlocal_donor_resultant/_proof

***

The prefix equations are

$$
2^{A_h}n_h=3^h7z+C_h,\qquad
2^{B_j}y_j=3^j5z+C'_j.
$$

Eliminating $z$ gives the displayed resultant identity. The source
coefficient $5\,3^j2^{A_h}$ is a unit modulo odd $y_j$ when
$\gcd(y_j,15)=1$. Hence the identity gives equality of the two
gcds, including prime powers. Since $y_j$ avoids 2, 3 and 5,
every one of its primes is paid by the fixed source exactly when
it divides some $R_{jh}$. This criterion does not bound a target
prime's power by its powers in donor states.

For a single pair write its source states as

$$
n=7z,\qquad u=(21z+1)/4,\qquad
p=7(9z+1)/2^{b+2},\qquad y=(15z+1)/2.
$$

The exact exponent 2 at $n$ gives $z\equiv7\pmod8$; in particular
$y$ is odd. Integer linear combinations of $2y=15z+1$ and the
source numerators show

$$
\gcd(y,u)=1,\qquad
\gcd(y,n)=\gcd(y,p)=\gcd(y,7).
$$

For example $7(2y)-5(4u)=2$, and
$5(9z+1)-3(2y)=2$. Also $\gcd(y,z)=1$ and $y$ avoids 3 and 5,
so denominators that are powers of 2 do not alter these gcd statements.

Modulo 15, $y\equiv8$, whereas powers of 7 have residues
$1,7,4,13$. Thus $y$ has a prime other than 7; that prime divides
none of $n,u,p,2,3$. The obstruction is local: additional source
states can and do pay it. For the first middle the resultants at
$h=0,1,2$ are $-7,-6,42$, and after source exponents $(2,b,2)$
the resultant is $6(21+5\,2^{b+1})$.

At offset $-1$ the middle has residue 7 modulo 15 and the M5 fold
has $y=7$. The positive-offset local obstruction therefore does not
give an exclusion of that native control.
