---
name: theory/models_computation/L9690_odd_order_valuation_filter/_proof
title: "Proof of L9690"
desc: "Factoring a common power of two from the exponents produces a Jacobi-symbol obstruction to odd order."
tags: []
sources: []
created: 2026-10-28T06:46:00Z
updated: 2026-10-28T06:46:00Z
---

# Proof of L9690

***

Suppose instead that $s=v_2(n)\leq v_2(E)$. Set
$n_0=n/2^s$ and $E_0=E/2^s$. Then $n_0$ is odd and

$$
3^{n_0}<2^{E_0}<4^{n_0},\qquad
F=2^{E_0}-3^{n_0}\mid D.
$$

There is no integer $E_0$ with $3<2^{E_0}<4$, so $n_0\ne1$.
Thus $n_0\geq3$, $E_0\geq5$, and $F\equiv5\pmod8$.
In particular $F>1$ is odd. If $b=\operatorname{ord}_D(2)$ is odd,
then $2^b\equiv1\pmod F$ and

$$
\bigl(2^{(b+1)/2}\bigr)^2\equiv2\pmod F.
$$

Hence 2 is a square modulo F and has Jacobi symbol 1. The elementary
supplement $(2/F)=(-1)^{(F^2-1)/8}$ gives -1 for $F\equiv5\pmod8$,
a contradiction. Therefore $v_2(n)>v_2(E)$.

For odd r, the order $2E-r$ is odd, so the stated exceptional-order
consequence is immediate. This is arithmetic on parameters. Ordinary
integrality is not used until a separate construction supplies an ordinary
source and a native target.
