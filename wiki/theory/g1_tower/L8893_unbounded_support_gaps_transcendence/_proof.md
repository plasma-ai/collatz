---
name: theory/g1_tower/L8893_unbounded_support_gaps_transcendence/_proof
title: "Proof: Unbounded support gaps force formal transcendence"
desc: "A characteristic-zero algebraic series cannot have arbitrarily long zero blocks followed by further nonzero coefficients."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# Proof: Unbounded support gaps force formal transcendence

***

Suppose $f$ is algebraic. In characteristic zero the derivation
of $\mathbb Q(X)$ extends to the finite algebraic field
$E=\mathbb Q(X,f)$: differentiating a minimal polynomial and
using separability expresses $f'$ in $E$, and the quotient rule
then differentiates every element of $E$. Finite dimension makes
finitely many derivatives of $f$ linearly dependent over
$\mathbb Q(X)$. Clearing denominators gives

$$
 \sum_{r=0}^R p_r(X) f^{(r)}(X)=0,
 \qquad p_r\in\mathbb Q[X],\quad \text{not all }p_r=0.
$$

Writing $f=\sum a_nX^n$ and taking the coefficient of $X^n$
gives, for all sufficiently large $n$, a finite-width recurrence

$$
 \sum_{s=s_-}^{s_+} Q_s(n)a_{n+s}=0,
 \qquad Q_s\in\mathbb Q[n].
$$

This recurrence is nontrivial. A monomial $X^t(d/dX)^r$ has
shift $s=r-t$ and contributes a polynomial in $n$ of degree $r$
to that shift. Among nonzero terms of a fixed shift, the largest
$r$ is unique, so its leading coefficient cannot cancel. Discard
zero $Q_s$ and let $s_+$ be the largest remaining shift. Its
coefficient is nonzero at every sufficiently large integer $n$.

If the width $s_+-s_-$ is zero, every sufficiently late
coefficient $a_{n+s_+}$ vanishes, contradicting infinite support.
Otherwise a sufficiently late zero block of this width forces
the next coefficient zero, by the recurrence solved for its last
coefficient. Induction forces the entire remaining tail to vanish.
Unbounded gaps followed by nonzero coefficients contradict this.

For the complete source in the statement, every coefficient at
$S_j$ is positive and the gap to $S_{j+1}$ is $d_j$.
Unbounded $d_j$ therefore meet the stated hypothesis. In an H1
word, a checkpoint depth is bounded by its containing maximal odd
run; unbounded checkpoint depths imply unbounded $d_j$.

The proof is about formal series. Specializing at a dyadic point
is a different operation and supplies no value-transcendence
conclusion.

## Verification record

Author-recorded proof. Finite arithmetic checks supplement the stated
derivation; no independent verification or external value theorem is
asserted.
