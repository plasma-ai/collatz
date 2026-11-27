---
name: theory/g2_divergence/L11556_input_switch_correction/_proof
title: Summable full-cofactor input corrections
desc: Positive affine growth bounds the input switch corrections, while the original source deposits still contain a changing gain ratio.
tags: []
sources: []
created: 2026-10-29T13:31:21Z
updated: 2026-10-29T13:31:21Z
---

# Summable full-cofactor input corrections

***

Let $P,Q,c_0,c_1$ be integers and $F_i(z)=(Pz+c_i)/Q$, where
$P>Q=2^b$, $b\ge1$, $P$ is odd,
$c_0,c_1>0$, $B=c_1-c_0\ne0$, and $v=v_2(B)<b$.
Put $d=P-Q>0$ and $g=P/Q$. Follow one positive ordinary integral
continuation starting at $z_0$, keeping the actual label guards.

At a switchable run start of label $i$, after $S$ blocks, write

$$
A_i(z)=dz+c_i=2^{b\ell+v}u,\qquad
\delta=(c_{1-i}-c_i)/2^v.
$$

Here $\ell\ge1$ is the entire constant run length and $u$ is positive
odd. The identity $A_i(F_i(z))=gA_i(z)$ gives

$$
A_{1-i}(F_i^\ell(z))=2^v(P^\ell u+\delta).
$$

Positive intercepts give $z\ge g^S z_0$, while
$P^\ell u=g^\ell A_i(z)/2^v$. Consequently

$$
\frac{|\delta|}{P^\ell u}
=\frac{|B|}{g^\ell A_i(z)}
\le\frac{|B|}{d z_0}g^{-(S+\ell)}.
$$

Distinct switch endpoints have distinct increasing positive integer
block clocks. Summing the geometric majorant proves

$$
\sum_{\rm switches}\frac{|\delta|}{P^\ell u}
\le\frac{|B|Q}{d^2z_0}.
$$

This includes finite continuations. On an infinite continuation every
factor $1+\delta/(P^\ell u)$ is positive, because the switched affine
quantity is positive. The absolute correction sum is finite. Eventually
the corrections have magnitude at most $1/2$, where the absolute logarithm
is at most twice that magnitude. Therefore the correction product converges
to a positive finite value.

For the three native shifted alphabets the exact parameters are:

| Alphabet | $P,Q$ | $c_0,c_1$ | Sum upper bound |
| --- | --- | --- | --- |
| $\{110,101\}$ | $9,8$ | $4,6$ | $16/z_0$ |
| $\{1101110,1110110\}$ | $243,128$ | $172,136$ | $4608/(13225z_0)$ |
| $\{11110111000,11110110100\}$ | $2187,2048$ | $2224,2352$ | $262144/(19321z_0)$ |

## What this does not pay

The full odd-denominator guard
$2^{b\ell+v}u=c_i\pmod d$ is retained. Neither the estimate nor the
product gives an exit, a decreasing rank, or a bound on regenerated run
lengths. It expresses the input's affine growth with a summable correction.

For an originally paid source $m$, define its native gain
$G_m(s)=3^{O_m(s)}/2^s$ and shifted completion

$$
\mathcal C_m(s)=m+1+
\sum_{\substack{0\le j<s\\T^j m\ {
m even}}}\frac1{2G_m(j+1)}.
$$

Comparing it with the input requires
$1/G_m=(G_n/G_m)/G_n$ at the appropriate original clocks. The changing
factor $G_n/G_m$ is absent from the input correction estimate. The
[[research/g2_original_source_carry/reset_retention/switches|native source tests]]
retain this factor and exhibit cycling paid sources with growing deposits
despite passing finite credit. No whole-source envelope follows.

The proof uses a positive ordinary input and its full cofactor. Its algebra
also applies to other positive expanding affine alphabets; it makes no
convergence claim about them. The separate signed and quinary native-cycle
checks therefore provide no conflict.
