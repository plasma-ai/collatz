---
name: theory/g0_cycles/L2530_corrected_full_row_transport/_proof
desc: "Proof of corrected simultaneous transport, literal closure and the localization integrality test."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:34:45Z
---

# theory/g0_cycles/L2530_corrected_full_row_transport/_proof

***

For a positive exponent word w of length K and sum A, put

$$
\rho_w=\sum_{i=0}^{K-1}m^{K-1-i}2^{w_0+\cdots+w_{i-1}},
\qquad D=2^A-m^K.
$$

Composition of its affine edges gives

$$
F_w(z)=\frac{m^Kz+b\rho_w}{2^A},\qquad z_w=\frac{b\rho_w}{D}.
$$

Both D and every cyclic carry are odd. Thus each phase of the unique
closed rational word is an odd numerator over an odd denominator after
reduction. In particular its exponent is literal: the identity
$my_i+b=2^{v_i}y_{i+1}$ has 2-adic valuation exactly $v_i$.
This statement includes negative cycles and does not assert positivity.

Set

$$
w_{ij}=c_j2^{E_j(i)-V(i)},\qquad
y_i=\sum_jw_{ij}x_{j+i}+\gamma.
$$

The hypotheses say that the row mass is

$$
\sum_jw_{ij}=1+\frac{(m-2^{v_i})\gamma}{b}.
$$

Using the actual source edge $2^{e_{j+i}}x_{j+i+1}=mx_{j+i}+b$ gives

$$
\begin{aligned}
2^{v_i}y_{i+1}
 &=m\sum_jw_{ij}x_{j+i}+b\sum_jw_{ij}+2^{v_i}\gamma\\
 &=my_i+b.
\end{aligned}
$$

At $i=K$ every weight returns to $c_j$ because both word sums are A,
and every source phase returns to itself. Hence $y_K=y_0$; the calculation
at $i=K-1$ proves the final edge too. Uniqueness of the rational fixed
point identifies this target with the literal word v.

Let $R_D$ be the rationals whose reduced denominators are coprime to D.
When the source is ordinary and the stated coefficient and constant
conditions hold, every displayed target phase belongs to $R_D$: all
additional denominators are powers of two. On the other hand, the closed
word formula puts its denominator among divisors of D. The intersection
is the integers. The carry parity already proves these integers odd.
It is here that an ordinary source, rather than a rational or 2-adic
family, is used. This proves the integrality conclusion.

## What the correction changes

Let $M_e(i,j)=2^{E_j(i)}$, let $B_i=2^{V(i)}$, and define the cyclic
shift $C$ by $(CB)_i=B_{i+1}$, with wrap $(CB)_{K-1}=2^AB_0$.
The whole condition is

$$
M_ec=\bigl[I+(\gamma/b)(mI-C)\bigr]B.
$$

For $m=3$ and $\gamma=b$ the multiplier is $4I-C$. Over a residue
field it kills a mode with eigenvalue 4 when that mode is present.
At the closure mode with eigenvalue 3 its multiplier is 1. Thus it
does not manufacture the divisibility $D\mid b\rho_v$ needed by an
ordinary target. Nor is solvability or invertibility of $M_e$ asserted
for every source.

For a concrete distinction, take
$e=(1,1,1,1,2,3,1,3)$ and $v=(1,2,1,2,2,1,2,2)$, with $D=1631$.
The uncorrected solution has common denominator $96761=7\cdot13823$.
The corrected solution with $\gamma=1$ is

$$
c=\frac{(33632,2520,-16988,7184,4142,-6784,7752,-3812)}{13823}.
$$

Its denominator is coprime to D. The literal target maximum is
$26815/1631$, below the source maximum $51343/1631$, with primitive
period eight on both sides. These are rational examples, not hypothetical
ordinary unit-offset cycles. The
[[research/g0_cycles/higher_support_literal_descent/evidence/_index|retained checker]]
checks the mass identities, all phases, and both end edges directly.
