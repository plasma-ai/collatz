---
name: theory/g2_divergence/native_remainder/L9159_finite_period_scale_barrier/_proof
title: Proof of L9159
desc: Every fixed finite set of periodic binary constraints admits arbitrarily small dyadic slopes using the known output periods; common state consistency remains an extra requirement.
tags: []
sources: []
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T20:43:00Z
---

# Proof of L9159

**Dependency role.**
[[theory/g2_divergence/native_remainder/L9158_anticipating_native_recoding/_index|L9158]]
supplies the known slope $68/128=17/32$ and its four transition deposits.

For a period of length $\ell$, write its source map as
$q^\ell z'=p^\ell z+C$ and its known output map as
$q^\ell W'=p^\ell W+E$. The bounded periodic values are
$z=-C/D_\ell$ and $W=-E/D_\ell$, where
$D_\ell=p^\ell-q^\ell$ is odd and coprime to $q$.
A slope $\alpha=A/q^d$ has dyadic intercept on this isolated period
exactly when
$$
D_\ell\mid q^dE-AC.
$$
Indeed the corresponding intercept is $(AC-q^dE)/(q^dD_\ell)$.
This includes every phase of the period.

The known recoding gives $D_\ell\mid qE-68C$. For
$Q=\operatorname{lcm}D_\ell$, the unit $q$ has finite multiplicative
order modulo $Q$. Choose any positive exponent $T$ with $q^T\equiv1$.
Then
$$
q^{1+jT}E-68C\equiv qE-68C\equiv0\pmod{D_\ell}.
$$
This works simultaneously for every selected period and all rotations.
The slopes $68/q^{1+jT}$ tend to zero, proving the assertion.

An isolated periodic compatibility test constrains only its periodic
intercepts. A universal finite-state recoding must use one intercept on
a state shared by several paths and satisfy every connecting edge.
Nothing in the construction supplies those common choices. Thus it does
not contradict the finite-grid exclusions or construct the shrinking
family of L9158.

For all periods of lengths one through three,
$Q=4545401105$ and $\operatorname{ord}_Q(128)=7617324$.
The finite check verifies the first three displayed slopes by modular
exponentiation for every word of those lengths; it does not construct
the enormous denominator integers. The proof applies to any fixed finite
collection, not merely those tested.

These period points are rational controls. No positive ordinary
infinite binary trajectory, much less a Collatz counterexample, is
claimed. The result is an arithmetic limitation of the specified test.
