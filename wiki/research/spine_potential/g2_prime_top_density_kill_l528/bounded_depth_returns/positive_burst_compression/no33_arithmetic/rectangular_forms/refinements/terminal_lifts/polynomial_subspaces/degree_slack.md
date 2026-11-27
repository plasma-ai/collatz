---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/degree_slack
title: "Arithmetic specialization, degree slack and odd free inputs"
desc: "Permanent image index and an intrinsic generator-height example invalidate two shortcuts; saturated prolongation and a fully priced odd-input condition remain available."
tags: []
sources: []
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T18:52:15Z
---

# Arithmetic specialization, degree slack and odd free inputs

***

## Permanent image index

[[theory/models_computation/burst_compression/L4491_permanent_specialization_index/_index|The exact index-seven theorem]]
uses the terminal window $0011010011010$, $n=6$, columns $4,\ldots,12$.
Its polynomial image is a proper subgroup at every degree, and exactly an
index-seven subgroup at all degrees at least 42. Two more retained windows,
$0100110100110$ and $0110100110100$, have analogous differentiated
prime-seven obstructions.

This also defeats the criterion that exceeding every rational and modular
minimal index forces integral specialization onto the full ordinary
kernel. The first six-column minor of the displayed exponent matrix has
lowest nonzero coefficient one. Hence row rank is six over every prime
field. Over any field the sum of kernel minimal indices is at most the
maximum degree of a six-minor, bounded by $6\cdot61=366$. Nevertheless
the differentiated restriction survives at degree 366 and beyond.

The repair is to retain the finite index and ask for the rational
directions or actual odd vector needed by the consumer. Index seven does
not itself obstruct either. Saturating a coefficient kernel and saturating
its evaluated image are different operations.

## A primitive minimal generator can be expensive

For the Thue-Morse word $\epsilon_j=s_2(j)\bmod2$, take $n=6$, $M=108$
and columns $4,\ldots,12$. Exact coefficient ranks give
$\dim K_{35}=0$, $\dim K_{36}=1$, $\dim K_{37}=4$.
The primitive integral generator of $K_{36}$ has a coefficient of bit
length 72. Every integral generator in this one-dimensional minimal-degree
space is an integer multiple of it.

For a scalar polynomial of degree at most $d$, root expansion gives
$H(P)\le2^d\mathcal M(P)$. The vector Mahler measure, defined by the
geometric mean of the Euclidean norm on the unit circle, is at least the
measure of each component. Thus this generator's measure exceeds
$2^{71-36}=2^{35}$.

Each row of the six-by-nine monomial matrix on the unit circle has norm
three. Hadamard bounds the row exterior measure by $3^6=729$. Dividing
its common integer polynomial factor cannot increase this measure, since
a nonzero integer polynomial has Mahler measure at least one. Complementary
minors give the primitive kernel exterior vector with the same bound.
Therefore this exterior measure cannot bound each primitive degree-minimal
generator's measure with factor one. Clearing a rational polynomial basis
can introduce a large scalar exterior content.

The retained generator also defeats automatic erasure of the coefficient
cost by the full evaluated gcd: $9^{36}R(8/9)$ has gcd one and bit length
184, whereas the degree-only denominator has about 114.12 bits. This is
still within the generous finite $R_6$ budget. It refutes the shortcut,
not every cofinal paid-family estimate or a higher-degree redundant family.

## Exact saturated prolongation

Let $d_{\max}$ be the largest rational minimal index. For $L\ge d_{\max}$,
the predictable-degree property of a column-reduced polynomial basis gives

$$K_{L+1}(\mathbb Q)=K_L(\mathbb Q)+YK_L(\mathbb Q).$$

Intersecting this rational span with the integer coefficient lattice gives

$$K_{L+1}(\mathbb Z)
=\operatorname{sat}\bigl(K_L(\mathbb Z)+YK_L(\mathbb Z)\bigr).$$

Each space on the right spans its rational counterpart: clear all
denominators of a rational coefficient vector. This proves the equality,
including every prime in the saturation. The spanning sup-norm cost need
not increase under the shift itself, but specialization still costs the
new $9^L$. Thus this identity is a method for exact degree padding, not a
uniform evaluated-height estimate. It applies only after the largest
rational index; average degree does not identify that threshold.

## Terminal unit graph with its original coordinate price

The [[theory/models_computation/burst_compression/L4498_uniform_integral_graph/_index|uniform integral graph theorem]]
uses the adjacent support $c,\ldots,2n$. For $n\ge6$ divisible by three,
set $c_0=n-\lceil n/2\rceil+1$, $h_0=1-c_0$, and use $c=c_0+1$ exactly
when the adjacent bits $(\epsilon_{M+h_0-1},\epsilon_{M+h_0})=(1,0)$.
With $h=1-c$ and $s=h+\epsilon_{M+h}\le0$, normalize by

$$b_\ell=u_{h+\ell}-u_h-s\ell,\qquad
Y^{u_{h+i-j}}=Y^{u_h+si}Y^{b_{i-j}}Y^{-sj}.$$

The binary bounds give $b_k\ge(k-1)(k-2)/2$ and
$b_{-k}\ge k(k-1)/2+1$. On $|Y|=1/8$, weighting entries by
$(2/5)^{i-j}$ bounds the off-diagonal norm by $63/64$. The integral
normalized graph $H$ consequently satisfies

$$|[Y^t]H_{ij}|\le64(2/5)^{j-i}8^t\quad(i<n,j\ge n).$$

Returning to original coordinates multiplies by $Y^{s(i-j)}$, a
nonnegative shift that preserves the bound and integrality. An exact
polynomial relation with free coefficient height $H_f$ obeys

$$\|R\|_{\rm coeff}<64\,8^LH_f,\qquad
\|9^LR(8/9)\|_\infty\le576\,72^LH_f.$$

The graph estimate does not ensure polynomial termination. For
$R_L=(-[Gf]_{\le L},f)$ let $\Psi_L(f)$ retain every coefficient of
$AR_L$ above $L$, through $L+\max u_{i-k}$. Then $\Psi_L(f)=0$ is
exactly the termination condition.

## A sufficient odd-input selector, still open

For each fixed binary word, [[theory/models_computation/burst_compression/L4662_cofinal_odd_free_input/_index|the cofinal selector]]
asks for such $n$ and

$$f_0(0)\text{ odd},\quad H_f\le2^{\lfloor7n^2/2\rfloor},\quad
L\le\lfloor5n^2/2\rfloor,\quad\Psi_L(f)=0.$$

Its complete price divided by $R_n$ is at most
$64(27/32)^{n^2}<2^{6-n^2/5}<1$ for $n\ge6$, using $27^5<2^{24}$.
The actual free coordinate $c+n$ remains odd after specialization.
L4486's proof applies to this adjacent support, and L4485 certifies the
nonzero entire remainder. L4493's original cofinal integer consumer
still retains $E,V$ and the fixed $|w|+1$. No existence claim is supplied
by this conditional implication.

The exact retained witnesses are:

| Word | $n$ | $c$ | $L$ | Free coefficient bits | Whole coefficient bits |
| --- | ---: | ---: | ---: | ---: | ---: |
| Thue-Morse | 6 | 5 | 48 | 12 | 12 |
| $1010010100$ repeated | 6 | 4 | 40 | 5 | 5 |
| packet | 6 | 4 | 43 | 4 | 4 |
| Thue-Morse | 9 | 5 | 86 | 20 | 20 |
| $1010010100$ repeated | 9 | 6 | 92 | 14 | 14 |
| packet | 9 | 5 | 87 | 5 | 5 |
| Thue-Morse | 12 | 7 | 159 | 59 | 59 |
| $1010010100$ repeated | 12 | 7 | 152 | 33 | 34 |
| packet | 12 | 7 | 159 | 11 | 11 |

The complete finite bit lists, including the packets, are inputs rather
than implicit generator conventions. Every row has an odd free constant,
zero polynomial residual and the full sufficient price. These tests lie
below the asymptotic consumer threshold and prove no integer-source
exclusion. The word printed with ten bits has least period five.

This selector and the primitive-subspace selector are distinct sufficient
conditions. Neither is proved cofinally, and no reverse implication from
binary-ramp exclusion is asserted.
