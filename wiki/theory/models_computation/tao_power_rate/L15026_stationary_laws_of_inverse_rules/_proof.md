---
name: theory/models_computation/tao_power_rate/L15026_stationary_laws_of_inverse_rules/_proof
desc: |
  A bound on the largest conditional path probability forces
  full trit entropy on every component. Monotone increments
  make it exact beyond the finite lookahead.
tags: []
sources: []
created: 2026-12-24T17:27:52Z
updated: 2026-12-24T17:27:52Z
---

# theory/models_computation/tao_power_rate/L15026_stationary_laws_of_inverse_rules/_proof

***

For [[theory/models_computation/tao_power_rate/L15026_stationary_laws_of_inverse_rules/_index|L15026]]
write $\theta=\log_2 3$. Start with a stationary distribution.
The lists $X_i$ are stationary, and $Z_0$ equals their ternary
root, since $n$ lists determine $mn$ trits. Let $\rho<1$ bound
the largest list probability. Almost every ergodic component
of the lists has entropy rate exceeding $m\theta$.

Indeed if the complementary event $A$ has probability
$\alpha>0$, condition on $A$. This stationary mixture has
$H(X^n\mid Z_0)=o(n)$ by L15023. But given $Z_0=z$ each
string of lists has probability at most $\rho^n$. Conditioning
also on $A$ raises that bound to $\rho^n/\Pr(A\mid Z_0=z)$.
The entropy given the site under the mixture is therefore
at least $n\log_2(1/\rho)+\log_2\alpha$ by convexity of
$x\log_2 x$ applied to $\Pr(A\mid Z_0)$. This contradiction
gives the claim. L15023 now yields
$H(Z_0\bmod3^{mn})=mn\theta-o(n)$.

Put $H_j=H(Z_0\bmod 3^{r+jm})$. The next $m$ output trits
given $r+jm$ of them have entropy $H_{j+1}-H_j$. Reveal the
first $r+(j+1)m$ input trits and the list. These determine
the given output prefix. The next $m$ input trits are mapped
bijectively to the next output group by multiplication by
$2^{\sum g}$ followed by translation. The list carries no
extra information on these trits given the revealed prefix,
so their conditional entropy is $H_{j+2}-H_{j+1}$. Hence the
increments are nonincreasing. Each is bounded by $m\theta$
and their mean tends to this bound. All are maximal.

Thus every tail above $r$ is uniform given the low trits,
so the low-class vector is stationary for $Q$. Conversely
an independent uniform tail above the first $r+m$ input
trits gives a uniform tail above the low $r$ output trits by
the same affine bijection at every precision. This proves
that each stated extension is stationary.

Expected averages of $b$ tend uniformly to zero. Otherwise
by compactness a subsequence of mean occupation laws converges
weakly to a law giving a nonzero integral. Telescoping makes
this limit stationary since the transition operator preserves
continuous functions. Take $L$ so that each expected length-$L$
average is at most $\epsilon/4$ in absolute value. Subtract from
each successive length-$L$ sum its conditional expectation at
its starting site. The differences are martingale increments
bounded by $2L\|b\|_\infty$. The bounded differences inequality
gives the desired exponential estimate since the remainder
costs at most $L\|b\|_\infty$. Enlarge $C$ for small $N$.
