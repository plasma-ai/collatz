---
name: theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments
desc: |
  The odd maps with increments 1 and 3 reach every positive odd
  integer from every other. For two or three increments with laws
  near uniform, the positive hitting times have exponential moments.
tags: []
sources:
  - "A. V. Doumas and V. G. Papanicolaou, A randomized version of the Collatz 3x+1 problem, Statistics & Probability Letters 109 (2016), 39–44, arXiv:1503.03658v1, Remark 2 (questions on two and three increments)"
id: L14509
statement: |
  At odd positive x put S_a(x) equal to the odd part of 3x+a, for
  a positive odd integer a. From each state every other state is
  reachable by a finite sequence of the moves S_1,S_3. In particular
  independent choices with one common law p and p(1),p(3)>0 give
  an irreducible Markov chain.
  For each of the alphabets {1,3} and {1,3,5} there is a relative
  neighborhood of the uniform law on that alphabet such that for every
  law p there and every odd positive y, some z>1 satisfies
  E_x[z^(tau_y^+)]<infinity for every odd positive x, where tau_y^+
  is the first visit to y at a strictly positive time.
status: proved
tier: 0
depends_on: []
created: 2026-12-23T22:00:39Z
updated: 2026-12-23T22:00:41Z
---

# theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments/_proof|_proof]]: Entropy gives access to every binary class. Counting predecessors
gives positive upper density, and a comparison of reciprocal sums
rules out a missed target. A finite table controls return times.

[[theory/models_computation/tao_power_rate/L14509_reachability_with_two_increments/evidence/_index|evidence/]]: Finite inequalities for the separation of paths and the two
exponential moments for return times.

***

Let $\mathcal O$ be the positive odd integers. For $x,a\in\mathcal O$
put $v_a(x)=\nu_2(3x+a)$ and

$$
S_a(x)=(3x+a)/2^{v_a(x)} .
$$

In the chain $X_{n+1}=S_{a_n}(X_n)$ the increments are independent
and have the common law $p$. Doumas and Papanicolaou proved positive
recurrence for the uniform law on $\{1,3,5,7\}$. In
[Remark 2 of their preprint](https://arxiv.org/pdf/1503.03658v1#page=8)
they ask about irreducibility with increments $1,3$ and recurrence
with $1,3,5$.

**Reachability.** Every ordered pair of states is connected by a
word in $S_1,S_3$. Thus the chain is irreducible if $p_1,p_3>0$.

**Return times.** On $\mathcal A=\{1,3\}$ or $\{1,3,5\}$ the uniform
law and all sufficiently close laws on $\mathcal A$ satisfy the
following condition. For each $y\in\mathcal O$ there is a $z>1$
such that

$$
\mathbb E_x z^{\tau_y^+}<\infty\quad(x\in\mathcal O),\qquad
\tau_y^+=\inf\{n\ge1:X_n=y\}.
$$

The proof gives an explicit sufficient inequality for $p$.
The [finite calculations](evidence/_index.md) concern two distinct
parts of the proof. One separates paths with the same duration.
The other bounds the change of a corrected logarithm in one step.
The argument gives neither a return bound for all positive
probabilities nor a proof for the deterministic map.
