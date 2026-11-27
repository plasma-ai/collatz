---
name: research/g0_cycles/coupled_height_excursions/height_strip
desc: "Full-height target transport and ordinary boundary pairs, with exact order and sign-twin obstructions."
tags: []
sources: []
created: 2026-10-26T22:36:06Z
updated: 2026-10-27T03:11:31Z
---

# research/g0_cycles/coupled_height_excursions/height_strip

[[research/g0_cycles/coupled_height_excursions/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/boundary_orientation|boundary_orientation]]: A nonvacuous ordinary boundary pair and its exact missing antiperiodic-conductor closure.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/_index|carry_selection/]]: Full signed cyclic carries preserve the target problem; nonnegative carries, source-flow rounding and separate-prime choices have exact limited obstructions.

[[research/g0_cycles/coupled_height_excursions/height_strip/evidence/_index|evidence/]]: Exact strip witnesses, sign-twin refutations, rational controls and a bounded ordinary boundary-pair test.

[[research/g0_cycles/coupled_height_excursions/height_strip/maximum_selector|maximum_selector]]: The maximum source choice exposes an exact divisibility gap; crossing, boundary and interior repairs have distinct tested scopes.

[[research/g0_cycles/coupled_height_excursions/height_strip/sign_twins|sign_twins]]: Legal sign components, exact conductor congruences and the limits of twin and scalar-preserving descent.

***

## The route and its standing

The target remains the literal positive integer half-cell selector.
[[theory/g0_cycles/L2111_half_cell_target_equivalence/_index|L2111]]
consumes any occupied half cell, including its primitive-period and
target-one conclusions. The construction here covers an arbitrary
source height profile directly, without a decomposition into unit
excursions or the A/B return grammar.

1. **Proved.** Normalize one primitive ordinary source to its periodic
   S and antiperiodic U coordinates. Both coordinates belong to the
   same orbit; neither can be replaced by rational congruence data.
2. **Proved consumer, L2123.** Choose integral heights q_i in [0,H_i],
   close q_t=q_0 and retain positive exponents
   v_i=alpha_i+q_(i+1)-q_i. The exact target test is
   D dividing the forcing-weighted numerator sum. Every integral
   target lies strictly inside the ordinary S strip.
3. **Proved.** The finite strip graph contains a two-cycle supplied by
   the original source. A fixed point supplies the required target.
4. **Open supplier.** Prove that this particular ordinary unit source
   forces a fixed point, or exclude its two-cycle using the full
   complementary boundary paths. General return order is false
   (L2124). Local order holds at unit forcing when alpha>=H.
5. **Open stronger repair, L2126.** Two ordinary unit boundary paths
   with twisted height and closed S cannot reverse their normalized
   order. This would exclude the original nonconstant even-even
   source directly; it is not yet a theorem or a classified keystone.
6. **Proved conditional conclusion.** If step 4 supplies a target,
   L2111 gives primitive period at most t, changed source values and
   exclusion of 1. The separate constant-height and odd-gcd coverage
   obligations remain outside this construction.

The strip supplier is sufficient for the original selector. The
converse is unproved: an occupied half cell need not yet have a
proved lift into the particular source strip. The orientation route
would exclude the scoped source directly, but its converse and its
strength relative to whole exclusion remain unclassified.

## Successful first tests and their exact limits

The forcing-47 primitive source

```text
(1,1,1,1,2,1,2,1,3,2,1,2,5,1,1,3)
```

has (t,a)=(8,14). At cut 4 the data are

```text
alpha = (2,1,2,1,3,2,1,2)
H = (0,3,3,2,4,2,1,1)
S = (690,541,1023,873,1427,635,535,873)
q = (0,0,1,0,1,0,0,0,0)
v = (2,2,1,2,2,2,1,2)
y = (143,119,101,175,143,119,101,175).
```

This is an ordinary strip target of primitive period 4. At this cut
there are 312 distinct admissible strip words and seven integral
targets. Across all cuts the strip covers all 20 integral half words.
The zero-cut sign-twin halves give no target, so the strip operation
goes beyond that tested ansatz. This example does not supply an
ordinary unit source and proves no universal selector.

The successful padded family of L1077 also lies inside the strip.
For arbitrary positive padding B, u>=1 and z>=2, its halves and
target are

$$P=(u,4,1,z,B,7),\quad Q=(u+1,3,1,z,B,1),$$

$$v=(u,3,3,z-1,B,4).$$

The normalized alpha is (u,4,1,z,B,4), and H starts (3,4,3,3)
and is 3 through the padding and final phase. The target-prefix
minus alpha-prefix differences are (0,0,-1,1,0,...) with final 0.
Exactly q_0=1 or 2 puts these prefixes in the strip. This verifies
the full symbolic family; L1077 supplies its separate conditional
target-integrality argument. It does not validate the different
padding obstructed by L1078.

For the rational (10,16) control of L1079, source cut 7 and target
rotation 2 admit q=(1,1,0,0,1,1,0,0,0,0,1); the target starts at
294967/6487. The supplied (23,37) target has no strip lift at any
joint source and target rotation. This rejects completeness for
arbitrary rational controls, while leaving the ordinary unit-source
supplier open. The [evidence](evidence/_index.md) checks both facts.

## Controls and integrality

The forcing-59 source of L1075 has a strip two-cycle but no fixed
point. Its normalized unit S=(12,19,15) is integral, whereas the
unit-source U is not. Scaling it by 59 gives ordinary S and U for
a different forcing. The graph at that forcing has two-cycles
(347,361) and (353,355). The coefficient 1 in the local order bound
is the exact premise lost by this control.

The L1081 counterfeit word (1,2,2,2,4,1,1,1,1,1) has ordinary
S=(163,249,189,143,108), but nonordinary U with denominator 499.
Its unit strip graph is acyclic. The local (329,41) pair and the
other inverse-congruence controls remain in the
[original diagnostics](../diagnostics.md); neither alone supplies
full source closure.

The named 3x-1 cycles through 5 and 17, negative 3x+1 cycles, and
5x+1 cycles through 13 and 17 all have coprime primitive totals.
They fail the primitive even-even antecedent here. This is a
coverage limitation, not a demonstration of nonvacuous selectivity.
The local order argument also extends to multiplier 5 at unit
forcing; it is not by itself a Collatz exclusion proof.

## Exact failure and next test

L2124 removes complete-return order, reset-cut order and initial
complementarity as possible suppliers. The replacement keeps
R_i+T_i=S_i and valuations {0,H_i} at **every** phase. The finite
matching test for L2126 has a nonvacuous example with ordinary
minimum 31 but leaves the sign inequality unproved. The
[boundary analysis](boundary_orientation.md) states the exact
conductor defect and why net contraction alone cannot close it.

The parallel [sign-twin analysis](sign_twins.md) retains its exact
reconstruction and congruence formulas, along with the proper-flip
descent failure L2125. Neither the failure of those operations nor
the finite-cell minimum argument makes the tested operations
exhaustive. The open strip supplier is a distinct continuation.

[[theory/g0_cycles/L2127_boundary_residue_window/_index|L2127]]
gives the exact residue window for ordinary boundary pairs and
finite continuation ranks at nonzero closing defect. An actual
source has zero defect, outside those finite-rank arguments.
Disjoint ordinary boundary paths also refute an overlap-only
reduction. The [boundary analysis](boundary_orientation.md) keeps
that exceptional case explicit.

The [maximum-selector analysis](maximum_selector.md) gives a
positive closed half word and the exact forcing error whose
divisibility remains open (L2128). Its tested repairs distinguish
crossing subsets, all boundary heights, and the full interior strip.
The boundary-only general-forcing supplier is refuted by L2129;
the forcing-47 interior target repairs that exact example.

The [full signed-carry analysis](carry_selection/_index.md) keeps
the maximum-path reference without requiring the target to remain
below it. L2130 gives the complete cyclic identity, and L2131
exhibits an occupied ordinary changed-forcing strip whose unique
target needs negative carries. L2132 refutes separate-prime gluing
under an ordinary-S relaxation, while L2133 proves that the source
flow is an extreme fractional point in its own return component.
These results remove specific correction shortcuts. The full
ordinary unit-source supplier and the zero-defect orientation
alternative remain open.
