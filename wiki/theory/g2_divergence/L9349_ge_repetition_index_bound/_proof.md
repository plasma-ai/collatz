---
name: theory/g2_divergence/L9349_ge_repetition_index_bound/_proof
title: "Divisibility and the displaced growth index"
desc: "The past supplies the odd factor and the future the power of two; retaining the center displacement gives the same one-sided slope."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Divisibility and the displaced growth index

***

Set $p=243$, $q=128$ and $R=p/q$. Every boundary step strictly
increases a positive state. Iterating the largest deposit gives

$$
x_j\le R^j x_0+\frac{287}{115}(R^j-1)<CR^j.
$$

Equal past words of length $a$ have equal affine deposits, so

$$
x_{j+a}-x_{i+a}=\frac{p^a}{q^a}(x_j-x_i).
$$

Integrality and $\gcd(p,q)=1$ imply $q^a\mid x_j-x_i$, hence
$p^a\mid x_{j+a}-x_{i+a}$. Equal following words of length $b$
similarly imply $q^b\mid x_{j+a}-x_{i+a}$. The factors are coprime,
and the difference is positive. Therefore

$$
p^a q^b\le x_{j+a}-x_{i+a}<CR^{j+a}.
$$

Dividing by $R^a$ yields $q^{a+b}<CR^j$. The center offset $a$
is essential: retaining the extra past divisibility while omitting
that displacement would overstate the bound.

There are only $P(L)$ distinct length-$L$ factors. Two of the factors
starting at $0,1,\ldots,P(L)$ agree. Apply the preceding inequality
with $a=0,b=L$ and $j\le P(L)$, then take logarithms. Splitting
$L$ into past and future yields exactly the same slope
$\log128/\log(243/128)$.

This uses one ordinary positive integer trajectory: divisibility
comes from integral endpoints and the strict difference from positive
expansion. It gives no upper bound on factor complexity. The
[finite complexity witness](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/symbolic_constraints.md)
separates a uniform finite-window restriction from a source-dependent
eventual bound. The same divisibility calculation applies to other
coprime affine maps with the corresponding growth bound; it is not
an exclusion of the signed or native-five controls.
