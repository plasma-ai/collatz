---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates
title: "Actual-source inverse templates"
desc: "Exact template bounds and a joint valuation-gain selector whose same-original occurrence remains open."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-31T21:28:12Z
---

# Actual-source inverse templates

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/evidence/_index|evidence/]]: Exact ordinary witnesses, selector cross-checks, complete cycle tails and recurrence-prefix maxima for L8405 and L8406.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/selector_and_recurrence|selector_and_recurrence]]: Exact positive inverse selection from actual future segments, its cofinal recurrence criterion, and ordinary counterexamples to uncoupled repairs.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/template_bounds|template_bounds]]: Proof of the finite self-template horizon and the required height and time displacement of delayed templates.

***

The target is [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528, excluding divergent positive shortcut orbits with a bounded-depth pd subsequence]].
All results here have author standing. The bounds eliminate particular
acquisition strategies; they do not settle the target.

Write $T(x)=x/2$ on even integers and $(3x+1)/2$ on odd integers,
$z_t=T^t(n)$, $A_t=\#\{j<t:z_j\text{ odd}\}$,
$P_t=3^{A_t}/2^t$, and $K_t=(z_t+1)/P_t$.
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 supplies finite positive completion $\kappa(n)=\lim K_t$]] and [[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676 supplies $P_t\to\infty$ on every divergent ordinary source]].
For $d(x)=v_2(x+1)$, let
$D_n(t)=\max_{v\ge0}(3d(z_{t+v})-2v)$.
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 identifies H2 with finite $\liminf D_n$]].

## Source-descent argument

1. If divergent H2 sources exist, choose one with least completion, and
   least positive original among ties. Such a minimum exists because
   $\kappa(m)\ge m+1$, so every completion cap contains finitely many
   ordinary sources.
2. [[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_index|L8390 gives $P_t\ge1$ at every cut of that source and the merging-ancestor comparison]].
   A literal merge $T^L(m)=z_t$ with $P_m(L)>P_t$ has
   $\kappa(m)/\kappa(n)=P_t/P_m(L)<1$ and the same divergent H2 future.
3. [GAP] Force one such ordinary merge on that fixed original. A proposed
   supplier uses a literal future segment $W[s,u)$ with $t<s<u$ as the
   inverse word at $z_t$, charging the full original $P_t$.
4. [[theory/g2_divergence/pole_excursions/L8406_delayed_template_criterion/_index|L8406 reduces this supplier exactly to a joint valuation-gain inequality]].
   With $r=v_3(z_u-z_t)$ and $j_a(u)$ the position of the $a$-th most
   recent odd input before $u$, it is enough and necessary for this
   selector to find
   $G_t(u)=\max_{1\le a\le\min(r,A_u),\ j_a(u)>t}3^a/2^{u-j_a(u)}>P_t$.
5. A successful merge contradicts Step 1. Its literal common future
   supplies H2; no independent output-exit condition is needed.

Strict completion descent is the comparison in this sketch. An inverse
truncation preserves that comparison but need not preserve $m<n$.
The unrestricted source-descent gap is target-equivalent by the minimum
argument and vacuity, not an independently established smaller keystone.
The restricted actual-template supplier has no occurrence proof.

## What the bounds change

[[theory/g2_divergence/pole_excursions/L8405_template_height_bounds/_index|L8405 rules out cofinal self-template acquisition and bounds the necessary height and displacement of a delayed donor]].
For an expanding self-template of length $L$ at $x$, its positive inverse
is $x-k2^L$ with $k\ge1$. Its gain is less than
$x^{\log_2(3/2)}$, too small at all sufficiently late cuts of a finite
completion. A different actual future phase avoids that local height bound,
but a successful late phase must have superlinear height in $z_t$ and a
growing time displacement.

The arithmetic first test is $n=31$, $t=0$, $s=3$, $u=6$:
the future word $110$ supplies $m=27$ at full ratio $8/9$.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/selector_and_recurrence|selector proof]] retains three exact cautions:
large ternary valuation alone can have gain only $3/4$ at full depth zero;
an existing strict ancestor need not have its word in the actual future;
and cofinal template representation needs an ordinary integer accumulation
point in the orbit's 2-adic closure. A single event needs no recurrence
hypothesis.

## Exact missing input

On the same least-completion divergent H2 original, prove that some
$v_3(z_u-z_t)$ coincides with a recent suffix whose gain exceeds $P_t$.
No established estimate couples these two quantities in the required way.
H2 has not been consumed in such an occurrence estimate. Freely chosen
ternary digits, a different CRT lift of the original, a bounded lag, or a
larger word catalogue does not supply it.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/rational_references/_index|rational-contact construction]] is another encoding and possible selection
mechanism for merges. For labelled histories its contact identity is an
exact inverse identity; that observation does not rule out an a priori
arithmetic way to choose contacts. It also does not classify nonmerging
finite affine companions. Their separate capped-acquisition and full-depth
exit obligations remain open.

A numerical benchmark $\sum 3^{-a}$ does not give a conditional residue
law for actual orbit segments: overlaps, repeated histories, source
selection and shallow-depth conditioning are not independent inputs.
Even a finite expected number of events would not exclude one event.
The exact witnesses and bounds, rather than that benchmark, determine
the conclusions here.

[[theory/g2_divergence/pole_excursions/L8408_paid_merge_donor_separation/_index|L8408 strengthens the merge-versus-donor separation with a paid signed-gap source whose original floors all hold through the target]].
Its complete convergent future has no delayed event at any of those targets.
[[theory/g2_divergence/pole_excursions/L8407_gap_surgery_accounting/_index|L8407 separately bounds same-endpoint gap rewrites from moving late starting cuts]],
while leaving early cuts and different-target transplants open.
[[theory/g2_divergence/pole_excursions/L8409_inverse_bank_recurrence/_index|L8409 supplies a conditional finite-bank recurrence consumer and a necessary changing-reference height]].
These inputs refine the occurrence obligation; none acquires a paid inverse
on the minimum original.

## Verification record

The proofs and exact examples are author-recorded, tier 0. No independent
review or Lean warrant is claimed. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/evidence/_index|The evidence contract]] gives positive integer replay,
an independent finite comparison of the selector with direct word
enumeration, and complete cycle-tail checks. The written arguments carry
the infinite quantifiers. All retained numerical sources converge.
