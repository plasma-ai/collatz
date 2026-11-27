---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns
title: "Dense-pole returns and the exact speed question"
desc: "Finite49/64 returns, real-complete periodic control, two crossing families and a conditional formal H1 construction."
tags: []
sources: []
created: "2026-10-27T08:24:35Z"
updated: 2026-10-27T08:24:40Z
---

# Dense-pole returns and the exact speed question

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/evidence/_index|evidence/]]: Complete carry certificate, periodic full depths and exact finite normalization and countercontrol checks.

***

The target remains [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
This construction tests a proposed repair of formal finite-bank H2 transfer:
adding all-time multiplier growth and real completion. It is useful only
with the ordinary-realization distinction kept explicit. All claims below
are author-recorded tier0; the speed premise is open.

## Complete conditional sketch

1. Start at phi(x)=(49x+1)/64, with original integer guard n=47 mod 64.
   This is a separate phase from 17/32 and the 206 slope class; no arbitrary
   actual-source acquisition is known.
2. [[theory/g2_divergence/pole_excursions/L4620_dense_pole_closed_returns/_index|L4620 constructs a finite closed word pair for every r]],
   with initial input(11110)^r and output1^(5r). Its complete residue/core
   certificate proves closure, not occurrence or speed. Any concatenation
   with r>=60 has full input D12 at block boundaries.
3. [[theory/g2_divergence/pole_excursions/L4621_dense_normalization_crossing/_index|L4621 gives the two exact first-positive-crossing formulas]]
   for the zero normalization. Nearly all ternary denominator exponents
   remain at that crossing. The positive clearing recurrence and the
   specified closing table determine the exact gap g_r.
4. **[GAP SPEED]** Prove [[theory/g2_divergence/pole_excursions/L4624_dense_return_speed/_index|g_r<=14r/5+12 for all r>=1]]. The
   full binomial numerator, not merely its ternary unit class, is fixed.
   The finite r=1..1000 test passes and supplies no all-r proof.
5. [[theory/g2_divergence/pole_excursions/L4623_conditional_dense_h1_chain/_index|L4623 proves the complete implication from that bound]]:
   concatenate r=60,61,... to obtain formal input H2, output H1, finite
   full envelopes and both real completions. Every finite prefix has ordinary
   positive realizers; one infinite positive integer is not supplied.
6. Toward L528, actual phase acquisition and cofinal ordinary later-exit
   supply remain open. A proof of step4 would refute this particular formal
   repair, not prove or refute L528.

## Repairs already tested

Finite closure passes a complete exact certificate. A concrete expanding
19-step return defeats the guess that all returns contract. The periodic
r256 control has full output D at least 1695 everywhere and real completion,
so threshold1440 is inadequate at this formal scope; its output is still
H2, not H1. The negative numerator estimate fails to clear most of the
denominator: every r>=7 enters the positive phase with r-6 or r-7 exponents.

L4621's power-of-two and guarded-unit countercontrols show why generic
positive-shadow estimates are insufficient. [[theory/g2_divergence/pole_excursions/L4622_bounded_window_controller_obstruction/_index|L4622 rules out a universal bounded-window exponent decrement]]
even on ordinary positive finite histories. None of these tests refutes
amortized control using the full canonical binomial family. That is the
next precise missing estimate; adding a larger table alone is not a proof.
The unnecessary bound C(r)<=r/4 already fails at 65,71,111,131.

## A separate count-only control

For k=1,2,... concatenate the formal words

    input  block=(11110)^(2k) (10)^(5k),
    output block=(11110)^(2k) 1^(10k).

Each has length 20k; input/output weights are13k and 18k. Every input block
prefix has multiplier at least one, and 3^13>2^20. Both complete reciprocal
series converge by decay exponential in k squared. Input runs have length
at most four, hence full D<=12. The kth displayed output burst starts at
b_k=10k^2 and has length 10k. From its end the next burst has score
K_k=10k+10. In its preceding burst, with i ones remaining,

    D>=max(3i,K_k-2i)>=3*K_k/5=6(k+1),

and the gap has at least K_k. Since burst lengths are O(k) and locations
are quadratic, every full D is finite and D tends to infinity. This is a
real-complete formal H2/H1 pair even though each displayed output burst
coincides with an input portion of density one half. No rational affine
relation is asserted for this pair, so it refutes only a count/burst-price
argument. The affine return in the main sketch is extra structure.

## Controls and scope

The unchanged dense-pole identities have explicit nonzero residuals for
3x-1 and 5x+1 in L4620. Modular-continuity obstructions such as L4622 have
cousins and prove no Collatz exclusion. Every finite ordinary realization
keeps its original n,m fixed and all divisions literal. Changing the word
or its terminal lift generally changes n; a formal infinite tape supplies
no positive ordinary source. The conditional ordinary return price is
37*kappa(n)/48 on the actual guard, but neither acquisition nor output H2
is established by it.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/dense_returns/evidence/_index|owned exact evidence]] includes
the compact complete carry certificate, the periodic word pair, exact
normalization and all stated countercontrols. It does not consume scratch
outputs or cached success records.
