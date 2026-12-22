---
name: theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_proof
desc: |
  Delete one step from each selected rise to bound the variation
  of a strip around the odd counts minus their critical trend.
  Apply the local lower bound and remove the length cutoff.
tags: []
sources: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_proof

***

Use the segment of
[[theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_index|L14152]].
The case $N=0$ is immediate. Write $J_i$ for the number of odd
inputs before $i$, $s_i=J_i-\lambda i$ and $\theta=\log_2 3$.
Since $\lambda$ is irrational, a block $[u,v)$ exceeds its ceiling
exactly when $s_v-s_u>1$. Its affine slope is $3^{s_v-s_u}$.
Let $\Upsilon$ be the minimum of $\sum_{i<N}|\psi_{i+1}-\psi_i|$
over the compact box $s_i-1\le\psi_i\le s_i$.

## Local estimate

All rising block labels below are in
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex`.
Use `prop_rising_strip_motion`. For every sufficiently large
integer $B$, set
$$
 b=\ln B,\qquad \mu=b^{4.01},\qquad
 \varepsilon_B=b^{-30},\qquad l=\lfloor B\mu\rfloor .
$$
Any $l$ consecutive steps with $l+1$ distinct positive states
strictly below $2^B$ have variation greater than
$\mu\varepsilon_B$ measured from their own start.

The arithmetic input to this proposition is
`lem_irrationality_log3_2`,
$|j-h\lambda|\gg |h|^{-4.12}$ for integers $h\ne0$ and $j$.
For example, the last convergent $p/s$ with $s\le B$ has
$|p-\lambda s|<1/B$, so $s\gg B^{1/4.12}$. For consecutive
denominators $q_2<Q\le q_1$ with $Q=b^{5.02}$, the same argument
gives $q_1\ll Q^{4.12}$. The convergents straddle $\lambda$ and
their determinant has modulus one. Thus with numerators $r_i$
we have
$$
 q_1|r_2-\lambda q_2|+q_2|r_1-\lambda q_1|=1 .
$$
These are the two directions used in `rising_blocks_costs`.
The proof of the proposition constructs polynomials with small
nonzero values at $(1/2,3)$ in `rising_blocks_tiny`.
The lemmas `lem_rising_projection` and `lem_rising_family` restrict
their common factors to cyclotomic polynomials in monomials.
That argument uses plane Bézout for curves without a common
component, the prime number theorem, Gauss's lemma and Jensen's
formula for polynomial Mahler measure. It proves the weak
Dobrowolski bound `rising_blocks_measure` by Hadamard's determinant
inequality. For the final determinant the two directions above
give the same leading term in the upper bound and in the lower
bound from `rising_blocks_divisor` and `rising_blocks_forced`.
The small values save a positive multiple of $B$ in the logarithm
of the upper bound, contradicting the lower bound.

## Counting the motion

Here is the deduction of `prop_rising_strip_variation` needed for
the segment. By the product formula after `def_state_offset_correction`
in `paper/parts/front_matter/conventions_and_engines.tex`,
$$
 \log_2 x_i=\log_2 x+\theta s_i+E_i,\qquad
 0\le E_i\le\frac1{3\ln2}\sum_{j<i}\frac1{x_j}
      \ll \log_2(N+1).
$$
Indeed the $x_j$ are distinct positive integers, so the sum is at
most the $N$th harmonic sum. Take $\psi$ attaining the minimum.
Since $\psi_0\le0$, we have $s_i\le1+\Upsilon$. Choose an integer
$B\asymp 2+\log_2 x+\Upsilon+\log_2(N+1)$ large enough for the
local estimate and for $x_i<2^B$ throughout. On a block starting
at $u$, the sequence $\psi_{u+i}-s_u$ is admissible for the scores
$s_{u+i}-s_u$. Each full block of $l$ steps therefore contributes
more than $\mu\varepsilon_B$ in variation. The blocks in a partition
may share endpoints but use disjoint increments. Consequently
$$
       N\le l\left(1+\frac{\Upsilon}{\mu\varepsilon_B}\right)
          \ll B^2(\ln B)^{30},                                \tag{1}
$$
since $\Upsilon\ll B$.

Fix integers $q\ge1$ and $r\ge q\lambda$, and put
$\beta=r/q-\lambda$. Let $M_q$ restrict $M$ to lengths at most $q$.
Among eligible rising blocks choose one ending earliest. Delete
its last step and repeat on the part strictly after that step.
Every eligible block remaining at each choice either contains
the deleted step or lies entirely to its right. The chosen blocks
are disjoint and the deletions meet every eligible block. Hence
there are exactly $M_q$ deletions.

Within each remaining piece every interval of length $h\le q$
obeys its ceiling, since any violation contains a minimal one.
Thus its odd count is at most $\lceil rh/q\rceil$. For $h>q$
write $h=aq+d$ with $0\le d<q$. The $a$ full blocks and the
remainder give the same bound $ar+\lceil rd/q\rceil$ since $r$
is an integer. On the piece starting at $u$ take
$$
                  \psi_i=\beta i+\min_{u\le j\le i}(s_j-\beta j).
$$
The difference $s_i-\psi_i$ is the maximum of
$J_i-J_j-r(i-j)/q$ over those $j$. It lies in $[0,1]$ by the count
bound and the choice $j=i$. The same formula works at isolated
sites. Within a piece an increase is at most $\beta$. At a deletion
the new value is $s_{i+1}$, at most $2-\lambda$ above $\psi_i$.
Also $\psi_0=0$. The height formula and $x_N\ge1$ give
$$
          -\psi_N\le1-s_N\le C_0(1+\log_2 x+\log_2(N+1))
$$
for an absolute $C_0$. Twice the total positive
increase minus the net change bounds the minimum variation, so
$$
 \Upsilon\le 2N\beta+2(2-\lambda)M_q
                  +O(1+\log_2 x+\log_2(N+1)).
$$

Set $L_q=2+\log_2 x+M_q+N\beta$. Now $B\ll L_q+\log_2(N+1)$.
If $L_q<\log_2(N+1)$, (1) has right side $o(N)$ as $N$ grows,
so $N$ is absolutely bounded. Otherwise $B\ll L_q$. Since
$L_q\ge2$, both cases give $N\ll L_q^2(\ln L_q)^{30}$ with
one constant independent of $q,r$. Take $q\ge N$ and
$r=\lceil q\lambda\rceil$. Then $M_q=M$ and $0\le N\beta<N/q$.
Letting $q$ tend to infinity at fixed segment proves the claim.
