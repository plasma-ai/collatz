---
name: theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count
desc: |
  The product up to the first visit to one has an
  atomless limiting measure on a compact null set.
  At a fixed odd count, reciprocal weights give the
  same measure up to a constant, jointly with an
  independent normal fluctuation of the input size.
tags: []
sources: []
id: L13863
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers.
  Let V consist of starts visiting one. For x in V
  let h_0(x) be the first time at one, allowing zero,
  and l(x) the number of odd departures before it.
  Put D(x)=x 3^(l(x)) 2^(-h_0(x)), R=4/3, theta=log_2 3,
  beta=2-theta, c=(ln R)/2. The closure K_D of D(V)
  is a compact Lebesgue null subset of [b_0,1] for
  some b_0>0. As X tends to infinity the sum over
  x in V through X of point masses at D(x), divided
  by X, converges weakly to an atomless measure nu
  on K_D of mass rho, the positive natural density of V.
  The sum of 1/x over x in V with l(x)=l is bounded
  uniformly in integers l>=0. As l tends to infinity
  the sum over odd x in V with l(x)=l of point masses
  at (D(x),(log_2 x-beta l)/sqrt(2l)) weighted by
  1/x converges weakly to c times the product of nu
  and the standard normal law. On all x in V with
  l(x)=l the limit is twice this measure.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13807, L13826]
created: 2026-12-14T10:58:20Z
updated: 2026-12-14T10:58:20Z
---

# theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13863_first_visit_products_at_fixed_odd_count/_proof|_proof]]: Stop at the first site in a finite interval to
approximate the product. Rule out an atom by a
sparse set of first targets. Sum the binomial
convolution in the date at fixed odd count.

***

**With reciprocal weights at a fixed odd count,
the first-visit product and the fluctuation in the
log of the starting value are independent in the limit.**

## Statement

Use the shortcut $T(2x)=x$, $T(2x+1)=3x+2$ on positive
integers. Let $V$ be the set of starts visiting one.
For $x\in V$ let $h_0(x)$ be the first date at one
and $l(x)$ the number of odd departures before that
date. Both are zero at one. Put
$$
 D(x)=x3^{l(x)}2^{-h_0(x)}
     =\prod_{\substack{0\le i<h_0(x)\\ T^ix\ {\rm odd}}}
                  \frac{3T^ix}{3T^ix+1},
 \qquad K_D=\overline{\{D(x):x\in V\}} .
$$
Write
$$
 R=4/3,\qquad \theta=\log_2 3,\qquad
 \beta=2-\theta,\qquad c=\tfrac12\ln R .
$$

The set $K_D$ is compact, has Lebesgue measure zero
and lies in $[b_0,1]$ for some absolute $b_0>0$.
There is an atomless measure $\nu$ on $K_D$ with
$$
     \frac1X\sum_{\substack{x\le X\\x\in V}}\delta_{D(x)}
                   \ \Longrightarrow\ \nu
                    \qquad (X\to\infty).
$$
Its mass is $\rho$, the natural density of $V$, and
$\rho>0$. Here $\delta_y$ denotes a unit point mass
and the arrows denote weak convergence of finite measures.

Write $\mathcal N$ for the standard normal probability
law. As the positive integer $l$ tends to infinity,
$$
 \sum_{\substack{x\in V,\ x\ {\rm odd}\\ l(x)=l}}
 \frac1x\,\delta_{\left(D(x),\,(\log_2 x-\beta l)/\sqrt{2l}\right)}
        \ \Longrightarrow\ c\,\nu\otimes\mathcal N .          \tag{1}
$$
With all starts in $V$ at the same count, the limit
is $2c\,\nu\otimes\mathcal N$. Moreover,
$$
       \sup_{l\ge0}\ \sum_{\substack{x\in V\\ l(x)=l}}
                              \frac1x<\infty .                \tag{2}
$$

## What it says

The left side of (1) has mass tending to $c\rho$.
Dividing by the row mass gives the limiting product
law $(\nu/\rho)\otimes\mathcal N$. For $B_n\ge1$ with
$\log_2 B_n=o(n)$, the weight of $x\le B_n$ tends to
zero uniformly in rows $l\ge n$. Indeed the upper
cutoff in the normal coordinate tends uniformly to
$-\infty$ and the converging measures are tight.

## What it does not give

The limit gives no rate for shrinking intervals
of products. It does not determine whether $\rho=1$.

## Comparison

[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]]
retains the first target, date and odd count. Here
we sum over dates at a fixed count and keep the
real product along the entire path to one.

## Standing

Proved, tier 0, recorded by Plasma AI. A working text
on oscillations gave the product marginal and absence
of atoms. A separate reader (Astra), distinct from
its writer and the author of this card, checked both.
A second reader (Astra) independently obtained the
joint limit (1) using finite target sets in a study
of counts in moving intervals. The proof here derives
both limits and uses one sparse set for each proposed
atom. A separate reader (Sol) checked the draft proof,
including (5) and the removal of the even inputs.
No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a) and (b)]]
give tightness of the state at the first tilted
minimum and positivity of the density of $V$.
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]]
gives the first-target law for sparse sets. Its proof
supplies the estimate for distinct states and the
absolutely summable array with its binomial convolution
and total mass.
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826 (2)]]
gives the null closure and the positive lower bound
for the products.

## How to verify

For a proposed atom check the count of targets in
each dyadic interval and the size of any earlier
hit of the same set. In the convolution add both
remaining counts from the first target. Check the
sum over durations before removing even inputs and
keep the change of one in their binary logarithm.

## Roadmap

- [x] Identify the product measure and prove (1) and (2).
- [ ] Independent adversarial verification for tier 1.
