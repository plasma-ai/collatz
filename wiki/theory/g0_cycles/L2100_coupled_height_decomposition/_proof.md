---
name: theory/g0_cycles/L2100_coupled_height_decomposition/_proof
desc: "Periodic and antiperiodic decompositions of both normalized half coordinates using two positive exponent words. Argument and limits."
tags: []
sources: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T06:48:30Z
---

# theory/g0_cycles/L2100_coupled_height_decomposition/_proof

***

## Definitions and source equations

For a word $g=(g_0,\ldots,g_{n-1})$, put $G_j=\sum_{k<j}g_k$ and

$$
\rho_c(g)=\sum_{j<n}3^{n-1-j}2^{G_j}c_j,
\qquad \rho(g)=\rho_1(g).
$$

Unrolling $2^{g_i}v_{i+1}=3v_i+c_i$ gives
$2^{G_n}v_n=3^nv_0+\rho_c(g)$. Thus the rational literal source is
$x_i=\rho(w_i,\ldots,w_{i+2t-1})/(DM)$, with indices read cyclically.
It is positive. This calculation makes no ordinary-integrality assertion.

Write $e=w_i$, $f=w_{i+t}$. Then $h_{i+1}-h_i=f-e$ and
$h_{i+t}=-h_i$. Substitution into the definitions gives

$$
2^{\alpha_i}S_{i+1}=3S_i+1+2^{H_i},\qquad
2^{\alpha_i}U_{i+1}=3U_i-s_i(2^{H_i}-1),
$$

with $S_{i+t}=S_i$, $U_{i+t}=-U_i$, and $H_{i+t}=H_i$.
The choice of $s_i$ at $H_i=0$ changes neither equation.

Both normalized exponents are positive. If the signed heights at an edge
are both nonnegative, $(\alpha,\beta)=(e,f)$; if both are nonpositive,
$(\alpha,\beta)=(f,e)$. On a positive-to-negative crossing,
$\alpha=e-H_{i+1}=f+H_i$ and $\beta=f+H_{i+1}$; the reverse crossing
is the corresponding interchange. These formulas also cover a zero endpoint.
The relation $h_{i+t}=-h_i$ gives $t$-periodicity, and telescoping gives
$\sum_{i<t}\alpha_i=\sum_{i<t}\beta_i=a$.

## Decomposition

The periodic solution for either word $g$ is unique because $D\ne0$;
its initial value is $z^g_0=\rho(g)/D$. The antiperiodic solution is unique
because $M\ne0$, with $y^g_0=-\rho_s(g)/M$.

Since $\beta_i=\alpha_i+H_{i+1}-H_i$, the sequence $2^{H_i}z^\beta_i$
obeys the $\alpha$ recurrence with forcing $2^{H_i}$. Adding the recurrence
of $z^\alpha$ gives exactly the equation for $S$. Uniqueness proves

$$S_i=z^\alpha_i+2^{H_i}z^\beta_i.$$

Likewise the difference $y^\alpha_i-2^{H_i}y^\beta_i$ has forcing
$s_i(1-2^{H_i})$ and is antiperiodic, so equals $U_i$. The displayed
numerator identities follow by setting $i=0$.

The two words coincide precisely when $H$ is constant. Thus the formulas
retain changing absolute height instead of replacing it by unit excursions.

## Integrality and limits

Here $\gcd(D,M)=1$: a common odd prime would divide both $2^{a+1}$ and
$2\cdot3^t$. The reduced denominators of $S_i$ and $U_i$ divide $D$ and
$M$, respectively. At $h_i=H_i\ge0$ the inverse formulas are

$$x_i=(S_i+U_i)/2,\qquad x_{i+t}=(S_i-U_i)/2^{H_i+1}.$$

For actual odd integer source values, the two corresponding congruences are
$S_i+U_i\equiv2\pmod4$ and
$S_i-U_i\equiv2^{H_i+1}\pmod{2^{H_i+2}}$.
At zero height both coordinates are even and $S_i\equiv U_i+2\pmod4$.
The formulas interchange the source roles at negative height.

For the coordinates of this same rational word, integral $S_i,U_i$ at one
cut imply integral $x_i,x_{i+t}$: their denominators are odd whereas the
inverse formulas leave only powers of two. Integral $x_i$ propagates around
the rational cycle because every rotation has odd denominator and its next
value is $(3x_i+1)/2^{w_i}$. Every value is then a positive odd integer.
This implication does not apply to separately chosen $S$ and $U$ loops.
The decomposition itself selects no shorter integral target.
