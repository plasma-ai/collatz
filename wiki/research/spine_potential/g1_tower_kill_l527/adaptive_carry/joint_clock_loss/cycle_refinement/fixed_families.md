---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/fixed_families
desc: A fixed-support exponential-polynomial calculation does not bound growing-period families.
tags: []
sources: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/fixed_families

***

This is an elementary restricted-family calculation, not a bound
uniform over generalized cycles.

Fix the period, all coefficient polynomials, finite supports and prime
bases. After parametrizing one infinite arithmetic progression by $s$,
suppose
$$
D_i=d_is+d'_i,\quad K_i=k_is+k'_i,\qquad d_i,k_i\ge0,
$$
with integer slopes, and every bank and toll is a finite exponential
polynomial
$$
f(s)=\sum_Ic_I(s)\prod_{p\in\mathcal P}p^{I_ps},
\qquad c_I\in\mathbb Q[s],\quad I_p\ge0.
$$
Assume these data are admissible integer cycles for all sufficiently
large $s$, with $2,q\in\mathcal P$ and natural units modulo $2q$.

Combine identical monomials. Distinct prime monomials have distinct
growth rates by unique factorization. Define $\mu(f)$ as the greatest
remaining rate and $\xi(f)$ as that of the part with exponent zero
on $2^s$. For an odd integral bank, this free part cannot vanish:
otherwise a fixed denominator times the bank is divisible by $2^s$
for all large $s$, contradicting oddness. Therefore
$$
0\le\xi(m)\le\mu(m),\qquad
\log_2 f(s)=\mu(f)s+O(\log s)
$$
for positive $f$.

Put $\Psi(m)=\mu(m)-\xi(m)$, and on an edge write
$u=\mu(m),v=\mu(n),x=\xi(m),y=\xi(n),\gamma=\mu(C)$ and
$a=\log_2q$.

For the positive sign,
$v=\max(ad+u,\gamma)-k$. If $k>0$, the free-part identity forces
$\gamma\ge ad+x$. If $\gamma\le ad+u$, then
$$
k-\gamma+\Psi(n)-\Psi(m)=ad+x-y-\gamma\le0.
$$
If $\gamma\ge ad+u$, the same expression is $x-u-y\le0$.
If $k=0$, the free-part identity gives
$ad+x\le\max(y,\xi(C))\le\max(y,\gamma)$.
The same two cases, using $y,\gamma\ge0$, again give the inequality.

For the negative sign, positivity implies $\gamma\le ad+u$ and
$v\le ad+u-k$. The free-part inequalities are unchanged. They again
give $k-\gamma+\Psi(n)-\Psi(m)\le0$.
This applies to $q=3$ with either sign and to natural $q=5$.

Summing around the fixed cycle cancels $\Psi$ and gives
$\sum\gamma_i\ge\sum k_i$. Consequently
$$
W(s)\le-.01\left(\sum_i k_i\right)s+O(\log s).
$$
If any $k_i>0$, this tends to $-\infty$. If all $k_i=0$,
the $K_i$ are fixed and $C_i\ge1$ bounds $W$ directly.
This avoids a zero-slope ambiguity in the lower-order terms.

## Scope of the obstruction

There is no constant uniform over supports, coefficient polynomials,
prime sets, periods or families. At fixed period the conditional
analytic argument already covers arbitrary deformations.
A literally fixed finite graph of bank expressions can also be
handled by its finitely many simple cycles; a finite set of formal
edge rules acting on arbitrary banks is not such a graph.

A growing word or changing support is outside this calculation.
It therefore does not close the arithmetic selection gap in the
bounded-toll construction.
