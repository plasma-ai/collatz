---
name: theory/spine_potential/L10496_ge_fixed_norm_separation/_proof
title: "Fixed-norm separation at a rational argument: proof"
desc: "A root-free fixed-norm separation theorem and its carefully limited probabilistic consequence."
tags: []
sources: []
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T16:55:00Z
---

# Fixed-norm separation at a rational argument: proof

Write $d=\deg P$ and reverse $P$ to $Q(X)=X^dP(1/X)$. Then
$Q(0)\ne0$, $\|Q\|_1\le H$, and $Q(\sigma)=\rho^{-d}P(\rho)$,
where $\sigma=q/p<1$. The set of all integer coefficient sequences
with nonzero constant coordinate and norm at most $H$ is compact in
the product topology: coordinates range in a finite set, the norm
condition is closed, and a limit has finite support since each nonzero
integer coordinate costs at least one unit of norm. Evaluation at
$\sigma$ is continuous uniformly on this set, as its tail after
position $M$ is bounded by $H\sigma^M$.

No such $Q$ vanishes at $q/p$. The rational-root theorem would require
its nonzero constant coefficient to be divisible by $q$ and its leading
coefficient by $p$, and hence its norm to be at least $p+q$. (A nonzero
constant polynomial has no root.) The compact set of values therefore
avoids zero, giving a positive minimum $\delta(H)$.

For a fixed $P$ and starting position $n$, reveal digits in increasing
order. Its highest nonzero coefficient ensures that each successive
zero residual determines at most one choice of a fresh binary digit.
Thus the probability of a fit of length at least $s$ is at most $2^{-s}$.
Group polynomials by their exact degree $d$. There are at most
$(2(d+1)+1)^H$ coefficient vectors in each group with norm at most $H$:
express each as a sum of $H$ signed monomials or blanks. A threshold
$q^s/(\rho^n|P(\rho)|)\ge1$ requires
$$s\ge\frac{\log_2\delta(H)+(n+d)\log_2\rho}{7}.$$
The union probabilities summed over $n,d$ are bounded by a constant
times
$$\sum_{n,d\ge0}(2(d+1)+1)^H\rho^{-(n+d)/7}<\infty.$$
Hence almost surely only finitely many pairs $(n,P)$ ever have a
threshold at least 1. For each fixed pair its zero run is finite
almost surely. Taking the countable intersection proves the stated
finite supremum, including unbounded degrees and sparse polynomials.

This argument can cover the older norm-127 or balanced-mass rigidity
tests. It does not place any ordinary integer survivor in this
probability-one set: a countable arithmetic exceptional set could lie
entirely in the null set. It does not cover growing coefficient norms.
Nor does the separation argument extend unchanged even to norm 372:
$$P_m(X)=X^m(qX-p)+1,\quad m\ge1,$$
has norm 372, evaluation 1, and normalized evaluation tending to zero.
The related positive-form sign identity does not make these forms
fit without a long zero run at the original digit position.


## Verification record

Author-recorded complete argument. The linked finite evidence checks the stated examples and algebraic specializations. It supplies no independent review of the general proof and no standing for GE_bin. No external theorem is imported as an unproved arithmetic stopping premise.
