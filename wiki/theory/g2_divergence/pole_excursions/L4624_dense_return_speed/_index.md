---
name: theory/g2_divergence/pole_excursions/L4624_dense_return_speed
title: "The canonical dense-return speed bound"
desc: "The canonical dense-return speed bound."
tags: []
sources: []
id: "L4624"
statement: "For the canonical 49/64 construction and the exact retained carry policy of L4620, let N(r) be the number of output-zero normalization steps starting at (r,65*3^r-64), and C(r) the subsequent 12-step-policy plus core-return length. Is g_r=N(r)+C(r)<=14r/5+12 for every integer r>=1?"
status: "open"
depends_on: ["L4620", "L4621", "L4622"]
created: "2026-10-27T08:24:35Z"
updated: 2026-10-27T08:24:40Z
---

# The canonical dense-return speed bound

[[theory/g2_divergence/pole_excursions/_index|..]]

***

**Statement.** For the canonical 49/64 construction and the exact retained carry policy of L4620, let N(r) be the number of output-zero normalization steps starting at (r,65*3^r-64), and C(r) the subsequent 12-step-policy plus core-return length. Is g_r=N(r)+C(r)<=14r/5+12 for every integer r>=1?

**Standing.** Open problem, recorded by Plasma AI; no proof tier is assigned. No independent verification or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L4620_dense_pole_closed_returns/_index|L4620]] fixes the algorithm and retained certificate, [[theory/g2_divergence/pole_excursions/L4621_dense_normalization_crossing/_index|L4621]] gives its exact two-family reduction, and [[theory/g2_divergence/pole_excursions/L4622_bounded_window_controller_obstruction/_index|L4622]] rules out a universal bounded-window replacement. [[theory/g2_divergence/pole_excursions/L4623_conditional_dense_h1_chain/_index|L4623]] proves the conditional consequence, not this premise.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/_index|The source-descent sketch]] gives the consequence and the remaining ordinary-source gap.

## Roadmap

The all-parameter speed inequality is unproved. Exact crossing families and finite tests specify the next input; a generic positive-shadow bound is false.

## How to verify

Read the formulation below and replay [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/evidence/_index|the owned exact evidence]]. Finite tests do not imply an infinite realization or an all-parameter speed estimate.

## Exact target and finite evidence

For r>=7, L4621 reduces the question to

    H+7+G(j,p)+C(-p_f) <=14*(j+delta)/5+12,
    j positive odd,
    (c,delta)=(73,6) or (121,7),
    H=v2(c*3^(j+1)-1),
    p=((49*2^H-3c)*3^j+1)/2^(H+1).

Here G and p_f come from the exact positive clearing recurrence, and C is
the exact closing certificate, not an optimally chosen path. All parameters
are fixed by r. The six smaller r are finite cases.

The exact test for 1<=r<=1000 has max(5*g_r-14*r)=56, at r=1, below the
allowed60. A stronger candidate g_r<=5r/2 for r>=60 also passes the stated
finite range, with minimum5r-2g_r=11 at r=107. The auxiliary guess
C(r)<=r/4 fails at 65,71,111,131 and is not a premise.

The next proof must exploit the full binomial history in p. A compact
positive interval, a reduced ternary denominator, and the inherited unit
congruence alone have the countercontrols in L4621. A universal fixed-window
exponent decrement is false by L4622. Source-conditioned amortized control
on these two binomial families remains unrefuted after these first tests.
Its missing input is a bound on the complete positive clearing time plus
the specified closing policy. No larger finite census settles the question.

A proof would give the conditional formal counterexample of L4623. It would
not acquire a phase on an arbitrary fixed positive integer or solve L528.
