---
name: theory/g1_tower/L3183_growing_phase_pullback/_proof
desc: Summing the macro equations cancels deposit differences, and direct prefix substitution gives the same primitive initial and terminal affine direction.
tags: []
sources: []
created: 2026-10-26T12:16:26Z
updated: 2026-10-26T12:16:26Z
---

# theory/g1_tower/L3183_growing_phase_pullback/_proof

***

Write each macro equation as $QY_{j+1}=PY_j+\eta E_j$. Summing with
the signed weights gives $QS_{j+1}=PS_j+\eta C$ for $0\le j<k$.
Subtract consecutive equations to obtain $QD_{j+1}=PD_j$ for
$0\le j<k-1$.

For $m$ initial macros one has
$Q^mY_m=P^mY_0+\eta\overline E_m$. Put $A=(r-1)k$. Then

$$
Q^AS_0=\sum_h b_hP^{hk}Q^{A-hk}Y_0
+\eta\sum_hb_hQ^{A-hk}\overline E_{hk}.
$$

The equation $QD_0=(P-Q)S_0+\eta C$ gives exactly
$Q^{A+1}D_0=XY_0+\eta Z$ with the coefficients on the card.
Iteration gives $Q^{k-1}D_{k-1}=P^{k-1}D_0$, hence

$$
Q^{rk}D_{k-1}=P^{k-1}(XY_0+\eta Z).
$$

If the endpoints are integers, the left side is divisible by $Q^{rk}$;
$P$ is odd, so the local evaluation has that divisibility too.

Under $y=(a-2)x+\eta$, odd steps give $y\mapsto ay/2$ and even
steps give $y\mapsto(y+\eta)/2$. A prefix with length $s$, odd
count $o$ and deposit $E$ therefore satisfies

$$
2^s y_s=a^o((a-2)M+\eta)+\eta E.
$$

Substitution in $2^s(Xy_s+V)$ proves the pullback formula. It is a
linear map of coefficient pairs. Multiplying a local pair by
$P^{k-1}$ therefore multiplies both original coefficients and their
full gcd by that same factor. Primitive division gives the same
direction, up to the chosen global sign. A zero pair is simply a zero
certificate and provides no direction or nonvanishing assertion.
