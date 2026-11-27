---
name: theory/g2_divergence/L4796_original_state_pairing/_proof
desc: "Complete author proof of L4796, with its exact scope and integrality requirements."
tags: []
sources: []
created: 2026-10-28T20:30:00Z
updated: 2026-10-28T20:37:26Z
---

# theory/g2_divergence/L4796_original_state_pairing/_proof

[[theory/g2_divergence/L4796_original_state_pairing/_index|L4796]]

***

Iteration of the affine recurrence gives, for each $i\le d$,

$$
b^{d+1-i}y_{d+1-i}
=a^{d+1-i}y_0+M\sum_{j=0}^{d-i}a^{d-i-j}b^j e_j.
$$

Multiply by $\beta_i b^i$, sum, and compare the coefficient of $b^{i+j}$.
The result is exactly

$$
b^{d+1}S_{d+1}=a y_0a^dB(b/a)+Ma^dA(b/a)=J.
$$

Taking the same linear combination of consecutive state equations yields
$bS_{n+1}=aS_n+ME_n$. If the indicated $E_n$ vanish, then
$b^{m-d-1}S_m=a^{m-d-1}S_{d+1}$. Since $a$ is odd and the states are
ordinary integers, $b^{m-d-1}\mid S_{d+1}$. This is the integrality step;
independently chosen residues or a real interpolation identity cannot replace it.

Iterating from $m$ through $m+q$ gives the displayed defect formula.
If $S_m=0$, integrality forces $b^q\mid MD_q$, hence $b^q\mid D_q$.
Conversely, if $S_m\ne0$, take $tq>v_2(S_m)$. Reduction of the formula
modulo $b^q$, with $a,M$ odd, forces $D_q\not\equiv0$. This converse
requires the actual integral extension, and gives no uniform short guard.

For the real estimate let $F_n(x)=\sum_{j\ge0}e_{n+j}x^j$. Absolute real
convergence and the recurrence give

$$
y_n=\xi r^n-(M/a)F_n(x),\qquad 0\le(M/a)F_n(x)\le c.
$$

The weighted tail sum is therefore in the interval with center
$(c/2)B(1)$ and radius $(c/2)\|B\|_1$. This proves the centered bound.
The triangle inequality and $|B(1)|\le\|B\|_1$ prove its comparison with
the unsigned bound. These are sufficient upper bounds, not identities
with the exact short-value region.

A finite prefix of length $L$ determines a certified interval
$\xi_{\rm lo}=y_0+(M/a)F_{<L}(x)$,
$\xi_{\rm hi}=\xi_{\rm lo}+cx^L$ for any infinite continuation.
Use the upper endpoint for the unsigned bound and the maximum at the
two endpoints for the centered bound. Finite truncation alone is not an
upper bound. All statements and bounds apply to the complete-digit map
$2y_{n+1}=3y_n+e_n$ as well; none implies its exclusion.
