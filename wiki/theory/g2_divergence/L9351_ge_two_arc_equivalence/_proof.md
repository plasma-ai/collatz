---
name: theory/g2_divergence/L9351_ge_two_arc_equivalence/_proof
title: "Reconstruction from the hull arcs"
desc: "A short interval leaves a unique integral deposit in each residue class, while a convergent tail series supplies the refined arcs and formal shadows."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Reconstruction from the hull arcs

***

Write $p=243$, $q=128$ and $c_b,r_b$ as in the statement.
The literal block maps are

$$
x'=(px+c_b)/q,\qquad x\equiv r_b\pmod q.
$$

For an infinite positive ordinary path with labels $b_j$, define

$$
\tau_j=\sum_{k\ge0}\frac{c_{b_{j+k}}}{p}
\left(\frac qp\right)^k\in I.
$$

Then $p\tau_j-q\tau_{j+1}=c_{b_j}$ and
$\theta_j=(x_j+\tau_j)/q$ satisfies $\theta_{j+1}=R\theta_j$.
Its fractional part is $(r_{b_j}+\tau_j)/q$; these quantities are
strictly between zero and one. The first digit of the tail sharpens
$\tau_j\in I$ to $(c_{b_j}+qI)/p$, giving exactly the stated $F_b$.
Thus the ordinary path implies refined-arc confinement, which implies
hull-arc confinement.

Conversely suppose $\theta_j=\theta R^j>0$ lies in the hull arcs
modulo one. They are disjoint and lie inside $(0,1)$, so choose their
unique labels and set

$$
x_j=q\lfloor\theta_j\rfloor+r_{b_j}>0,\qquad
\tau_j=q\{\theta_j\}-r_{b_j}\in I.
$$

These $x_j$ are positive integers. The geometric recurrence gives

$$
q x_{j+1}-p x_j=p\tau_j-q\tau_{j+1}
\in\left[\frac{24257}{115},\frac{37613}{115}\right].
$$

The left side is congruent to $c_{b_j}$ modulo 128. In the displayed
interval the only such integer is $c_{b_j}$: both endpoints lie
strictly between 210 and 328, while the neighboring representatives
of 251 or 287 differ by 128. Hence the integer states obey the
literal block maps and domains, proving the converse.

Finally for any binary word, without an integer source, the same tail
series gives $f_j=(r_{b_j}+\tau_j)/q\in F_{b_j}$ and

$$
pf_j-qf_{j+1}
=\frac{p r_{b_j}+c_{b_j}-q r_{b_{j+1}}}{q}
\in\{84,136,-15,37\}.
$$

These local identities leave the integral lift open. If
$\theta_j=g_j+f_j$, that lift must also satisfy
$qg_{j+1}-pg_j=pf_j-qf_{j+1}$ with all $g_j$ integers. No such lift
is supplied for an arbitrary binary word. Thus no balance or low
complexity theorem follows from the real-shadow conditions alone.
The [symbolic tests](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/symbolic_constraints.md)
record this distinction and the native controls. Ordinary integrality
enters the converse in the integer deposit and the unchanged positive
$x_0$; the formal shadow calculation alone excludes no control map.
