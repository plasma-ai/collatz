---
name: wu_wang_2014_irrationality_measure_log3/theorem_1
desc: |
  Theorem 1 on p. 266 bounds a linear form in 1, ln 2 and ln 3.
  The height omits the constant coefficient. The zero constant
  case bounds the minimum of a cycle in terms of its reduced period.
tags: []
sources: []
created: 2026-12-22T23:11:36Z
updated: 2026-12-22T23:11:36Z
---

# wu_wang_2014_irrationality_measure_log3/theorem_1

***

## Theorem 1

For every $\epsilon>0$ there is an effectively computable positive
integer $H_0(\epsilon)$ such that all integers $p,a,b$ with
$H=\max\{|a|,|b|\}\ge H_0(\epsilon)$ satisfy
$$
 |p+a\ln 2+b\ln 3|\ge H^{-4.1163051-\epsilon}.
$$
The [journal version](./_index.md) states this on p. 266 and gives
the argument in §2 starting on that page. The constant coefficient
$p$ is unrestricted. The result supplies no numerical threshold.

**Read status: claims checked.** The quantifiers, exponent and
height agree with the printed statement. The proof is not verified
here. The application below only needs a bound for two logarithms.
The lemma on the irrationality measure of $\log_3 2$ in
[the paper](../../paper/parts/p05_non_reaching_orbits/rising_blocks.tex)
gives that bound with exponent $4.12$ and an absolute constant.

## Application

The [[../wiki/theory/g0_cycles/L14196_occupation_on_reduced_period_blocks/_proof|cycle occupation bound in L14196]]
uses $p=0$, $b=-q$ and $\epsilon=1/100$. The reduced mean $a/q$
tends to $\log_2 3$. Combining $H\le 2q$ with the upper estimate
of order $q/M$ from the cycle product gives $M\ll q^{5.13}$
for the cycle minimum.
