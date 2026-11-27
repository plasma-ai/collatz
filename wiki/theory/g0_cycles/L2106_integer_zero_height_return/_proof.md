---
name: theory/g0_cycles/L2106_integer_zero_height_return/_proof
desc: "Entry before the first zero, an integer residual invariant, and the scaled closing boundary prove local ordinary-value descent."
tags: []
sources: []
created: 2026-10-26T08:59:22Z
updated: 2026-10-26T08:59:22Z
---

# theory/g0_cycles/L2106_integer_zero_height_return/_proof

***

Put $L_H=2^H-1$. The first difference numerator is negative, and subsequent
ones stay negative. Thus $z_i=-U_i>0$ for $1\le i\le n$, with

$$2^{\alpha_i}z_{i+1}=3z_i+L_{H_i}\qquad(1\le i<n).$$

## Entry before either a zero or the last reversal

Run the rational reference $R_0=2^{H_0}+r$ and
$2^{\alpha_i}R_{i+1}=3R_i+1$. Since $Y\ge1$, induction gives
$X_i/Y\le R_i$: the initial inequality is $r/Y\le r$ and the normalized
forcing is $1/Y\le1$. No ordinary integrality is asserted for $R$.

The positive integer $L_{H_0}-3r$ is below $2^{H_0}$, so
$\alpha_0<H_0$. The positive $\beta_0$ forces
$H_1\ge H_0-\alpha_0+1\ge2$. Hence $z_1$ is odd,
$\alpha_0=v_2(L_{H_0}-3r)$, and

$$R_1+z_1=2^{H_0-\alpha_0+2}.$$

This edge cannot be the final reversal, whose exponent exceeds its input
height. If $\beta_0\ge2$, the right side is at most $2^{H_1}$ and
$R_1-3z_1-L_{H_1}\le1-4z_1<0$.

Otherwise $\beta_0=1$ and $R_1=2^{H_1+1}-z_1$. At a first state of this
form outside $R\le3z+L_H$, one has $4z<2^H+1$. Since $z$ is positive
odd, $0<3z-1<2^H$. The integral difference division forces
$\alpha\le v_2(3z-1)<H$; positivity of $\beta$ then forces $H'>0$ and
odd $z'$, so equality holds in that valuation bound. The edge can neither
reach zero nor be the final reversal. Set
$k=H-\alpha\ge1$ and $q=(3z-1)/2^\alpha$, positive odd. Directly,

$$z'=2^k+q,\qquad R'=6\cdot2^k-q,\qquad H'\ge k+1.$$

If $H'\ge k+2$, its cone defect is at most $-2^k-4q+1<0$.
If $H'=k+1$, its defect is $V'=2^k-4q+1$. The exceptional case $V'>0$
forces $k\ge2$ and $0<3q-1<2^k$. The next difference numerator is
$5\cdot2^k+3q-1$, so its valuation is
$\alpha'=v_2(3q-1)<k<H'$. Again the next height is positive and this
cannot be the final reversal. With $H''\ge k+2-\alpha'$, its defect is

$$
V''=(3V'+1)/2^{\alpha'}-L_{H''}
\le(-2^k-12q+4)/2^{\alpha'}+1<0.
$$

The last inequality follows from $q\ge1$ and $\alpha'<k$.
Thus some $1\le j\le3$ satisfies $j<n$, all heights up to $j$ are
positive, and $R_j\le3z_j+L_{H_j}$. Consequently

$$X_j\le Y(3z_j+L_{H_j}). \tag{1}$$

This entrance calculation does not assume positivity of later heights.

## Discrete propagation through zero

Suppose (1) holds at $i\ge j$. The two recurrences give

$$
2^{\alpha_i}(X_{i+1}-3Yz_{i+1})
=3\bigl[X_i-Y(3z_i+L_{H_i})\bigr]+1\le1.
$$

The residual in parentheses on the left is an ordinary integer. Because
$\alpha_i\ge1$, it must be nonpositive. Hence
$X_{i+1}\le3Yz_{i+1}\le Y(3z_{i+1}+L_{H_{i+1}})$, including when
$H_{i+1}=0$. Induction and the final edge yield

$$X_n\le3Ys,
\qquad X_n/2^{H_n}\le (3s/2^{H_n})Y<Y.$$

The strict inequality uses the terminal smallness hypothesis. A positive
rational residual below $2^{-\alpha_i}$ would invalidate the rounding;
[[theory/g0_cycles/L2104_zero_height_reference_bound/_index|the rational zero-pump counterexample]]
retains exactly that missing integer premise.

## Physical endpoint and the least lift

For a literal pair, the physical source words are
$e_i=\alpha_i$, $f_i=\beta_i$ for $i<n-1$, and
$e_{n-1}=\alpha_{n-1}+H_n$,
$f_{n-1}=\alpha_{n-1}-H_{n-1}$.
Thus $X_i=x_i$ before the endpoint, whereas
$X_n=2^{H_n}x_n$ is the integer satisfying the normalized recurrence.
The terminal inverse relation is $y_n=2^{H_n}x_n+s$.
Both positive ordinary paths and their exact valuations are supplied by the
[[theory/g0_cycles/L2105_local_integer_return_residue/_index|complete local lift class of L2105]].

In particular its least representative $b>0$ exists. The affine endpoint
formula $x_n=\nu b+\eta$ has $\nu,\eta>0$, while the theorem gives
$x_n<b$. Therefore $(1-\nu)b>\eta>0$, proving
$\nu<1$ and $b>\eta/(1-\nu)$. The same conclusion holds for $b_3\ge b$.
No real-reference bound at $Y=3$ is needed.

## Controls and exact limits

The proof consumes ordinary integrality of $X_i$, $z_i$ and $Y$ in the
rounding step, beyond inverse congruences for rational words. It uses
multiplier three and positive unit forcing in both entry identities and the
residual upper bound. Forcing 59 changes that bound to $59/2^\alpha$;
it no longer forces an integer residual to be nonpositive. The $3x-1$
controls change the difference forcing's sign and the entry relation;
negative $3x+1$ cycles fail positive $Y$; the $5x+1$ controls change the
coefficient-three identities. The trivial cycle has no qualifying nonzero
small difference segment.

The theorem requires all signed heights before the terminal reversal to be
nonnegative. Arbitrary seed-to-seed paths can have earlier negative heights;
the [seed-return counterexample](../../../research/g0_cycles/coupled_height_excursions/seed_returns.md)
shows that their actual light endpoint can increase. Local inverse lifts do
not give periodic closure, and no shorter target is constructed here.
