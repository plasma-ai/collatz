---
name: theory/g2_divergence/L9334_completion_quantized_clock/_proof
title: "Completion quantization — proof"
desc: "Monotone completion intervals give a literal output clock; their endpoint comparison determines cofinality and exposes the finite-slope obligation."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Completion quantization — proof

***

Use the notation of [[theory/g2_divergence/L9334_completion_quantized_clock/_index|L9334]].
The shifted dynamics gives

$$
H_x(t+1)-H_x(t)=\begin{cases}1/P_x(t),&x_t\text{ even},\\0,&x_t\text{ odd}.\end{cases} \tag{1}
$$

Every positive ordinary ternary orbit has infinitely many even steps: an
all-odd tail would require its first state's $x+1$ to be divisible by
arbitrarily high powers of two. Thus each finite $H$ value is strictly below
its finite limit, whenever that limit exists. If the orbit diverges,
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] and the product of
the factors $1+1/(x_t+1)$ at even times show that $H_x$ has a finite positive
limit. Conversely, finite completion implies divergence. Otherwise the orbit
would eventually be periodic, and the positive even-step increments would
multiply $H$ by a fixed factor larger than one per cycle.

Let $\theta_t=\alpha H_x(t)$ satisfy $H_y(0)\le\theta_t<K_y$.
The indices satisfying $H_y(s)\le\theta_t$ form a nonempty finite initial
segment. Its last index $s_t$ has $y_{s_t}$ even, since an odd step would
leave $H_y$ unchanged. Therefore

$$
H_y(s_t)\le\theta_t<H_y(s_t)+1/P_y(s_t).
$$

Multiplication by $P_y(s_t)$ gives exactly $-1<\beta_t\le0$ and the
claimed relation. Monotonicity of $\theta_t$ gives monotonicity of $s_t$.
This maximum refers to the whole future of the same $m$, not a finite search
cutoff or a different integer chosen for each horizon.

Suppose now that the input diverges. If $K_y>\alpha K_x$, some fixed output
completion exceeds $\alpha K_x$, bounding all defined $s_t$; a started
clock is eventually constant. Since $P_x(t)=(x_t+1)/H_x(t)\to\infty$,
its slopes tend to zero. If $K_y=\alpha K_x$, every finite $\theta_t$ is
below $K_y$ and eventually exceeds any prescribed finite $H_y(s)$.
Hence the clock starts on a tail and is cofinal. If $K_y<\alpha K_x$,
some finite $\theta_t$ reaches $K_y$ and all output indices then qualify;
there is no finite maximum. In this case $K_y$ is finite, so the ordinary
output diverges, but its H2 property is not established.

At every defined edge the label

$$
\sigma_t=\frac{a_tP_x(t)}{P_y(s_t)}=\alpha
$$

is constant. Writing $e_t$ for the input parity, $q_t$ for the output odd
count, and $k_t=s_{t+1}-s_t$ gives

$$
\frac{a_{t+1}}{a_t}=3^{q_t-e_t}2^{1-k_t},\qquad R_t=1. \tag{2}
$$

The actual endpoint equality forces the affine constants to match as well.
Thus long output advances in this construction are exact edges bought by
new coefficients; they are not nonexact edges in a fixed palette.

If $a=p/q$ in lowest terms, integrality of both orbit values puts $\beta$
in $q^{-1}\mathbb Z$. There are only finitely many such values in $(-1,0]$.
A finite rational slope set therefore gives a finite full palette. Taking
2-adic valuations in (2) gives

$$
k_t=1+v_2(a_t)-v_2(a_{t+1}),
$$

which is uniformly bounded for that finite set. Under completion matching,
the output is divergent and the clock cofinal. If the input is H2,
[[theory/g2_divergence/L9335_shallow_window_transport/_index|L9335's exact-window clause]]
now transfers its full H2 property, with no checkpoint-frequency hypothesis.

For the controls $(qx+c)/2$, set $h=c/(q-2)$. The completion increment is
$h/P$ at an even step. For $h>0$ the same quantization has
$-h<\beta\le0$; for $h<0$ reverse the completion comparison to obtain
$0\le\beta<-h$. These identities alone do not distinguish positive three.
The H2 conclusion above uses the ternary depth coordinate and its finite
logarithmic cutoff; no quinary counterpart is asserted by this proof.
