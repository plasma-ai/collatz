---
name: research/spine_potential/g1_tower_kill_l527/branching_specialization/short_relations
title: "Paid contact relations and the distinguished coordinate"
desc: "Exact finite contact lattices, positive-sign consumers, retained regular witnesses, and the open nonzero-constant height estimate."
tags: []
sources: []
created: 2026-10-28T02:49:22Z
updated: 2026-10-28T06:36:10Z
---

# Paid contact relations and the distinguished coordinate

***

For a complete source $f$, choose integer $A$ of degree at most $L$,
put $B=[Af]_{\le L}$, and impose

$$[Af]_n=0\quad(L<n\le N). \tag{1}$$

Let $a=3^LA(q)$, $b=3^LB(q)$ and retain the full coefficient norm

$$W=\sum_{j=0}^L(|A_j|+|B_j|)2^j3^{L-j}. \tag{2}$$

If $g=\gcd(a,b)>0$, primitive contact loses $v_2(g)$ while cost
becomes $W/g$. No image height substitutes for (2). An original-bank
zero is retained and is not an exclusion certificate.

## The finite consumer and the cofinal target

The [[research/spine_potential/g1_tower_kill_l527/positive_contact/_index|positive-contact argument]]
already uses finite real-source signs to exclude a negative integer bank.
The condition below is a specific sufficient guard whose full coefficient
price is derived directly; it does not claim a new general separation
principle or import the projected-section supplier from that argument.

[[theory/g1_tower/L8884_paid_short_relation_consumer/_index|L8884]] proves a sufficient guard. If $A_0=c>0$ and
$E=c^{-1}\sum_{j\ge1}|A_j|q^j<1$, then $A(q),B(q)>0$ and
$W\le c(1+E)3^L(1+F_L)$. This uses finite sums only.
For $N=\lfloor\rho L\rfloor$, $J=\lfloor\theta L\rfloor$,
$A_1=\cdots=A_J=0$, the sufficient height condition is

$$H(A)\le2^{\sigma L},\qquad
0<\sigma<\min\{\theta\log_2(3/2),\rho-\log_23\}.$$

It gives $E\to0$ and a linearly growing surplus from formal contact
alone. The constant $c$ is paid, and no image gcd is needed.
The concrete strict-TM case
$(\rho,\theta,\sigma)=(17/10,1/5,1/10)$ is [[theory/g1_tower/L8888_tm_nonzero_constant_relation/_index|L8888]], open.

## Saturation and finite construction

With $A_0=1$, the columns $j=L,\ldots,J+1$ of the contact matrix have
entries $f_{n-j}$ for $L<n\le N$. A row-Hermite calculation of its
transpose, retaining the unimodular transformation, produces an integral
section when the pivot divisibility tests succeed, and the full saturated
integer kernel. Solvability is a hypothesis, not a generic theorem.
Even $f_0=1,f_1=3,f_2=4$, $L=1,N=2$ requires $3A_1+4=0$ and has no
integral unit-constant section. These initial coefficients extend to a
complete formal H1 word by choosing later depths tending to infinity.

Weight coordinate $j$ by $w_j=2^j3^{L-j}$, reduce the kernel, then
round an affine section using exact rational Gram–Schmidt. Pull the result
back to every original equation (1). Canonical integer row reduction before
lattice reduction avoids unnecessary intermediate coefficient growth;
its success in finite instances proves no asymptotic estimate.

If $t$ is the negative weighted section, $t_\perp$ its perpendicular
component and $b_i^*$ an orthogonalized basis, nearest-plane rounding has
error $t_\perp+\sum_i e_i b_i^*$ with $|e_i|\le1/2$. Therefore

$$(L-J)\left(\|t_\perp\|^2+\frac14\sum_i\|b_i^*\|^2\right)<9^L \tag{3}$$

suffices for $E<1$. One can also bound the two sign functionals
$(1,\ldots,1)$ and $(F_{L-j})$ directly by their rounding intervals.
The unrestricted whole-box bounds fail in tested regular instances despite
small actual rounding errors. Deleting the low columns first repairs the
finite regular covering tests, but no cofinal bound (3) is proved.

Allowing a free paid $c=A_0$ is weaker than controlling the whole kernel
cover. Saturate the homogeneous system with columns $L,\ldots,J+1,0$;
then seek one short vector outside $A_0=0$. Do not discard zero-constant
rows when testing a known integer bank: they can preserve exact bank roots.

## Eight fully paid regular certificates

The following actual polynomials are in the linked
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|evidence assets]].
Here $N=\lfloor17L/10\rfloor$, $J=L/5$, $H=\max|A_j|$.
The last column is an exact integer lower bound on $N+1-\log_2W$,
rechecked by comparing $2^{N+1-k}$ with $W$. No image gcd or measured
extra contact is used.

| Source | $L$ | $A_0$ | $H$ | Raw surplus greater than |
| --- | --- | --- | --- | --- |
| Period two | 80 | 1 | 320 | 8 |
| Period two | 160 | 2 | 4032 | 16 |
| Period two | 240 | 3 | 39808 | 25 |
| Strict TM | 80 | 1 | 256 | 8 |
| Strict TM | 160 | 3 | 8960 | 16 |
| Strict TM | 240 | 9 | 114688 | 23 |
| Strict TM | 320 | 1 | 367616 | 36 |
| Strict TM | 480 | 40 | 13037568 | 49 |

All eight have $E<1$. Every TM row and the period-two rows with $L\ge160$
meet $H\le2^{L/10}$. At $L\ge160$ even
$(L-J)Hq^{J+1}<A_0$ holds. The period-two source uses
$d_0=2$, $d_{j+1}=d_j+1+(j\bmod2)$ and $g_j=1$.

The 225 retained homogeneous certificates include 209 exact original-bank
roots: 17 bounded-digit $-7$ roots and 192 cycle-bank $-1$ roots. There
are 16 same-sign pairs, 14 satisfying $E<1$. Counting rows with a formal
surplus without their original-bank test would be misleading.
The 46 weighted certificates include nine further exact digit-bank roots,
36 same-sign pairs, and one opposite-sign formal-H1 example.
These are finite author checks, not a cofinal theorem or independent tier.

## Why generic counting does not close the gap

For regular coefficients of size $2^{O(\sqrt L)}$, there are
$n=L-J+1$ variables and $r=N-L$ rows. Integer boxes of side $H$ have
at most $(2nHH_f+1)^r$ possible images. When $n-r$ is a positive linear
fraction of $L$, pigeonhole yields a nonzero kernel vector of height
$2^{O(\sqrt L+\log L)}$. Its constant can be zero.

[[theory/g1_tower/L8889_short_kernel_hyperplane_obstruction/_index|The nonnegative chain countermodel]] has unit image pivots,
a unit-constant integer section, and as many unit kernel vectors as desired,
but every nonzero-constant vector has height at least $2^r$. Thus neither
small first minima nor absence of odd Hermite content closes this gap.
The source coefficients must prevent the distinguished direction from
being expensive. [[theory/g1_tower/L8887_sparse_negative_integer_bank/_index|The sparse negative-bank control]] also rules out a
repair based only on positivity, sparsity and subexponential height.

## Arbitrary H1 remains a separate obligation

The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/controls|complete shallow and logarithmic tests]]
keep every gap factor. The $\beta=2$ logarithmic source has a finite
same-sign weighted certificate at $L=80,J=16,N=136$, with exact primitive
contact 201 and $W/g<2^{147}$, hence surplus greater than 54 bits.
Its $E<1$ guard and whole-box covering test fail. Its homogeneous
same-sign certificate also fails the near-constant guard and the
formal-only surplus test; improved measured contact supplies its finite
surplus. These facts leave a separate source-dependent escape estimate;
they do not transfer the regular height estimate to arbitrary H1. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/contact_normality|sign-free contact consumer]]
can instead use a finite residual character or two independent images.
The near-constant condition on this page remains a sufficient special
case, not a necessary formulation of the hardest gap.

The finite critical ramp at the same $L,J,N$ has an opposite-sign
weighted image. This refutes a claim that every such formal-H1 output is
guarded. It does not refute an eventual statement or an actual-integer
statement: [[theory/g1_tower/L8883_h1_source_ratio_exclusion/_index|L8883]] excludes that balanced ramp as an ordinary
integer source. Sources with unbounded $R_j$ still require their own
paid nonvanishing estimate.
