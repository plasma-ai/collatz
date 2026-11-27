---
name: theory/g1_tower/L12222_primitive_original_image_price/_proof
desc: "Odd saturation removes precisely the odd content of the complete polynomial, while binary content remains charged."
created: 2026-10-29T09:29:01Z
updated: 2026-10-29T09:29:01Z
---

# theory/g1_tower/L12222_primitive_original_image_price/_proof

Use the notation of [[theory/g1_tower/L12222_primitive_original_image_price/_index|L12222]].
The source-weighted norm is an integer on integral polynomials, so its
nonempty set of positive values outside the evaluation kernel has a minimum.

For any nonzero $J=J(v)$, let $d$ be the odd part of its complete
coefficient gcd. Then $P=J/d\in\Lambda^{\mathrm{odd}}$, has the same
nonvanishing evaluation, and

\[
N+\log_2 d-\log_2\|J\|_C=N-\log_2\|P\|_C
\le N-\log_2\mu_C.
\]

A minimizing $P$ has no odd coefficient divisor greater than one: dividing
by such a divisor stays in the odd saturation and reduces its norm. Some
positive odd $m$ has $mP\in\Lambda$, hence has an integral coefficient
lift $v\in K$. If the coefficient gcd of $P$ is $2^a$, the gcd of
$mP$ is exactly $m2^a$. Its margin is $N-\log_2\|P\|_C$.
This proves equality and attainment, without a rank assumption.

For the full-rank formula, write the finite quotient
$G=\mathbb Z^5/\Lambda=G_2\oplus G_{\mathrm{odd}}$.
The odd saturation is the inverse image of $G_{\mathrm{odd}}$. Since
$|G_2|=2^e$, multiplication by $2^e$ kills $G_2$ and is an
automorphism of $G_{\mathrm{odd}}$. Its image is precisely
$G_{\mathrm{odd}}$, proving

\[
\Lambda^{\mathrm{odd}}=\Lambda+2^e\mathbb Z^5.
\]

Finally suppose $2^N\mid J(C)$. For the full gcd $g$, write
$H=J/g$ and $V=N-v_2(g)$. If the margin is positive, then

\[
0<|H(C)|\le\|H\|_C<2^V,
\]

and in particular $V>0$. But $H(C)$ is an ordinary integer divisible
by $2^V$, a contradiction. Equivalently, odd saturation itself preserves
the divisibility of evaluations, so $\mu_C\ge2^N$.

This is a price identity and a conditional consumer, not a source height
theorem. It can be applied to a stronger uniform conductor only after that
conductor is separately proved. Additional precision of one vector cannot
be assigned to every image vector.
