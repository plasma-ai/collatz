---
name: theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/_proof
desc: |
  Exact argument, literal controls and limits of the conclusion.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/_proof

***

## Simultaneous inverse formula

Put $u_0=t$ and

\[
 u_l=\frac{2^{a_{j-l}}u_{l-1}-c}{m},\qquad
 B_l=\sum_{q=1}^l a_{j-q},\qquad 0\le l\le k.
\]

Subtract the same recurrence for the source. Induction gives

\[
 u_l-n_{j-l}=\frac{2^{B_l}}{m^l}(t-n_j).
\]

At $l=k$, the source phase is again $n_j$. Since $m$ is odd, the
full-period value is integral exactly when $m^k\mid t-n_j$.
Writing $t=n_j+m^kz$ then gives every intermediate value explicitly:

\[
 u_l=n_{j-l}+2^{B_l}m^{k-l}z.
\]

This proves simultaneous integrality, not merely integrality at the
return phase. The fixed-phase iteration bound in
[[theory/g0_cycles/unit_support/L7879_period_inverse_integrality/_index|L7879]]
is a related consequence; the calculation here does not assume it.

## Ordinary parity, positivity and terminal states

For $l\ge1$, $B_l\ge1$, so the perturbation of the odd source state
is even. Thus all intermediate states are odd. If $c\in\{-1,1\}$
and $u_{l-1}\ge1$, the numerator $2^{a_{j-l}}u_{l-1}-c$ is positive.
The already established integrality makes $u_l$ a positive odd integer.
Induction starts at the positive odd seed $t$.

For $l<k$ the perturbation is divisible by $m$. Hence $u_l$ has the
source phase's nonzero residue modulo $m$. At the final state this
need not hold. If $m\mid u_k$, the equation
$m v+c=2^e u_k$ has no integer solution for $c=\pm1$, by reduction
modulo $m$. Such a state is terminal for backward integer lifting.

Support is a separate condition: none of these arguments excludes new
odd primes in the numerators. At the trivial positive unit-3 phase,
the seed $13\equiv1\pmod3$ gives the supported inverse $17$ when the
allowed primes include $17$, but the next inverse is $67/3$.
The seed $121$ gives $161=7\cdot23$ and then $643/3$; integrality of
one lift does not force support or repeatability.

## Eventual-orbit invariant

Fix the map $T_{m,c}(u)=(mu+c)/2^{v_2(mu+c)}$ on positive odd
integers, where $c=\pm1$ and $m\ge3$. Every positive integral inverse
row has odd output, so its displayed exponent is exactly the dyadic
valuation. Thus $T_{m,c}^l(u_l)=t$. After those $l$ steps, the forward
orbits coincide. In particular, inverse generation from the basin of a
cycle cannot enter a different eventual cycle. It may supply additional
predecessors, but a counting argument still needs enough distinct ones.

The sign is fixed in this assertion. The supported loop
$5\to7\to11\to17\to13\to5$, using $3x-1$ only on its first edge,
is a mixed-sign loop, not an orbit of the positive unit-3 map.

## Scope and controls

The written proof uses actual integer source equations; rational-word
clearing alone supplies neither unit offset nor the positive-integer
premise. Its congruence formula also holds for general integer $c$,
but the positivity conclusion is stated only for unit offsets.
The literal negative cycles through 5 and 17 and multiplier-five
cycles through 13 and 17 satisfy the formula without losing their cycles.
The associated conditional support-graph classifications and finite seed
tests are retained in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/support_graph_repairs|the support-graph analysis]].
