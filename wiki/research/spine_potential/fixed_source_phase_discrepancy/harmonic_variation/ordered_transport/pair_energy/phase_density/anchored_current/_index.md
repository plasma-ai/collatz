---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current
desc: "Exact moving-cut currents and a scalar-corrector barrier isolate the open signed anchored-density estimate."
tags: []
sources: []
created: 2026-10-28T20:15:39Z
updated: 2026-10-28T21:47:53Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/evidence/_index|evidence/]]: Optimization-safe exact checks retain the complete moving masks, fixed counterexamples and original-source controls.

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/_index|finite_cut/]]: Fixed finite cuts and explicit endpoint window banks leave the signed estimate on the unpaid sources open.

***

The target remains no divergent ordinary positive shortcut orbit (L529).
The complete CDF of L10696 is
$A_n(z)=\sum_{j>0,j\equiv2\ (3)}w_n(j)\mathbf1_{\theta_n(j)\le z}$.
The sufficient open link is

$$
\sup_n\frac{A_n(\theta_n(m))}{\theta_n(m)}<\infty
\quad\text{for every fixed ordinary }m\equiv2\pmod3.           \tag{1}
$$

Its own atom bounds $h_n(m)=w_n(m)/\theta_n(m)$, and L10427 then gives a
bounded orbit. Every positive orbit reaches a canonical first odd output.
The stronger uniform estimate is L10700; the corrected signed-time
alternative L10695 is also open. The complete pair law, terminal subtraction,
completion cost, carry credit, leakage and birth terms remain as in L10696,
L10692 and L10693. No strict weakening of L529 is claimed.

## Exact masks and the surviving current

For the principal residue branches $e,o$ of L10705, let
$f_u(r,q)=\mathbf1_{r\le\lfloor qu\rfloor}$ and
$\mathcal D f=b f\circ e+a f\circ o$.
The exact dual of L10697 is
$A_n(3\,2^n u)=\mathcal D^n f_u(2,3)$ for $0\le u<1$.
At $z=3\,2^n(K+u)$ one must also add $K(a+b)^n$.
Before a fixed anchor enters its canonical first period, this term cannot
be dropped. After entry the sector cutoff is exactly
$\lfloor x_n(m)3^{o-o_n(m)}\rfloor$. Low-sector floors, zero modes,
both ordered mixed branches and the terminal source integer remain present.

[[theory/models_computation/pair_trace/L10703_anchored_mask_current/_index|The exact moving-cut current]]
gives $R_{n+1}-\kappa R_n=S_n(m)$, where $R_n=A_n(\theta_n(m))/\theta_n(m)$.
Thus the missing estimate is a source-dependent uniform upper bound on

$$
\sum_{t=n_0}^{H-1}\kappa^{H-1-t}S_t(m)\quad(H\ge n_0).         \tag{2}
$$

The arithmetic direction of crossings is proved: entries have larger odd
count than the anchor and exits have smaller odd count. This restricts the
support but supplies no favorable bound; incoming sectors are heavier.
At anchor $2$, time $21$, companion $41$ defeats both nonpositive current
and payment by query dilation alone. The next construction must combine
branch imbalance with these ordered entries and exits over time, keeping
joint dependence on the actual anchor and window. The exact identities and
their support restrictions pass the retained first tests. No quantitative
corrector for (2) has been constructed. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/_index|The fixed-cut formulation and mandatory-even banks]] pay explicit endpoint regions while leaving the remaining signed mass open.

## Why common-cut diagonal payments are insufficient

Suppose $A_{n+k}(z)\le\kappa^k A_n(z)+B_{n,k}(z)$. Iterating at a common
cut $z$ for $H=r+Kk$ gives

$$
A_H(z)\le\kappa^{Kk}A_r(z)
 +\sum_{j=0}^{K-1}\kappa^{k(K-1-j)}B_{r+jk,k}(z).              \tag{3}
$$

At $z=\theta_H(m)$, every earlier payment is evaluated at that terminal
query, not at its own earlier query. Summability only of
$B_{n,k}(\theta_n(m))/\theta_n(m)$ does not bound these rows.
For an abstract counterexample take $k=1$, $z_n=n+1$,
$A_n(z)=2^n\mathbf1_{z\ge n+1}$, and
$B_n(z)=(2-\kappa)2^n\mathbf1_{z\ge n+2}$.
The common-cut inequality holds, and $B_n(z_n)=0$, while
$A_n(z_n)/z_n=2^n/(n+1)$ is unbounded. This refutes an inference,
not a Collatz estimate.

A sufficient repair bounds the discounted rows of (3), including its initial
term, after division by the terminal query. The initial term is bounded here:
at each fixed starting depth $r$, periodicity gives a finite supremum of
$A_r(z)/z$. A stronger condition is $B_{n,k}(z)\le b_n z$ for all $z$ with
$\sum b_n<\infty$. Neither payment estimate is proved. Formula (2) instead
keeps the actual moving-query current directly.

[[theory/models_computation/pair_trace/L10704_boundary_only_block_contraction/_index|The common-cut inequalities for block lengths three, four and six fail]]
where fresh-source and periodic-completion contributions are zero.
Changing block length has not made the interior imbalance a boundary term.
Other lengths and actual interior signed correctors are outside those witnesses.

## Scope of the scalar repair

[[theory/models_computation/pair_trace/L10705_scalar_modulus_corrector_barrier/_index|The power-corrector barrier]]
constructs the superharmonic function $50+q/r^{5/4}$, but proves that no
replacement $\Psi(q)+Kq/r^{5/4}$ dominates the sharp seed $q/r$ on all
root-reached states. Its softened moment has lost precisely the weight
needed by the density supplier. This closes that certificate family without
excluding an anchor/window-dependent construction for (2).

## Original sources and controls

The original interval is $I_{16}=\{17,\ldots,32\}$. Its first odd outputs
are canonical and at most $47$, with their actual time shifts retained.
In particular $T(27)=41$, $T(31)=47$, and original horizon $H$ uses
canonical depth $H-1$, with
$\theta_H(m)=(2/3)\theta_{H-1}(T(m))$ and
$h_H(m)=(3/2)^{5/4}h_{H-1}(T(m))$.
A root-CDF query at noncanonical $27$ or $31$ can be zero and does not
bound that source by its own atom. The translated canonical query is required.

The minus cycle $5,7,10$ forces
$h_{3k}(5)=(9/8)^{5k/4}/5$, defeating the homogeneous supplier.
The plus-only direction of crossings also fails for the minus map.
For $5x+1$, $\kappa_5\ge(\sqrt5/2)^{1/4}>1$ removes fair-reference
decay; no divergent orbit is assumed. Moving all-odd sources and the
changing finite realizers used by the scalar barrier test certificate
uniformity, not one infinite ordinary orbit.

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/evidence/_index|The exact evidence]]
includes the complete moving masks, the three block counterexamples,
the canonical source-$2$ flux witness, the reached-state seed failure,
the original interval at horizons $22,55$, and the stated longer finite
checks. None is an all-depth estimate, independent review or Lean verification.
