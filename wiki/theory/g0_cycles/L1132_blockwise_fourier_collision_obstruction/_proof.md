---
name: theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/_proof
desc: >-
  Rotation gives two sufficient exclusion criteria. Exact second and
  fourth Fourier moments certify their simultaneous failure on all
  three-block words with sixteen positions and ten ones.
tags: []
sources: []
created: 2026-10-24T14:25:16Z
updated: 2026-10-24T14:25:16Z
---

# theory/g0_cycles/L1132_blockwise_fourier_collision_obstruction/_proof

***

## Rotation and the sufficient criteria

For a binary word $w=(b_0,\ldots,b_{N-1})$ with $K$ ones at positions
$d_0<\cdots<d_{K-1}$, set

$$
D=2^N-3^K>0,\qquad
\rho(w)=\sum_{j=0}^{K-1}3^{K-1-j}2^{d_j}.
$$

Composition of the indicated shortcut branches gives
$T_w(x)=(3^Kx+\rho(w))/2^N$. Thus closure at a positive integer requires
$D\mid\rho(w)$. If $\sigma$ is left rotation, direct cancellation gives

$$
2\rho(\sigma w)=3^{b_0}\rho(w)+b_0D. \tag{1}
$$

Since $D$ is odd and prime to three, membership in the zero residue is
constant on a rotation orbit. A primitive word has $N$ distinct rotations.
For any rotation-invariant family $F$ of primitive words with these totals,
put

$$
h(r)=\#\{w\in F:\rho(w)\equiv r\pmod D\},\quad
M=|F|,\quad N_0=h(0).
$$

Then $N\mid N_0$. Let

$$
S(t)=\sum_{r\bmod D}h(r)e^{2\pi itr/D},\qquad
U=\frac1D\sum_{t\bmod D}|S(t)|.
$$

Orthogonality and the triangle inequality give $N_0\le U$. Therefore
$U<N$ excludes integral closure throughout $F$. Also, defining
$E_2=\sum_r h(r)^2$, a nonzero $N_0$ would give

$$
E_2-M=\sum_r h(r)(h(r)-1)\ge N(N-1). \tag{2}
$$

Consequently $E_2-M<N(N-1)$ is a second sufficient exclusion.

## Exact moment bounds

Define the cyclic convolution and its energy by

$$
c(s)=\sum_{r\bmod D}h(r)h(s-r),\qquad E_4=\sum_{s\bmod D}c(s)^2.
$$

The Fourier transform of $c$ is $S(t)^2$. Parseval, after removing
$S(0)=M$, gives

$$
Q_2:=DE_2-M^2=\sum_{t\ne0}|S(t)|^2,\qquad
Q_4:=DE_4-M^4=\sum_{t\ne0}|S(t)|^4.
$$

For nonnegative numbers $x_t$, Hölder gives
$\sum x_t^2\le(\sum x_t)^{2/3}(\sum x_t^4)^{1/3}$.
Applying it to $|S(t)|$ for $t\ne0$ yields

$$
U\ge\frac{M+\sqrt{Q_2^3/Q_4}}D\qquad(Q_4>0). \tag{3}
$$

In particular, if $ND>M$ and

$$
Q_2^3>(ND-M)^2Q_4, \tag{4}
$$

then $U>N$. This proves a failure of the sufficient Fourier criterion
using integers alone. For comparison, Cauchy--Schwarz gives the upper bound

$$
U\le\frac{M+\sqrt{(D-1)Q_2}}D. \tag{5}
$$

## The complete three-block family

Take $(N,K)=(16,10)$ and exactly three cyclic transitions from one to
zero. These are exactly the words having three nonempty runs of ones and
three nonempty runs of zeros. A nontrivial repetition would have repetition
count dividing $N$, $K$, and three, which is impossible since
$\gcd(16,10,3)=1$. Every such word is therefore primitive.

There are $\binom92$ positive compositions of ten into three parts and
$\binom52$ positive compositions of six into three parts. Choosing a
position for a distinguished one-run start counts each word three times.
Hence

$$
M=\frac{16\binom92\binom52}{3}=1920.
$$

The [evidence program](evidence/main.py) independently constructs the
family by iterating all $\binom{16}{10}=8008$ subsets of one positions,
filtering by the three cyclic transitions, and checking primitivity.
It computes $\rho$ directly, verifies (1) for every retained word,
and accumulates $h$ by residues modulo $D=6487$. It then computes the
finite cyclic convolution by all pairs of occupied residues. This exhaustive
integer computation gives

$$
E_2=2496,\qquad E_4=2109190712,
$$

and therefore

$$
Q_2=12505152,\qquad Q_4=92775188744.
$$

The program checks the exact inequality

$$
12505152^3>(16\cdot6487-1920)^2\cdot92775188744.
$$

By (3)--(4), $U>16$. Meanwhile
$E_2-M=2496-1920=576>16\cdot15=240$.
Thus both sufficient criteria fail for this same family, proving the claim.

**Verification record.** This is an author-recorded proof with a complete
finite computation for the stated family. The program uses explicit checks
that remain active under optimized Python. The analytic inequalities are
proved above; no numerical approximation or external source result enters
the argument. Neither independent review nor a solution of L526 is asserted.
