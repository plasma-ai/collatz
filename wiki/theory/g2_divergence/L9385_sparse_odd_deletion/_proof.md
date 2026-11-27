---
name: theory/g2_divergence/L9385_sparse_odd_deletion/_proof
title: "Sparse odd deletion — proof and counter"
desc: "Full-future domination, exact integer state updates, and the cost of retaining a positive ordinary output."
tags: []
sources: []
created: 2026-10-28T03:30:00Z
updated: 2026-10-28T03:30:00Z
---

# Sparse odd deletion — proof and counter

***

After the exceptional prefix, every interval of output ones is an interval
of input ones. For positive ternary orbits, odd-run length is $v_2(x+1)$.
Thus $d_y(t)\le d_x(t)$ eventually, and applying this at every future
clock gives $D_y(t)\le D_x(t)$. By
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506's full-envelope criterion]],
$y$ is H2. The remaining hypothesis says

$$
\limsup_t\frac{q_y(t)-q_x(t)}t=0,
$$

so [[theory/g2_divergence/L9383_sublinear_odd_count_loss/_index|L9383 gives divergence]].
This proves the claim without any bound on coefficient height or level.

## Exact counter on one pair

If domination holds from the start, set $j=q_x-q_y$, $j_0=0$, and
$C_t=3^{j(t)}y_t-x_t$, so $C_0=m-n$. The normalized affine state is
$A_t=3^{-j(t)}$, $B_t=C_t/3^{j(t)}$. Direct substitution gives

| Literal bits $(e,\delta)$ | $j'$ | $C'$ |
| --- | --- | --- |
| $(0,0)$ | $j$ | $C/2$ |
| $(1,1)$ | $j$ | $(3C+3^j-1)/2$ |
| $(1,0)$ | $j+1$ | $(3C-1)/2$ |

$C$ is even exactly when the parities agree. At odd $C$, the actual
source must be odd. An even source would give the forbidden $(0,1)$
branch. These guards cannot be replaced by choices of a new output.
With a finite initial transient the same formulas apply after restarting
the counter at its endpoint and resetting the count to zero; the original
payment for $m$ is unchanged.

If initially $x>y>0$ and domination holds, then $x'>y'>0$: common
branches preserve order, and the deletion branch has
$x'-y'=(3x+1-y)/2>0$. Finitely many deletions would leave identical
parities forever. A nonzero integer difference under common branches
obeys $b'=3^e b/2$, decreasing $v_2(b)$ by one at each step. This is
impossible forever. Thus an initially ordered positive dominated pair
has infinitely many deletions. For domination only after a transient,
finitely many later deletions instead imply merger; the order at the
end of the transient need not be the initial order.

Every positive ternary output also obeys $T(y)\le2y$ at odd values and
$T(y)=y/2$ at even values. Hence

$$
y_t\le m\,2^{2q_y(t)-t},\qquad
m\ge2^{t-2q_y(t)}.                              \tag{1}
$$

This elementary bound charges the initial height of a formal proposed
output; positive real or 2-adic completion alone does not pay it.

## Controls and a failed pole repair

The counter algebra generalizes to multiplier $Q$ and sign $c$ by replacing
$3^j$ with $Q^j$, the common-one numerator with
$QC+c(Q^j-1)$, and the deletion numerator with $QC-c$.
It therefore supplies no positive-three selection theorem by itself.
The consumer uses the ternary depth identity and positive ordinary cycle
argument at the places cited above.

For the ternary counter put $E=C+3^j-1$. Common one, common zero, and
deletion give, respectively,

$$
E'=3E/2,\qquad E'=(E+3^j-1)/2,\qquad
E'=(3E+3^{j+1})/2.
$$

At the common-value pole $C/(3^j-1)=-1$, with $j\ge1$, $E=0$.
Common ones stay there. Either other allowed departure makes $E>0$,
and $E>0$ is invariant under all three branches. Consequently that
departure can never return to the pole $-1$ or reach a pole below $-1$.
This excludes recycling that particular pole into a negative-cycle wait;
it does not exclude other return mechanisms.

The ordinary negative pair $(-5,-14)$ satisfies domination with one
deletion and then merges at $-7$. It illustrates the positivity hypothesis
in the order argument. The pair $(1,0)$ is dominated with a linear
deletion count, but its output is not positive. Neither is a paid
counterexample to the claim.
