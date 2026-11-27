---
name: research/models_computation/odd_cycle_interpolation
title: "Odd-cycle interpolation and integer closure"
desc: "The exact nonexpansion equivalence, multiscale Newton controls, and tested repairs of the missing integer-cycle interpolation construction."
tags: []
sources: []
created: 2026-10-27T08:36:32Z
updated: 2026-10-27T08:36:32Z
---

# Odd-cycle interpolation and integer closure

[[research/models_computation/_index|..]]

[[research/models_computation/odd_cycle_interpolation/evidence/_index|evidence/]]: Deterministic rational checks of the controls, higher Newton obstructions, delay constructions, modular trajectory lifts, and cyclic algebras.

[[research/models_computation/odd_cycle_interpolation/repairs|repairs]]: Switch cancellation, higher Newton orders, growing delay dimension, residue lifts, cross-prime arithmetic, and stable-algebra relabeling at their precise scopes.

***

The target is exclusion of every nonterminal positive integer cycle of
the odd successor U(x)=(3x+1)/2^(v_2(3x+1)). The proposed construction
assigns each complete cycle a polynomial over Z_3 agreeing with U on
its original labels. Every 3-adic residue scale matters: checking only
one residue level, or fitting rational coefficients, is insufficient.

The central deduction is
[[theory/models_computation/L5920_odd_cycle_nonexpansion_rigidity/_index|L5920's elementary four-way equivalence]]:
on a complete positive integer odd cycle, the following are equivalent:
being the singleton (1), having a Z_3-coefficient interpolant, having a
nonexpanding successor, and having pairwise distinct branch exponents.
This statement is author-recorded and does not use a local period theorem.
The universal interpolation assertion remains open and equivalent to the
target. A hypothetical nonterminal cycle would fail it; that conditional
observation is not a counterexample to the assertion.

## Sketch and the exact gap

Write the literal cyclic equations as

    2^(a_i) x_(i+1) = 3 x_i+1,   A=sum_i a_i.

1. Construct an integral Newton interpolant on every original integer
   cycle [GAP: no cyclic divisibility supplier is known here].
2. Integral coefficients imply nonexpansion [proved].
3. Closure turns nonexpansion into invariance of every pair-distance;
   a repeated exponent would multiply one difference by 3/2^a and
   contradict invariance [proved].
4. Distinct positive exponents give A>=r(r+1)/2. The product identity
   gives 3^r<2^A<=4^r, and the boundary cases leave only (1) [proved].

The real inequality uses x_i>=1, supplied by original positive integer
membership. The repeated-exponent obstruction needs only local equations
and exact closure, so it also applies to suitable rational cycles. The
missing implication must use more than that local cyclic structure.

For a shift s, put delta_i=x_(i+s)-x_i and t_i=v_3(delta_i).
The exact equations instead give the signed ledger

    sum_(a_i!=a_(i+s)) (t_i-t_(i+1))
      = #{i : a_i=a_(i+s)}.

A repeated exponent therefore requires expansion somewhere. Closure
does not by itself cancel the forbidden denominators. The
[[research/models_computation/odd_cycle_interpolation/repairs|repair analysis]] gives the switch-cancellation formula,
higher-order examples, delay constructions, genuine integer trajectory
lifts, denominator arithmetic, and cyclic-algebra tests.

## Original published-source consumer

The [[research/models_computation/integer_geometry_transfers/polynomial|local polynomial transfer analysis]]
retains the other conditional chain: Pezda's published Z_3 period list
{1,2,3,4,6,9}, followed by a finite consumer of the literal 3x+1
equations. Its source is
[[../library/pezda_1994_polynomial_cycles_local_domains/_index|Pezda's source card with partial reading scope]].
The setup and Theorem 2(ii), printed pp. 11–12, require coefficients
as well as distinct cycle labels in Z_3. The card records page-image
checking of those pages and Lemma 1(i),(iv) on p. 13; the period
theorem's proof has not been audited. No stronger source standing is
claimed here. The elementary equivalence above needs none of that
period theorem or its finite consumer.

## Exact controls

All rows refer to complete odd cycles with actual branch exponents.
The valuation lists are the leading Newton coefficients in cyclic order;
zero coefficients are marked zero rather than assigned a finite valuation.

| map and initial label | exponents | Z_3 interpolant |
| --- | --- | --- |
| 3x+1, 1 | (2) | yes |
| 3x+1, 19/5 | (1,1,3) | no; Newton valuations (0,1,-2) |
| 3x+1, 5/7 | (1,3) | yes; 16/7-X |
| 3x-1, 5 | (1,2) | yes; 12-X |
| 3x-1, 17 | (1,1,1,2,1,1,4) | no; valuations (0,1,zero,-3,-3,-4,-7) |
| 5x+1, 13 | (1,1,5) | yes |
| 5x+1, 17 | (1,3,3) | yes |

On the trajectory through 27, the original integer labels 31 and 121
have difference valuation 2, while their successors 47 and 91 have
difference valuation 0. On the rational 19/5 cycle, the pair 31/5,49/5
instead first fails at the higher scale 2 to 1. The first example lacks
cycle closure and the second lacks ordinary integer membership.

The 3x-1 two-cycle fails the positive-offset consumer. The 5x+1
three-cycles satisfy interpolation and the published period bound, but
fail the literal multiplier-3 consumer and the v_3(m)>0 premise of
the repeated-exponent argument. The 5/7 cycle fails x_i>=1. No native
control is rejected by a theorem whose hypotheses it satisfies.

## Standing and reopening

The scalar construction is open at its integer-only supplier. Reordering
nodes, increasing degree, affine changes, and coprime iterates preserve
the obstruction. Enlarging the coefficient class or state dimension can
give actual maps, but loses the scalar period exclusion. A cyclic label
algebra has automatic shift stability, yet
[[theory/models_computation/L5921_cyclic_label_algebra_not_monogenic/_index|L5921's explicit algebra lacks an integral generator]].
A smaller stable algebra can work at a prescribed allowed period; there
is no supplied selector for an integer cycle of unknown period.

The return equation is (2^A-3^r)x_0=S, where S is the explicit
affine numerator of the exponent word. Original integer closure demands
(2^A-3^r)|S, while 2^A-3^r is a unit at 3. A reopening must connect
that ordinary divisibility to a concrete coefficient-integral
representation, or give a global estimate excluding its failure. The
tested constructions provide no such connection. They do not prove a
general impossibility of using 3-adic information or nonlinear relabeling.

The exact supporting examples are regenerated by `evidence/main.py`.
Proofs and tests have author standing only. No target proof, independent
verification, or strictly weaker keystone is asserted.
