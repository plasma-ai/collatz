---
name: theory/g1_tower/L3221_evaluated_contact_image_ideal/_proof
desc: "The maximal-minor ideal of a complete contact kernel after evaluation. Proof."
tags: []
sources: []
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:00:00Z
---

# theory/g1_tower/L3221_evaluated_contact_image_ideal/_proof

***

For a matrix with $r$ rows, write $\Delta_r$ for the ideal of
its maximal minors. Adjoin the two rows $B(z)$ and $A_B(z)$ to
$C$, giving a $(c+2)$-row matrix $E$. Smith reduction of $C$
puts its $c$ nonzero invariant factors in separate columns.
Expansion in those rows proves

$$
\Delta_{c+2}(E)=\Delta_c(C)\Delta_2(I).
$$

This uses the complete kernel over $R$. Two chosen rational null
vectors would not suffice.

Divide $B$ by the monic polynomial $X-z$:

$$
B(X)=(X-z)J(X)+\beta,\qquad \beta=B(z),\quad \deg J\le N-1.
$$

This is a unimodular coefficient change over $R$. With $G=JF$,
direct coefficient cancellation gives

$$
A_B(z)=\beta[F]_{\le N}(z)-z^{N+1}G_N,\qquad
[BF]_k=\beta f_k+G_{k-1}-zG_k.
$$

Use the evaluation row $\beta$ to eliminate $\beta$ from all
other rows. The remaining rows are obtained from
$(G_N,\ldots,G_{N+c})$ by a triangular matrix with determinant,
up to sign, $z^{N+1}z^c$. The map from the coefficients of $J$
to those moments is exactly $H$. Hence

$$
\Delta_{c+2}(E)=(z^{N+c+1})\Delta_{c+1}(H).
$$

This proves the ideal formula, including $c=0$. The hypotheses
give rank $c+2$ for $E$, and hence rank two for the image.
The zero-image kernel consists of the polynomials
$(X-z)J$ satisfying

$$
[JF]_N=\cdots=[JF]_{N+c}=0.
$$

Its rank is $N-(c+1)$.

The power of $z$ is essential when $z$ is not a unit. In
particular, this argument cannot be applied over the local ring at
three to $z=2(2/3)^D$, which is not integral there.
