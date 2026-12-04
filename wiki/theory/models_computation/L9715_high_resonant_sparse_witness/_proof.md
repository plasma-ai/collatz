---
name: theory/models_computation/L9715_high_resonant_sparse_witness/_proof
title: "Proof of L9715"
desc: "High positive rational cuts do not force the sparse quotient gate."
tags: []
sources: []
created: 2026-10-29T03:30:00Z
updated: 2026-10-29T03:30:00Z
---

# Proof of L9715

***

The exact word is the concatenation program in the linked evidence asset
`assets/high_resonant.json`. Its leaves are P and QQ, and each remaining
node concatenates two earlier nodes in application order. This specifies
a finite exponent word, not an infinite or limiting object. The checker
evaluates all 56 nodes without materializing the expanded word.

## Counts and native rational closure

In $u=x-c$ coordinates, P is $au$ and Q is $bu+d$ as in
[[theory/models_computation/L9711_sparse_expansion_descent/_index|L9711]].
Here $a=3^{17}/2^{27}$, $b=3^{19}/2^{30}$ and $d>0$.
The program has $s=12422240500$ P leaves and $k=3023699751$ QQ
leaves counted with multiplicity, giving

$$
(n,E)=(17s+38k,27s+60k)=(326078679038,516822478560).
$$

For each concatenation, count sums and the first/last QQ locations
certify that every cyclic P-run has length four or five and every
Q-run length two, including the cyclic seam. Thus the only nontrivial
common Q-run divisor is two.

Compose the centered affine maps using outward dyadic intervals of
width units $2^{-256}$. For nonnegative intervals, multiplication
rounds the product of lower endpoints down and that of upper endpoints
up. The final slope interval lies strictly between zero and one and
the translation interval is strictly positive. If these intervals are
$[a_-,a_+]$ and $[b_-,b_+]$, then the centered fixed point lies in

$$
\left[\frac{b_-}{1-a_-},\frac{b_+}{1-a_+}\right].
$$

The interval evaluation proves

$$
1192155932623<x_0<1192155932624.
$$

Thus the closed cycle is positive and definitely nonordinary. Positive
closed exponent words have odd numerator and odd denominator at every
phase: the rotated closed-word numerator is a power of three plus
even terms, and its conductor is odd. Their equations then give the
exact stated native valuations, including at all unexpanded phases.

## Every macro cut is high

Alongside each map, retain a lower bound for every prefix multiplier.
For a concatenation XY, this bound is the minimum of the bound for X
and the total multiplier of X times the bound for Y. All centered
translations are nonnegative. Multiplying this bound by the lower
centered fixed-point bound therefore bounds every P/QQ boundary cut.
The internal Q in QQ increases a positive centered cut, so the same
bound covers every P/Q cut. The retained exact calculation gives

$$
x>926004444331
$$

at every macro cut. The actual necessary ordinary P/Q native floors,
including incoming exponent three, are 570425339 and 268435451,
obtained from their exact outgoing cylinders and $x\equiv2\pmod3$.
The witness exceeds both. This is a rigorous rational interval certificate;
no approximate logarithm is used by the checker.

## The quotient still fails at every valid cut

Let $J=2236003291$. Trial division through its integer square root
certifies it prime. Modulo J, $b=-1$ and $a=-8/9$; the latter has
order $124222405=5\cdot24844481$. Modular exponentiation and the
two proper prime-factor reductions certify that order.
The same program is evaluated modulo $J^3$. If its centered map is
$u\mapsto Au+B$, this gives

$$
v_J(1-A)=v_J(B)=1,\quad
\frac{B/J}{(1-A)/J}=1033595096\pmod J.
$$

The denominators of the affine coefficients are J-units, so
$v_J(D)=1$ as well. The source fixed point is J-integral and
$x_0\equiv671888678\pmod J$. An independent uncentered evaluation
of the same program gives the same centered translation.

For $h=2,i=1$, the L9711 map is $H(x)=c+\lambda(x-c)$ with
$\lambda=1+(1-a)2^{30}/(aJ)$. It has $v_J(\lambda)=-1$,
whereas c is J-integral and $x_0-c$ is a nonzero J-unit. Therefore
$v_J(H(x_0))=-1$. P multiplies the centered residue by a unit and
QQ acts as the identity modulo J. Every valid recurring cut in the
grouping is reachable by these operations, so the same failure holds
at every such cut. A cut inside a QQ pair cannot begin a new cyclic
parse by P and QQ; the run length is exactly two.

The h=2 target retains the exact same-count height formula of L9711;
the failed condition is integrality. This witness refutes the proposed
replacement of global ordinary integrality by local J-integrality and
high native floors. It supplies no counterexample to the ordinary
quotient condition itself.


[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/evidence/_index|Executable evidence]] reconstructs the finite exact calculations used here.
