---
name: theory/g0_cycles/unit_support/L7891_maximal_mean_seed/_proof
desc: |
  A nontrivial positive unit cycle of maximal mean exists if any exists, and the fixed row supplies a higher-mean balanced family at one rank charge.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L7891_maximal_mean_seed/_proof

***

For a nontrivial ordinary odd cycle, every state exceeds 1 and

\[
 2^A=\prod_{i=0}^{k-1}(3+1/n_i),\qquad \log_2 3<\alpha=A/k<2.
\]

Fix any such mean $\alpha_0$. A cycle of mean $\beta\ge\alpha_0$ and
minimum $m$ obeys $2^\beta\le3+1/m$, hence
$m\le1/(2^{\alpha_0}-3)$. There are finitely many positive integer choices
of $m$. Distinct cycles of a deterministic map have distinct minima.
Therefore finitely many cycles have mean at least $\alpha_0$; one maximizes
the mean among all nontrivial cycles. This uses ordinary integer minima.
For negative offset the displayed estimate has a different direction.

The fixed row has ratio $4/3$ and pair $(3,4)$, so both coordinates use
only the primes 2 and 3 already present. Adjoining one generator raises
either rational group rank by at most one. If a rational combination of
source ratios has no valuations away from 2 and 3, the stated kernel
hypothesis makes its coefficients equal to some $t$. Its 3-valuation is
$-kt$ and its 2-valuation is $At$. Equality with the vector of $4/3$
would require $t=1/k$ and $A/k=2$, impossible. Thus the scalar rank
increase is exactly one. Disjoint state supports give the kernel hypothesis
by the cyclic difference equations. In the whole-state characters of L7889,
the fixed row has coordinates $(E,w,g)=(2,1,0)$ and charges $(0,2-\alpha)$;
this is a literal row, not an asserted Pell reduction.

The source endpoints balance exactly around the cycle. Every fixed row adds
input and output 1, so all nonnegative multiplicities described in the
statement are balanced. Their mean is strictly between $\alpha$ and 2.
This supplies occupation but leaves only $k+1$ distinct rows. If a counting
consumer is applied, the actual augmented rank and prime-signature classes
still have to be computed.

For a word of length $L$ and sum $E$, compose the affine unit branches to
obtain $(3^Lx+C)/2^E$, where $C$ is a positive odd integer. Its fixed point
is $C/(2^E-3^L)$. Here $E/L=\beta>\log_2 3$, so this and every rotated
fixed point are positive. The denominator is odd. If one phase is integral,
all phases are: their denominators divide this odd conductor, while forward
propagation from an integer can introduce only powers of 2. Every rotated
numerator is odd, so all states are odd integers and each prescribed
exponent is the exact 2-adic valuation of its step. An all-1 cycle has mean
2; $\beta<2$ excludes it. A repeated nontrivial period has the same mean
as its primitive period, so it too contradicts maximality.

No comparison with the source maximum or retention of the descendant's
prime support is needed. The source-plus-fixed-row family is genuinely
ordinary; rational rows or a denominator-cleared offset source do not satisfy
its unit-integrality premise.
