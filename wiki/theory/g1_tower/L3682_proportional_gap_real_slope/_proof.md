---
name: theory/g1_tower/L3682_proportional_gap_real_slope/_proof
desc: An exact real-tail majorant and separation from positive integers certify individual
  source slopes; cofinal existence remains open. Proof and exact scope.
tags: []
sources: []
created: '2026-10-27T21:40:00Z'
updated: '2026-10-27T21:40:00Z'
---

# theory/g1_tower/L3682_proportional_gap_real_slope/_proof

***

Let $R_U^\infty=A_UX_\infty-C_U$ in the coefficientwise real
completion $F\otimes\mathbb R$. Absolute convergence follows from
$|r|=2^{13/10}/a<1$ at every embedding, and the source remains
supported on $E=\{0,3,8,11,15,16\}$. For $U\in S_h$ the five
descent equations give

$$c_0=c_1\rho_\infty-D\pi(R_U^\infty).$$

At $n\ge5h+5$, bound each root factor in the exact remainder by
$(9/4)$ times its leading monomial. The largest root ratio is
$2^{3/10}<5/4$; this includes the other source string. At $j=2$
the first tail powers are $r^{5h(h+1)/2}z_s^{3h+3}$, and successive
terms have ratio at most $z_1<1$. The other $j$ are smaller.
Projection costs at most two in the weighted coefficient norm,
and each power-basis input has norm below two. Therefore

$$|\pi(R_U^\infty)|\le\nu_h\|u\|_1,$$
$$\nu_h=\frac4{3^{10}}\left(1+\left(\frac32\right)^{10}\right)
\left(\frac94\right)^{2h}
\left(\frac{821}{1000}\right)^{5h(h+1)/2}
\frac{(234/1000)^{3h+3}}{1-234/1000}.$$

The rational substitutions are certified by
$(3\cdot821/1000)^{10}>2^{13}$ and
$(3^{10}\cdot234/1000)^4>2^{55}$. Keeping the exact $r,z_1$
instead gives $\log_2\nu_h\le-\frac52(\log_2 3-13/10)h^2+O(h)$.
The rational majorant is for exact finite certification; its rounded
quadratic rate is not substituted for the sharper exact rate.

Every real reset summand has sign $-\eta$, with first magnitude
$15/a^{10}$. The ratio of consecutive magnitudes is

$$\frac{2^{g_{i+1}}-1}{2^{g_i}-1}\,
2^{g_i}\left(\frac2a\right)^{d_{i+1}}
\le\frac{62}{15}\left(\frac56\right)^{11}<\frac35.$$

Here $g_i\ge4$, its increment is zero or one,
$2^{g_i}<2\cdot2^{3d_{i+1}/10}$, and
$2^{13/10}/a<5/6$ for $a\ge3$. Summing the geometric bound gives

$$\frac{15}{a^{10}}\le|\rho_\infty|<\frac52\frac{15}{a^{10}}<\frac12.$$

For $\eta=1$ and $M\ge1$, $|M-\rho_\infty|>1$.
Thus $|c_1|>D\nu_h\|u\|_1$ implies
$c_1M-c_0\ne0$ for every positive integer. For $\eta=-1$ the
distance exceeds $1/2$, giving the factor-two variant. This uses a
real bound on the coefficients, not equality of real and dyadic banks.

## A limited product-formula estimate

If $A_U=0$ and $C_U\ne0$ in $F$, then $DC_U$ is a nonzero
algebraic integer. Its uniformizer order is at least $20K-O(1)$.
Every archimedean value is at most
$2^{(299/20-(5/2)\log_2a)h^2+O_a(h)}\|u\|_1$.
Its nonzero rational integer norm has at least that dyadic order,
so comparison of the twenty archimedean factors gives

$$\log_2\|u\|_1\ge\frac52\log_2(a)h^2-O_a(h).$$

This does not apply to $A=C=0$, or to projected-null inputs with
$A\ne0$. The latter can have $A$ in the fourteen-dimensional
space cut out by $\pi(At^e)=0$, $e\in E$.

A universal lower bound on $|c_1|/\|u\|_1$ over nonzero-output
inputs is false. Add an arbitrary integer multiple of a nonzero
integral null vector to a fixed nonzero-output input: the output is
unchanged while the input norm tends to infinity. A repair would
bound minimum-size representatives modulo the null lattice. Existence
of suitable representatives cofinally remains open.

## Finite certificate and cyclic controls

The retained sixty-coordinate $h=6$ input passes the exact rational
slope inequality. With its exact projected denominator its common
precision is $1082$, the independently replayed value is $1082$,
and the complete raw norm gives margin $52$. Its raw coefficients
also directly show the absence of a positive integer root. This is
a finite certificate, not a cofinal slope theorem.

The constant-depth $3x-1$ cycle has $(d,g,M)=(2,1,1)$, real reset
ratio $8/9$ and real bank one, so the needed distance is zero.
The $5x+1$ cycle has $(2,3,1)$ and ratio $32/25>1$, so its real
reset series diverges. The real-convergence argument does not apply
to that cycle. Both use their correct integer bank charts.
