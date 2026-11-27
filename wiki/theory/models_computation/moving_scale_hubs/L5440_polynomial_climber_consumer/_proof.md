---
name: theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_proof
title: "A complete polynomial-climber criterion for boundedness \u2014 proof"
desc: "The boxed predecessor floor gives a lower count for every finite height; a cofinal upper count would imply boundedness."
created: "2026-10-27T03:37:00Z"
updated: 2026-10-27T04:00:45Z
---

# A complete polynomial-climber criterion for boundedness — proof

***

Put \(\theta=21/32\). A deterministic positive integer orbit that repeats a value
is eventually periodic and bounded. Therefore an unbounded orbit is injective
and eventually leaves every finite set. It cannot have only even steps, so after
an odd step and the following halvings it contains a fixed fertile odd integer
\(w\), meaning \(3\nmid w\). This fixed root reaches every finite height.

By [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432's boxed floor]],
at \(X=R/2\ge64w\) at least

\[
2^{-46}(X/w)^\theta=2^{-46-\theta}(R/w)^\theta
\]

distinct positive integers at most \(X<R\) reach \(w\). Each then reaches
every finite \(H\). This proves the lower count. The logarithmic odd-depth
bound of the premise is retained, but is unnecessary for this complete-count
consumer. A cofinal upper count \(o(R^\theta)\) contradicts the lower bound
for this one fixed \(w\); no moving family of roots is used.

For the record consequence, the orbit of every initial \(n\) has a fertile
odd point \(w\le2n\) after a prefix bounded by \(2n\): remove the initial
powers of two, and, if necessary, take one odd image and remove its powers of
two. Suppose \(w\) reaches \(H=\lceil R^\kappa\rceil\), with dyadic
\(R\ge128w\). Every boxed predecessor counted above reaches that height, so
the eventual upper hypothesis forces

\[
2^{-46-\theta}(R/w)^\theta\le C R^\beta,
\qquad R\le C' w^{\theta/(\theta-\beta)}.
\]

Choose the first dyadic \(R\) above this bound, the source threshold \(128w\),
and the fixed eventual threshold. Then \(w\) never reaches its associated
\(H\). Since \(\theta/(\theta-\beta)\ge1\), rounding and the initial prefix
give the stated uniform record bound. This is conditional on the eventual
upper hypothesis, not a consequence of the cofinal hypothesis alone.

The proof uses ordinary integer predecessors of one ordinary integer. It
imports neither the published unboxed exponent 0.84 nor an unrefereed linear
floor, and asserts no corresponding quinary predecessor premise.
