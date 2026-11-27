---
name: theory/g0_cycles/L9079_conductor_local_multiplier_coverage/_refutation
desc: "A complete-gcd literal fold of a binary source need not lie in the conductor-local polynomial multiplier module."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9079_conductor_local_multiplier_coverage/_refutation

***

Take
\[
w=1^4 2^8=111122222222,\qquad t=1^4(13)^4=111113131313.
\]
Both words are primitive, $K=12,A=20$, and exact append recursion gives
\[
D=517135,\quad N(w)=1370065,\quad N(t)=1100465,
\quad 7N(t)=6N(w)-D.
\]
The two full numerator gcds are $G=5$. Their primitive ranks, using
the original forcing $D/G=103427$, are
\[
R(w)=(8,8,274013),\qquad R(t)=(8,4,220093).
\]
The two displayed minima follow from the rotation recurrence; all rotation
numerators and the primitive roots are independently recomputed by the
linked evidence. In particular the target satisfies every hypothesis.

There is nevertheless no stated multiplier. Since $5\mid D$, reduction
of every $R_D$ coefficient modulo five is defined. Evaluation $z=1$
then defines a ring map to $\mathbb F_5$, since $2^{20}=1$ there.
The source prefixes are
\[
0,1,2,3,4,6,8,10,12,14,16,18,
\]
and the target prefixes are
\[
0,1,2,3,4,5,8,9,12,13,16,17.
\]
Therefore $P_w(1)=0$ and $P_t(1)=2$ modulo five. The equation
$P_t=UP_w$ would give $2=0$ in $\mathbb F_5$.

Over the rational algebra the identity is $(z+4)P_t=6P_w$.
The full-rank rational solve has a unique multiplier with a coefficient
denominator divisible by five. Its evaluation at the closing coordinate
$z=3$ instead sees the denominator seven, which is prime to $D$.
Thus the unwanted restriction comes from other algebra components, not
from the required closing-divisor identity.

The literal transformation is the already recorded
[[research/g0_cycles/dyadic_hole_lifting/reset_height/literal_block_descent|fold with affine map $(6x-1)/7$]].
The counterexample distinguishes that fold from multiplier coverage; it
does not assert a new arbitrary-word supplier. The ordinary-only supplier
remains open because this source has actual forcing $103427$, not one.
