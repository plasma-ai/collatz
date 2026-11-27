---
name: theory/g1_tower/L3684_proportional_gap_full_content_certificate/_proof
desc: "Full odd content preserves exact integer escape and pays back the common multiplier divisor. Proof and scope."
tags: []
sources: []
created: '2026-10-28T00:40:00Z'
updated: '2026-10-28T00:40:00Z'
---

# theory/g1_tower/L3684_proportional_gap_full_content_certificate/_proof

***

Use the original-bank normalization of
[[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650]],
the integer source form and uniform lower value of
[[theory/g1_tower/L3667_proportional_gap_weighted_descent/_index|L3667]],
the leading ternary divisor of
[[theory/g1_tower/L3668_proportional_gap_weighted_escape/_index|L3668]],
and the real slope bound of
[[theory/g1_tower/L3682_proportional_gap_real_slope/_index|L3682]].
The same reasoning applies to any admissible window for which those
explicit inequalities have been established.

Write $Q_U(x)=c_1x-c_0\ne0$, let $C$ be the odd part of
$\gcd(c_1,c_0)$, and put $P=Q_U/C$. Assume
$v_2(Q_U(\rho))\ge K$ and $v_3(c_1)\ge e$. Use
$v_p(0)=+\infty$ throughout.

If $v_3(c_0)<e$, then $v_3(C)=v_3(c_0)$, so the leading
coefficient of $P$ is divisible by three and its constant coefficient
is not. Consequently $P$ has no integer root.

Alternatively suppose $|c_0-c_1\rho_\infty|\le\kappa\|u\|_1$.
For $\eta=1$ the real bank belongs to $(-1/2,0)$. If
$|c_1|>\kappa\|u\|_1$, the root of $Q_U$ is at distance less
than one from $\rho_\infty$, and hence is strictly less than one.
It cannot be a positive integer. For $\eta=-1$ the bank belongs
to $(0,1/2)$, and $|c_1|>2\kappa\|u\|_1$ gives distance
less than one half and the same conclusion. Division by $C$ does
not change the root.

If one positive integer $M$ realizes the entire tape, it equals
the same $\rho$ dyadically at every prefix. Since $C$ is odd,

$$2^K\le |P(M)|\le M\frac{|c_1|+|c_0|}{C}.$$

In particular

$$\log_2 M\ge K-\log_2\frac{|c_1|+|c_0|}{C}.$$

The common odd content satisfies
$C\ge3^{\min(v_3(c_0),e)}$. This is useful even on the
submodule where $3^e$ divides both coefficients, provided the real
guard is checked. Removing the remaining common power of two gives
a literally primitive polynomial: its value bound and logarithmic
height both decrease by that power, preserving the margin.

## Controls and integrality

This is a criterion, not an existence theorem. It needs the same
integer $M=\rho$, not a changing finite realizer or a real evaluation
of the theta series. A cyclic integer bank with $Q(M)=0$ has
$c_0=Mc_1$, so it cannot pass the strict multiplier-order guard.
For the constant-depth $3x-1$ cycle the real bank is one; the negative
real separation used here is unavailable. The growing-depth $5x+1$
series does converge, since $2^{13/10}/5<1$; its constant-depth
cycle has the different reset ratio $32/25$. No cycle is excluded.
