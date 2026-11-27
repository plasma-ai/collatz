---
name: theory/g0_cycles/L2220_cyclic_smith_transfer/_proof
desc: "Proof of the cyclic Smith quotient, exact two-position transfer identity, and adjacent-transfer denominator formula, with general forcing."
tags: []
sources: []
created: 2026-10-26T10:32:49Z
updated: 2026-10-26T10:32:49Z
---

# theory/g0_cycles/L2220_cyclic_smith_transfer/_proof

***

## Definitions and standing

This is the author-recorded proof of
[[theory/g0_cycles/L2220_cyclic_smith_transfer/_index|L2220]].
Fix an odd integer $q\ge3$, an integer $c$, and a word
$e=(e_0,\ldots,e_{K-1})$ with $K\ge1$ and $e_i\ge1$.
Write

$$
A=\sum_i e_i,\qquad S_j=\sum_{i<j}e_i,\qquad
\Delta=2^A-q^K,\qquad
\rho_q(e)=\sum_{j=0}^{K-1}q^{K-1-j}2^{S_j}.
$$

The integer $\Delta$ is odd and nonzero, and is coprime to $2q$.
Let $(C_e x)_i=2^{e_i}x_{i+1}-qx_i$, with cyclic subscripts.
For $K=1$ both entries belong to the same matrix position, so
$C_e=[2^{e_0}-q]$.

## 1. The Smith quotient and ordinary integrality

For $K\ge2$ the determinant has only the diagonal and full cyclic
permutation terms. Hence

$$
\det C_e=(-q)^K+(-1)^{K-1}2^A=(-1)^{K-1}\Delta.
$$

Deleting the last row and respectively the first or last column gives
$(K-1)$-minors of absolute values
$2^{A-e_{K-1}}$ and $q^{K-1}$. They are coprime. Thus the gcd of all
$(K-1)$-minors is one, and the Smith invariant factors are
$1,\ldots,1,|\Delta|$. For $K=1$ this follows directly (the empty minor
is one).

Put $\phi_j=q^{K-1-j}2^{S_j}$. Cancellation of consecutive terms gives

$$
\phi^T C_e=\Delta(1,0,\ldots,0).
$$

Consequently $\phi^T$ modulo $|\Delta|$ vanishes on $C_e\mathbb Z^K$.
Since $\phi_0=q^{K-1}$ is a unit modulo $|\Delta|$, it is a surjection
onto $\mathbb Z/|\Delta|\mathbb Z$. Its kernel has index $|\Delta|$,
the same as $C_e\mathbb Z^K$, so the two subgroups are equal. In
particular

$$
c\mathbf1\in C_e\mathbb Z^K
\quad\Longleftrightarrow\quad
\Delta\mid c\rho_q(e).
$$

This is membership of the actual forcing vector in the full integer
lattice. A collection of congruences at selected primes is not substituted
for it.

## 2. Rational phases, parity and common denominator

Iteration of the affine recurrence gives the unique rational solution

$$
x_i=\frac{c\rho_q(\operatorname{rot}_i e)}{\Delta}.
$$

All its reduced denominators are odd. The recurrence
$x_{i+1}=(qx_i+c)/2^{e_i}$ therefore implies that the denominator at
$i+1$ divides the denominator at $i$; following the cycle proves equality
at every phase. This also proves that one integral phase makes the whole
cycle integral.

If the solution is integral, reduction of each row modulo two gives
$x_i\equiv c\pmod2$. Thus for odd $c$ all phases are odd and
$v_2(qx_i+c)=e_i$. Since every numerator $\rho_q$ is positive, for
$c\ne0$ all phases are positive exactly when $c/\Delta>0$.
For $c=0$ the unique solution is zero. These observations keep positivity
and unit forcing separate from the Smith identity.

## 3. Relative cycles and two-position transfers

For any word $e'$ with the same length and total, let $x'$ solve
$C_{e'}x'=c\mathbf1$ and let $S'_m$ be its prefixes. Subtracting the
two systems and applying the preceding quotient row gives

$$
\Delta(x'_0-x_0)=
\sum_{m=0}^{K-1}q^{K-1-m}2^{S'_m}
       (2^{e_m}-2^{e'_m})x_{m+1}.
$$

Now add one to $e_i$ and subtract one from $e_j$, where $i\ne j$ and
$e_j\ge2$. If $i<j$, exactly the prefixes $S_{i+1},\ldots,S_j$
increase by one. Factoring their sum gives

$$
\rho_q(e')-\rho_q(e)=
q^{K-1-j}2^{S_{i+1}}
\rho_q(e_{i+1},\ldots,e_j).
$$

If $i>j$, exactly $S_{j+1},\ldots,S_i$ decrease by one, giving

$$
\rho_q(e')-\rho_q(e)=
-q^{K-1-i}2^{S_{j+1}-1}
\rho_q(e_{j+1},\ldots,e_i).
$$

The factors outside the segment numerator are units modulo $|\Delta|$.
Conditional on source integrality, target integrality is therefore
equivalent to $\Delta\mid c\rho_q(P)$ for the displayed segment $P$.
For a segment of length $L$, exponent sum $s$, and actual endpoint
phases, its separate affine identity is

$$
c\rho_q(P)=2^s x_{\mathrm{end}}-q^L x_{\mathrm{start}}.
$$

The factor $c$ cannot be omitted. No bound on the segment length alone
follows: both its exponent sum and its endpoint sizes matter.

## 4. Adjacent-transfer denominator

Suppose the changed positions are cyclically adjacent. Rotate the word
so that they are consecutive without crossing the anchor. Only one prefix
changes; thus $\rho_q(e')-\rho_q(e)=u$, where $u$ is a signed product
of powers of two and $q$, hence a unit modulo $|\Delta|$.
Under source integrality,

$$
\gcd(|\Delta|,c\rho_q(e'))
=\gcd(|\Delta|,cu)=\gcd(|\Delta|,c).
$$

By the common-denominator result, every target phase, including after
rotating back, has reduced denominator

$$
\frac{|\Delta|}{\gcd(|\Delta|,c)}.
$$

This includes negative $c$, negative $\Delta$ and $c=0$. In particular an
adjacent transfer from an integral unit-forcing source with
$|\Delta|>1$ cannot preserve integrality. Primitiveness and the method
of selecting the positions play no role in this conclusion.

At a minimum $x_0>1$ of a positive $3x+1$ cycle, one has $e_0=1$ and
$e_{K-1}\ge2$: otherwise the outgoing step would go below the minimum,
or the incoming step could not reach it. Moving one exponent from the
incoming to the outgoing position is legal, and its anchored identity is

$$
\rho_3(e')=2\rho_3(e)-3^{K-1}.
$$

The same denominator conclusion applies. An inequality that decreases
the maximum cannot repair this failure of integer closure for the specified
move.

## 5. Controls and limits

The word $(2)$ gives the trivial $3x+1$ cycle at $1$ with $\Delta=1$.
The words $(1)$, $(1,2)$ and $(1,1,1,2,1,1,4)$ give negative $3x+1$
cycles through $-1,-5,-17$; changing $c$ to $-1$ gives positive
$3x-1$ cycles through $1,5,17$. The adjacent-transfer denominators for
the last two words are respectively $1$ and $139$.
For $q=5,c=1$, $(1,1,5)$ and $(1,3,3)$ give cycles through $13$ and
$17$. Both have $\Delta=3$, and an adjacent unit transfer has denominator
$3$; the two-unit transfer between these words has numerator change
$12$ and preserves integrality.

Nonadjacent transfers can also preserve integrality. For $q=3,c=59$,
the word $(1,1,1,1,1,5)$ has $\Delta=295$ and initial phase $133$.
Its targets $(1,2,1,1,1,4)$ and $(1,1,1,2,1,4)$ have initial phases
$185$ and $149$, both integral. Their relevant length-two segment has
$\rho_3(1,1)=5$, so $c\rho_3(1,1)=295$.
These examples rule out extending the adjacent conclusion to arbitrary
transfers or to a general-forcing assertion about nearly full-length
segments.

The conclusion leaves open an integer-conditioned choice of nonadjacent
or coupled moves that produces a nontrivial smaller positive integer
cycle. That selection assertion is the gap in
[[research/g0_cycles/integral_conductor_systems/_index|the whole-target
argument]], not a consequence of this identity.
