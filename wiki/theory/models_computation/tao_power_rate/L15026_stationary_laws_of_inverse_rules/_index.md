---
name: theory/models_computation/tao_power_rate/L15026_stationary_laws_of_inverse_rules
desc: |
  With at least two random choices per input, a finite
  transition matrix classifies stationary laws of an
  inverse gap rule. Only the low trits can be biased.
tags: []
sources: []
id: L15026
statement: |
  On 3-adic units repeatedly sample a legal list of m inverse
  gaps from a finite set with probabilities depending only on
  the first r+m trits, r,m>=1. Each class must admit at least
  two positive choices. For Q on the low r trits extend by m
  uniform trits, make one draw and take the low r output trits.
  Stationary laws are precisely stationary vectors for Q with
  independent uniform high trits. A function of finitely many
  trits with zero mean for every such law has exponentially
  small fixed deviations of empirical averages uniformly in
  the starting unit. [map: 3-adic inverse gaps]
status: proved
tier: 0
depends_on: [L15023]
created: 2026-12-24T17:27:52Z
updated: 2026-12-24T17:27:52Z
---

# theory/models_computation/tao_power_rate/L15026_stationary_laws_of_inverse_rules

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15026_stationary_laws_of_inverse_rules/_proof|_proof]]: A bound on the largest conditional path probability forces
full trit entropy on every component. Monotone increments
make it exact beyond the finite lookahead.

***

**An inverse rule with two genuine choices at every site can
bias its initial trits, but at stationarity the remaining trits
are independent and uniform.**

## Statement

Fix $m,r\ge1$. At a $3$-adic unit $z$, choose a list of $m$
positive gaps from a fixed finite set using only $z\bmod3^{r+m}$.
Apply $y\mapsto(2^gy-1)/3$ for each gap in sequence. All
intermediate and final sites must be units. Every input class
has at least two distinct lists of positive probability. Sample
with fresh randomness at every step. Denote the sites at list
boundaries by $Z_0,Z_1,\ldots$.

On the invertible classes modulo $3^r$, define $Q$ by filling
in the next $m$ trits independently and uniformly, drawing one
list and reading the output class. The stationary laws of sites
are exactly the stationary vectors of $Q$ extended by independent
uniform higher trits.

If a real function $b$ of finitely many trits has mean zero
for every such extension then, for each $\epsilon>0$, there
are $c,C>0$ such that
$$
   \sup_z\Pr_z\left(\left|\sum_{i<N}b(Z_i)\right|
                   \ge\epsilon N\right)\le C e^{-cN}.
$$

## Standing

[[../library/bobcik_2026_uniform_growth_of_pruned_trees/uniform_trits|Bobčík, §8]] uses high trit
uniformity for a choice between regular and exceptional lists.
Here the [[theory/models_computation/tao_power_rate/L15023_information_in_the_ternary_record/_index|stationary record identity]]
permits arbitrary finite lookahead and gives a direct proof for
all stationary laws. See `ph_random_rules` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.

## How to verify

The matrix $Q$ advances laws with an independent uniform tail.
For arbitrary initial sites, the low trits alone need not form
a Markov chain. To test the visit statement subtract $3^{-s}$
times a low-class indicator from one of its extensions by $s$
trits.

## Roadmap

[[theory/models_computation/tao_power_rate/L13847_entropy_weights_on_inverse_words/_index|Optimization over schedules]]
requires freedom to choose both terminal trits. The stationary
law assertion asks only for two choices, possibly with the
same terminal trit. It does not prove that a deterministic
inverse path has uniform digits.
