---
name: theory/models_computation/L7740_arithmetic_ladder_divisibility_bound/_proof
title: "Finite divisibility bounds for arithmetic-progression block ladders: proof"
desc: "Author-recorded derivation with exact integer guards and scope limitations."
tags: []
sources: []
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# Finite divisibility bounds for arithmetic-progression block ladders: proof

***

This proves [[theory/models_computation/L7740_arithmetic_ladder_divisibility_bound/_index|the stated claim]] at author standing.


Write $g(A)=(81A+65)/64$ for $A\equiv15\pmod{64}$ and
$h(A)=A/2$ for even $A$. Tops are ordinary positive integers representing
the native integer $4A$. The $g$ word is literally $001111$, and $h$ is
one even step. A **raw exit** is an odd top not congruent to $15$ modulo
$64$; it need not represent a native orbit reaching one.

For a word $W$, its affine triple $(a,d,c)$ means $W(A)=(aA+c)/d$.
All denominators are powers of two and all multipliers are odd. If an
intermediate rational top has negative $2$-adic valuation, every later
letter keeps that valuation negative. Hence final integrality forces all
earlier guards. Positive offsets preserve positivity, and native block
boundaries $4A\ge4$ preserve the halt guard. This concerns one fixed
integer source, not changing realizers of successive word segments.

The triples of $H$ and $J$ are
$(531441,524288,1029665)$ and $(43046721,33554432,100442225)$.
Write $\lambda_X=a_X/d_X$, $r_X=c_X/(a_X-d_X)$, and $Y=A+r_J$.
At consecutive rung boundaries the exact recurrence is

\[
Y_{k+1}=\lambda_H\lambda_J^{m+kd}Y_k+E,\qquad
E=(\lambda_H-1)(r_H-r_J)=\frac{34543665}{18984578}\ne0.
\]

Put

\[
q=\lambda_J^{-d}=\frac{2^{25d}}{3^{16d}},\qquad
z=\lambda_H^{-1}\lambda_J^{-m}=\frac{2^{19+25m}}{3^{12+16m}}.
\]

Both belong to $(0,1)$ and have positive $2$-adic valuation. The
irrationality criterion of
[[theory/models_computation/L7739_partial_theta_irrationality/_index|L7739]]
holds because $3^{32d}<2^{75d}$. Reversing $K$ rungs gives

\[
Y_0=z^Kq^{K(K-1)/2}Y_K
       -E\sum_{j=1}^Kz^jq^{j(j-1)/2}.
\]

For two-adically integral rational tops, $Y_K$ is also two-adically
integral, since $r_J$ has odd denominator $9492289$. The first term
tends to zero. An infinite ladder would therefore force
$1-Y_0/E=F(z)$, contradicting irrationality. A finite preceding
rational affine path preserves rationality, so eventual ladders are
excluded too. The formal infinite word has a two-adic realizer; the
result proves that it is irrational.

## Effective prefix bound

For an ordinary positive source $A$, the proposed series target is

\[
1-Y_0/E=U/V,\qquad U=-18984578A-166340785,\quad V=34543665.
\]

In the notation $q=u/v,z=r/s$, put $\beta=25d$, $\gamma=19+25m$.
Choose $N\ge1$ satisfying the exact integer inequality

\[
2^{\beta N(3N+1)/2+\gamma(2N+1)}
 >v^{N^2}s^N2^N\bigl(|U|+(N+1)V\bigr).
\]

Such $N$ exists by the strict quadratic comparison in L7739, so
successive exact testing is a terminating algorithm. A prefix of $K$
complete rungs makes $U/V$ agree with $F(z)$ to valuation at least
$\gamma K+\beta K(K-1)/2+1$, using $v_2(E)=-1$. For $K=2N+1$
this exceeds $e_N$ from L7739. Since $Q_N(z)$ is a two-adic unit,
the integer $S_N(UQ_N-VP_N)$ then has valuation exactly $e_N$.
The displayed inequality bounds its absolute value below $2^{e_N}$,
a contradiction. Thus $2N+1$ complete rungs are impossible. Simulating
up to that bound, including the final partial rung, computes the last
matching prefix on this source.

## Controls

For $3x-1$, the literal offsets and $E$ change sign while the slopes
are unchanged; $E\ne0$, so the irrationality argument still applies.
For $5x+1$, the literal $g$ is $(625A+203)/64$, and the criterion is
$5^{32d}<2^{75d}$, also true. These conclusions exclude the specified
nonperiodic ladders on the controls, not their periodic cycles.
The separate constant-gap argument uses positive offsets and must not
be transferred without checking that hypothesis.
