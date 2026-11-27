---
name: theory/models_computation/burst_compression/L11444_native_cutoff_price_obstruction/_proof
title: Proof of L11444
desc: "Exact argument and limitations for an unpaid narrow cutoff with a complete wide repair."
tags: []
sources: []
created: 2026-10-29T14:33:47Z
updated: 2026-10-29T14:33:47Z
---

# Proof of L11444

***

The complete scalar gluing step uses [[theory/models_computation/burst_compression/L11433_complete_scalar_gluing/_index|L11433]]; the finite arithmetic and specified vectors are checked below.

Use $\epsilon_j$ equal to the parity of the number of one bits in $j$,
$C_j=\sum_{i<j}\epsilon_i$, and

$$U_{ik}=\binom{i-k}{2}+C_{M+i-k}-C_M,\qquad
A(Y)_{ik}=Y^{U_{ik}},\quad 1\le i\le n,\quad c\le k\le2n.$$

The exact finite evidence reconstructs the word and exponents. At
$n=32,M=576,c=32$ the terminal pair is strict and $A(8/9)$ has
rank 32 and 33 columns. The retained vector $r$ satisfies all integer
row-cleared equations, $\gcd_k r_k=1$, and $r_{64}$ odd.
Since the kernel is one dimensional, every integral kernel vector is
an integer multiple of $r$. For example, Bezout on its primitive
coordinates shows that any rational multiple which is integral has
integer multiplier. Consequently its height is minimal among nonzero
vectors, and also among terminal-odd vectors. The exact comparison gives

$$\log_2H(r)=20451.967901\ldots>
\log_2R_{32}=19633.173126\ldots.$$

This refutes a paid-vector assertion at every strict cutoff. Every
integral polynomial image lies in this ordinary kernel, so altering
polynomial lifts cannot repair that narrow cutoff's price.

At the same word, order and anchor, $c=2$ is strict and has 63 columns.
The retained 31 integer vectors satisfy all kernel equations and have
rank 31, proving a rational spanning family of the full kernel. Their
maximum height has logarithm $3027.278377\ldots$. One of them has
odd coordinate $r_{34}$ and height logarithm $2316.879017\ldots$.
Both prices are below $\log_2R_{32}$.

Three complete polynomial adjugate charts are reconstructed, divided by
their exact common factors, and joined by the retained scalar Bezout
identity. All adjugate matrix identities, quotient coefficients, degrees
and nonzero factors at $8/9$ are checked. They give scalar gcd one and
a complete integral lift $T$ with

$$\deg T\le12621,\qquad 9^{12621}T(8/9)=r.$$

The explicit factored expression has coefficient height bounded by a
retained exact integer whose logarithm is $69542.122008\ldots$.
The evaluated height remains exactly $H(r)$; no coordinate or scalar
is divided after evaluation. The same verifier also checks supplementary
unpaid narrow primitive generators at $n=36$ and $48$.

This is a finite counterexample and a repair on the same input, not an
infinite integer orbit or a cofinal theorem. It shows why a wide column
interval belongs in the proposed height supplier.
