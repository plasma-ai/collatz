---
name: theory/models_computation/tao_power_rate/L14116_threshold_for_unlabeled_inverse_records
desc: |
  A list of unordered inverse trees along a forward path
  loses the meeting component below a linear depth and
  identifies a sampled integer above it. At the square
  threshold exact guessing has summably small success
  over dyadic scales despite full entropy to first order.
tags: []
sources: []
id: L14116
statement: |
  Record at dates 0 through u the unmarked unordered
  rooted trees of inverse paths through depth v, with
  no identifications. Write R for this list and R+ for
  R with the u forward parities. Put theta=log_2 3,
  H_2(p)=p theta with p>1/2, lambda=ln(3p/(1-p)),
  beta=3 ln(3)/(2 lambda)>1. Over all positive starts
  the number of values of R+ is O(2^u 3^(pv)/(v+1)^beta).
  For x uniform on [X,2X), N=log_2 X, u/N tending to
  a in (0,1) and v/N to b>0, R has entropy in bits
  min(N,u+p theta v)+o(N). If a+p theta b<1 then R+
  and the meeting component are asymptotically independent
  in total variation. If a+p theta b>1 then R identifies
  x in the interval with probability tending to one.
  For u=v=floor(N/(1+p theta)) every guess from R+
  succeeds with probability O(N^(-beta)). The count and
  guessing bound are elementary. For the other assertions
  assume the finite-place rational Subspace Theorem.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13794, L13848]
created: 2026-12-19T12:12:47Z
updated: 2026-12-19T12:12:47Z
---

# theory/models_computation/tao_power_rate/L14116_threshold_for_unlabeled_inverse_records

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14116_threshold_for_unlabeled_inverse_records/_proof|_proof]]: Count residue classes by the first crossing of a curved
boundary for inverse words. Recover the inverse letters
even at a swap of isomorphic subtrees.

***

At the square threshold the record retains all but a
vanishing fraction of the entropy of the sampled integer.
Yet even with the forward parities the chance of recovering
that integer tends to zero.

## Observation

Use $T(2y)=y$, $T(2y+1)=3y+2$ on the positive integers.
At $y$ take the rooted tree of all inverse paths of length
at most $v$ ending at $y$, with the empty path at the root.
Extend a path by taking one further predecessor. Keep the
tree shape only. Children are unordered, with no vertex
labels or marked branches. Different paths are separate
vertices even when they reach the same integer.

For integers $u,v\ge0$ let $R$ be the ordered list of these
trees at $x,Tx,\ldots,T^u x$, each to the full depth $v$.
There are no identifications between trees. Write $R^+$
for the list with the $u$ departure parities also given.
Let $C(x)$ be the component under eventual meeting, with
arbitrary dates on both paths.

## Threshold

Use binary entropy $H_2$ and put
$$
 \theta=\log_2 3,\qquad H_2(p)=p\theta,\quad 1/2<p<1,
 \qquad \lambda=\ln\frac{3p}{1-p},\quad
 \beta=\frac{3\ln3}{2\lambda}.
$$
The root is unique by monotonicity. It is below $5/8$
by substitution, so $\ln3<\lambda<\ln5$ and $\beta>1$.

**Count.** Over all positive starts,
$$
 \#\{R^+(x):x\ge1\}\ll 2^u3^{pv}(v+1)^{-\beta}.
$$
Consequently at
$u=v=\lfloor\gamma\log_2 X\rfloor$ with
$\gamma=1/(1+p\theta)=0.5088063\ldots$,
any rule guessing a uniform integer in **any** interval of
$X$ consecutive positives from $R^+$ has success probability
$O((\log X)^{-\beta})$. These two bounds are elementary.

**Information.** Assume the finite-place rational Subspace
Theorem. Take $x$ uniform in $[X,2X)$ for integer $X\to\infty$,
$N=\log_2 X$, $u/N\to a\in(0,1)$ and $v/N\to b>0$.

1. If $a+p\theta b<1$, the law of $(R^+,C(x))$ is within
   $o(1)$ in total variation of the product of its marginals.
   The same holds with $C$ replaced by a fixed binary mark
   having an ordinary mean and invariant under $T$ with
   finitely many exceptions.
2. If $a+p\theta b>1$, with probability $1-o(1)$ the list
   $R$ occurs at only one integer of the sampling interval.
3. At all these scales, including equality, the entropy of
   $R$ in bits is $\min\{N,u+p\theta v\}+o(N)$.

Component independence at equality remains open here.
The guessing bound at the square threshold uses the stated
rounding, not just convergence of the two ratios.

## Standing

Proved, tier 0, recorded by Plasma AI.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]
gives uniform means on mixed progressions below threshold.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
gives the limiting probability law on components.
[[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848]]
supplies a uniform lower bound on the odd count available
in a unit tree.

## How to verify

Check the first crossing under the tilted word law and
the cost of shifting the forward root. At a swap compare
the two even children after truncating the parent trees.
For recovery check the one trit lost at the first odd step.

## Roadmap

- [x] Locate the threshold and bound exact guessing there.
- [ ] Decide whether the component is asymptotically independent
  of the record at the square threshold.
