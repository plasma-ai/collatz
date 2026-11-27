---
name: theory/g1_tower/L3653_proportional_gap_odd_coset/_proof
desc: Evaluation modulo one further dyadic bit defines the coset and gives the conditional Liouville contradiction.
tags: []
sources: []
created: 2026-10-26T23:01:58Z
updated: 2026-10-26T23:01:58Z
---

# theory/g1_tower/L3653_proportional_gap_odd_coset/_proof

***

Each term defining $T_J$ increases when a column index increases, so
its maximum on the $n$-subsets of $\{0,\ldots,2n-1\}$ occurs at
$J=(n,\ldots,2n-1)$. Substitution in the clocks gives the stated
$K_n$. By L3652 all $Q_J$ have exact valuation $L_n=K_n+n/2$ at
$\rho$. Therefore evaluation followed by division by $2^{L_n}$
and reduction modulo two sends every generator to one.

In particular any polynomial relation $\sum c_JQ_J=0$ has
$\sum c_J=0\pmod2$. The displayed rule for $\ell_n$ is consequently
independent of representation and nonzero. Its odd coset is nonempty,
and every member has exact, finite valuation $L_n$ at $\rho$.
One can construct this coset from the integer coefficient vectors by
appending a parity coordinate one to each generator; the unknown bank
is not needed in the construction.

Suppose $\rho=p/q$ is a fixed rational in lowest terms with $q>0$.
Since $\rho\in\mathbb Z_2$, $q$ is odd. For $Q$ in the odd coset,
$q^nQ(p/q)$ is a nonzero integer and

$$
2^{L_n}\le |q^nQ(p/q)|
\le\max(|p|,q)^n\|Q\|_1.
$$

The norm hypothesis contradicts this for a fixed rational. For a
positive integer bank $M$, the bound is simply
$2^{L_n}\le M^n\|Q\|_1$. The same $M$ is used for every $n$;
no conclusion is drawn from varying finite-prefix realizers.

Dividing a polynomial by its complete integer content $c$ cannot
decrease its value-minus-log-norm margin: that margin changes by
$\log_2 c-v_2(c)\ge0$. This observation is optional; the coset
itself is defined before further primitive division.

## Why volume is insufficient

Consider instead the explicit coefficient lattice

$$\mathcal L=\{P\in\mathbb Z[X]:\deg P\le n,\ P(1)\equiv0\pmod{2^K}\}.$$

It has basis $2^K,X-1,\ldots,X^n-1$ and index $2^K$.
Its evaluation character is $P\mapsto P(1)/2^K\pmod2$.
Every member of its odd coset has $\|P\|_1\ge|P(1)|\ge2^K$.
A small mean covolume per dimension therefore does not imply a short
member in the required coset. The open estimate needs the actual
source-dependent generator module, not only its index.

**Verification.** Author-recorded deduction from L3652. The latter's
finite-state proof remains at its stated author standing. The norm
hypothesis and the unconditional tape exclusion remain open.
