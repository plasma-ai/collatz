---
name: theory/g2_divergence/L4319_odd_completion_cost/_proof
title: 'Odd completion is charged in the original fork rows: proof'
desc: |
  A surviving odd factor of alpha forces a congruence on the full three-row weights, while its zero class has an explicit inherited coefficient norm.
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# Odd completion is charged in the original fork rows: proof

***

Use positive odd parts and positive content. Since $K(z)=0$,
$\alpha$ divides $J(z)$. Also

$$
J=\Gamma K+\alpha(uH_1+vH_2),\qquad
J_A\equiv\Gamma\kappa\pmod A.
$$

For any integer row, $\gcd(J_A,J_B)=\gcd(J_A,J(z))$.
Since $A\mid J(z)$, this gives

$$
\gcd(A,c)=\gcd(A,\Gamma\kappa).
$$

Prime by prime, the odd part of $J(z)/c$ therefore contains

$$
\frac{A}{\gcd(A,\Gamma\kappa)}
=\frac{\mu}{\gcd(\mu,\Gamma)}.
$$

If a primitive row $f$ has nonzero value $2^\nu m$, with $m$ odd,
then $2^\nu|m|=|f(z)|\le z\|f\|_1$ because $z\ge1$.
This proves the stated ratio bound. Since $B\ge1$,
$|\Gamma|\le BC$ at raw budget $C$; for nonzero $\Gamma$,
$\gcd(\mu,\Gamma)\le\min(\mu,BC)$. A pure power has odd
part one, forcing $\mu\mid\Gamma$ and hence $BC\ge\mu$.

For $\Gamma=0$ the coefficient $t$ must equal $-u-Bv$.
The common factor $\alpha$ may then be removed from both generators
together, but the cost stays $|u|+|v|+|u+Bv|$. Independently normalizing
generators would change the coefficient problem.

## Canonical application and controls

[[theory/g2_divergence/L4316_two_failure_fork_precision/_index|The first internal separation identity]]
constructs rows of this type: $F=K+2\alpha U$ and
$G=nF+mK+\epsilon\alpha W$, with exactly one of $n,m$ nonzero
and $B=n+m$ a power of three. Thus
$H_1=2U$ and $H_2=2nU+\epsilon W$. This is an application of the
general algebraic statement, not an extra hypothesis needed in its proof.

At source $704$ with starts $(13,22,46)$ and depth $1$,
$\mu=59,B=3$. The useful weights $(38,4,9)$ and $(54,4,-7)$
both have $\Gamma=59$. The first pure-power $\Gamma=0$ form
instead costs $62$, with weights $(27,2,-33)$ and primitive row
$(6095169,3968320)$ of value $2^{32}$.

For $5x+1$, $2U$ is replaced by $(p-1)U$ and the reference powers
by powers of $p=5$. The same necessary congruence holds on the shifted
lattice $z=3x+1\equiv1\pmod3$. For $3x-1$, a vanishing form such
as $Z-4$ fails the explicit nonzero-evaluation hypothesis. This algebra
alone supplies no distinction between divergent histories of the maps.
