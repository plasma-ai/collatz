---
name: theory/models_computation/fixed_source_rigidity/L11293_integral_contact_transitions
title: "L11293: integral contact transitions and the fixed-source congruence"
desc: "A unit first contact frame removes accumulated odd denominators; evaluated transfers retain one original quotient vector and its full modulus."
tags: []
sources: []
id: L11293
statement: "For a binary word let t>=1 be its first nonzero index after index zero, and assume at least 2t digits are available. Its balanced contact lattice at order t has an explicit integral basis S_t of determinant -X^(2t). Every later balanced saturated basis S_D at an odd digit Hankel order has S_D=U_D S_t with U_D integral, degree at most D-t, and determinant -kappa_D X^(2(D-t)). On one integral path q*y_(j+1)=p*y_j+(p-q)*e_j, q a power of two and p>q odd, put k_i=(p^(t+1)A_i(q/p)*y_s+(p-q)*p^t*P_i(q/p))/q^(2t) for the two initial rows. With h=D-t, T_D=p^h U_D(q/p) is integral, its rows lie in Gamma_h={z in Z^2:z dot k=0 modulo q^(2h)}, and their index in Gamma_h is |kappa_D|, an odd integer. Thus Gamma_h is their odd saturation. This algebra does not imply paid-norm contraction: at the unchanged positive physical source N=7361771, ratio 9/8 and word 01001010, the exact fully paid minima at orders 3 and 4 are 9135964160 and 778176561152; their precision-normalized ratio increases by 742127/557615."
status: proved
tier: 0
depends_on: [L11287, L11288]
created: 2026-10-29T09:50:00Z
updated: 2026-10-29T09:50:00Z
---

# L11293: integral contact transitions and the fixed-source congruence

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11293_integral_contact_transitions/_proof|_proof]]: An explicit first frame, exact transition saturation, and a full-price counterexample to orderwise contraction.

***

**Standing.** Author-recorded proof, tier 0. No independent verification,
uniform height estimate or positive-survivor exclusion is claimed.

The minima in the statement are the balanced, odd-original-image polynomial
quotient minima of L11288, not minima over unrestricted affine forms.

The [[research/models_computation/source_arithmetic_tools/rigidity/quotient_height|paid quotient sketch]]
can use one integral initial frame across all later normal orders. Intermediate
odd indices do not need to be multiplied as separate clearing costs. The
polynomial lift of the evaluated congruence lattice still needs a bound.

## How to verify

Read [_proof.md](_proof.md), including the exact source chart and the elementary
norm lower certificate for the counterexample. Run:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --contact-transitions-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|evidence]]
checks 12288 first-frame identities over all length-12 binary words and 461
complete native/control transitions. All original pullbacks, coefficient
clearing and full affine contents in the counterexample are retained.

## Roadmap

The fixed-source congruence and its exact odd saturation are held. A bound on
its useful polynomial lifts remains open. The counterexample rules out
monotonicity at every successive odd order; it does not rule out a source-paid
cumulative bound or an eventual height estimate.
