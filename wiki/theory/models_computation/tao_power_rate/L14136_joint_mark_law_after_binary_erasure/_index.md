---
name: theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure
desc: |
  Resampling fixed intervals of binary digits gives a mixture of
  one common draw and two independent draws of a vector of marks.
  Brownian zeros determine the weights. The variance of the block
  means follows the arcsine law uniformly in the number of high
  digits retained.
tags: []
sources:
  - "Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1)"
id: L14136
statement: |
  Assume the finite-place rational Subspace Theorem. Use shortcut
  T(2x)=x, T(2x+1)=3x+2 on positive integers. A mark is bounded
  and real, satisfies f(Tx)=f(x) outside a finite set and is
  extended by zero at nonpositive integers. Take any fixed mark
  f and any fixed finite vector F of marks. On uniform integers
  1 through X the means of f and f^2 tend to d(f) and d(f^2)
  and the law of F tends in total variation to mu as real X
  tends to infinity. Put V=d(f^2)-d(f)^2 and
  gamma=1-(log_2 3)/2. For each fixed finite union E of intervals
  [a,b) with 0<=a<b<=1 take x uniform on the integers in [0,2^n).
  Form x' by replacing the digits at positions floor(an)<=i<floor(bn)
  for any constituent by independent fresh fair bits, keeping all
  others, with position 0 lowest. As n tends to infinity the law
  of (F(x),F(x')) converges in total variation to one common mu
  draw with probability Psi(E) and two independent mu draws
  otherwise. For standard Brownian motion W from zero, Psi(E)
  is the probability that W_s is nonzero whenever 0<=s<=1 and
  1-s lies in the union of (gamma a,b) over these intervals.
  Psi(empty)=1 and Psi([a,b))=(2/pi) arcsin sqrt((1-b)/(1-gamma a)).
  For integer 0<=j<=n let V_n(j) be the variance with equal weights
  of the means of f over the 2^j successive blocks of 2^(n-j)
  integers in [0,2^n). The maximum over these j of the absolute
  difference between V_n(j) and V (2/pi) arcsin sqrt(j/n) tends
  to zero as n tends to infinity. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:58:39Z
updated: 2026-12-20T04:58:39Z
---

# theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14136_joint_mark_law_after_binary_erasure/_proof|_proof]]: Reverse the free and stopped transitions of the count difference.
Recover the law of two mark vectors from scalar covariances, then
use nested projections for uniformity over the block sizes.

***

**The locations of the resampled digits determine one mixing
weight for the whole vector of marks.**

## Statement

Assume the finite-place rational Subspace Theorem. On positive
integers take $T(2x)=x$, $T(2x+1)=3x+2$. A mark is a bounded
real function with $f(Tx)=f(x)$ off a finite set. Extend it by
zero to nonpositive integers. Fix a mark $f$ and a finite vector
$\mathbf f$ of marks. On uniform integers in $[1,X]$ the means of
$f$ and $f^2$ tend to $d(f)$ and $d(f^2)$, and the law of
$\mathbf f$ tends in total variation to $\mu$ as real $X\to\infty$.
Put
$$
 V=d(f^2)-d(f)^2,\qquad \gamma=1-\tfrac12\log_2 3 .
$$

Fix a finite list of intervals $[a,b)$ with $0\le a<b\le1$ and
let $E$ be their union. For each positive integer $n$ take $x$
uniform on the integers of $[0,2^n)$. Number its digits from
zero at the low end. To obtain $x'$ replace the bits in
$$
 E_n=\bigcup_{[a,b)}[\lfloor an\rfloor,\lfloor bn\rfloor)
          \cap\mathbb Z
$$
by fresh independent fair bits and keep the rest. For standard
Brownian motion $W$ from zero put
$$
 U=\bigcup_{[a,b)}(\gamma a,b),\qquad
 \Psi(E)=\Pr\{W_s\ne0\text{ for all }s\in[0,1]\text{ with }1-s\in U\}.
$$
Both unions use the given list. With $\Delta_\mu$ the law of
$(Z,Z)$ for $Z$ of law $\mu$, as $n\to\infty$ we have
$$
 \mathcal L(\mathbf f(x),\mathbf f(x'))
     \longrightarrow \Psi(E)\Delta_\mu+(1-\Psi(E))\mu\otimes\mu
     \quad\text{in total variation}.
$$
In particular $\Psi(\varnothing)=1$ and
$$
 \Psi([a,b))=\frac2\pi\arcsin\sqrt{\frac{1-b}{1-\gamma a}} .
$$

For integers $0\le j\le n$ take the means of $f$ on the $2^j$
consecutive blocks of $2^{n-j}$ integers in $[0,2^n)$. Write
$\mathcal V_n(j)$ for their variance under equal weights. Then
$$
 \max_{0\le j\le n}
 \left|\mathcal V_n(j)-V\frac2\pi\arcsin\sqrt{j/n}\right|
 \longrightarrow0 .
$$

## What it says

The common draw is a draw of all coordinates together. In the
other part of the mixture each draw still has the original joint
law. For a single mark the limiting covariance is $V\Psi(E)$.

## What it does not give

The union is fixed before taking the limit. Uniformity in $j$
concerns the block variances. The result gives no rate for general
unions or rule for erasing a growing list of individual positions.

## What was on file and what is new

The low-bit resampling estimate of L13744(b1) bounds the chance
of failing to meet with equal counts by step $n$ on the $n$-bit
cube. Here the positions may lie in several separate intervals
and the conclusion specifies the joint law of marks even when
they have infinitely many values.

## Standing

Proved, tier 0. This is clause (1) of
`theorem_d_mark_at_related_starts` in
`paper/parts/front_matter/introduction.tex`. The proof derives
the law and the uniform limit from the two-sample comparison in
`paper/parts/p02_two_starts/erased_digits.tex`.

**Dependency roles.** In `lem_sparse_input_words` the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem]]
separates frequencies over $\mathbb Q$ at $\infty,2,3$ with fixed
dimension and fixed independent forms at each place. The library
checked the statement against the journal images and imports the
theorem. The separation threshold is ineffective. The paper proves
the mark means and the Brownian last-zero formula used here.

## How to verify

In [_proof.md](_proof.md) check the contribution of the final
shared interval, the mass killed on reversing the transitions
and the case of an interval ending at $1$. Then check
polarization on atoms and the two endpoints of the variance profile.

## Roadmap

The fixed-union law and the uniform variance profile are proved.
