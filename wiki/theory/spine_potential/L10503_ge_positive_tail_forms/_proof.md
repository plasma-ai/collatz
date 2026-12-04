---
name: theory/spine_potential/L10503_ge_positive_tail_forms/_proof
title: "Positive weighted tails certify nonvanishing: proof"
desc: "A rational sign certificate for an integer auxiliary polynomial, with the complete terminal-shadow consumer and its zero-line exclusions."
tags: []
sources: []
created: 2026-10-28T20:06:14Z
updated: 2026-10-28T20:06:14Z
---

# Positive weighted tails certify nonvanishing: proof

***

**Standing.** Complete author-recorded argument; no independent review.

The tail recurrence $T_j=c_j+\beta T_{j+1}$, with $T_{d+1}=0$,
proves the polynomial identity by coefficient comparison. Apply it
to the state sequence:

$$Y_n=T_0(\beta)y_n+
\sum_{j=0}^{d-1}T_{j+1}(\beta)(y_{n+j+1}-\beta y_{n+j}).$$

At $\beta=3/2$, each difference is strictly positive because

$$y_{j+1}-\tfrac32y_j
=(\rho-\tfrac32)y_j+\tfrac{115}{128}\epsilon_j>0.$$

Nonzero $P$ means at least one tail is positive, so the state value is
strictly positive. Evaluating the same polynomial identity at
$\rho>3/2$ proves $P(\rho)>0$. Descending tail recurrence also shows
that nonnegative tails at any positive $\beta\le\rho$ remain
nonnegative at $\rho$.

At the exact slope the identity becomes

$$Y_n=P(\rho)y_n+
\frac{115}{128}\sum_{j=0}^{d-1}T_{j+1}(\rho)\epsilon_{n+j}.$$

The explicit strict condition $P(\rho)>0$ suffices. It cannot be
dropped: $P=128X-243$ has nonnegative $\rho$-tails but vanishes on a
zero carry. A polynomial with nonzero $P(\rho)$ can also vanish on a
specific source if the tail sign hypotheses fail.

For ordinary integer states, the fit and
[[theory/spine_potential/L10500_ge_terminal_shadow_rank/_index|the terminal shadow and divisibility]]
give $128^s\mid Y_n$ and
$|Y_n-C\rho^nP(\rho)|<\rho^{-s}E(P)$, with $C<y_0+1$.
This proves the claimed consumer. Only the actual integer coefficients
$c_i$ enter the form height. Rational tails are a proof of its sign;
their denominators do not rescale $P$.

For the last assertion, with $d\le2s$ and height at most $32^s$,

$$\frac{(y_0+1)P(\rho)}{128^s}
\le (y_0+1)\frac{\rho}{\rho-1}
\left(\frac{\rho^2}{4}\right)^s,$$

$$\frac{\rho^{-s}E(P)}{128^s}
\le(2s+1)\left(\frac{32}{243}\right)^s.$$

Here $\rho^2/4=59049/65536<1$. Both bounds tend to zero for
the same fixed $y_0$. At sufficiently large admitted $s$ the consumer
would imply $0<Y_0<128^s\le Y_0$, a contradiction.

The [[research/spine_potential/ge_bin_source_forms/zero_lines|zero-line diagnostics]]
explicitly reject both $128X-243$ at $y_0=173654016$ and the
homogeneous form from the positive affine fixture associated with
L4292. The latter has nonzero $P(\rho)$, so merely excluding the
rational root would not suffice. Admitted replacement forms remain
positive but fail to pay their unchanged source heights.

The sign uses positive real states; the precision lower bound uses
ordinary integrality. The constant states $0,-1$ and the negative
rational period-13 control fail the positive-source hypothesis.
For the restricted $3x-1$ map, the exact-slope forcing changes sign,
while the lower-slope proof still works on positive coset-9 states.
This does not concern its other schedules or its known cycles.
For $5x+1$ the positivity proof persists but $\rho=3125/128$ has
$\rho^2>128$, so degree $2s$ already defeats the crude precision
budget without any coefficient allowance. The special quantitative
inequality here is $(243/128)^2/4<1$, not positivity alone.
