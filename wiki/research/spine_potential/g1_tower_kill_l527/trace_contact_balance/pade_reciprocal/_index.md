---
name: research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal
desc: "Paid Pad\u00e9 coordinates expose a complete dual recurrence; fixed-scalar reciprocal selection reduces to a rank-four problem."
tags: []
sources: []
created: 2026-10-29T13:25:00Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal

[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/_index|evidence/]]: Re-runnable full kernels, exact reciprocal witnesses, content checks and rational shortest-vector certificates.

[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/failures|failures]]: Exact failure points of binary, compressed-determinant, dual and reciprocal repairs.

[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/finite_tests|finite_tests]]: Exact complete-kernel witnesses, prefix margins, content strata and low-grade shortest-vector certificates.

***

The target remains [[theory/g1_tower/L11749_cofinal_trace_root_separation/_index|cofinal paid separation in the complete contact lattice]].
The structural reductions below are author-recorded. They supply no cofinal
size estimate and no acquisition from an arbitrary positive integer orbit.

Use T=4^k-1, c=(T-1)/2, b=2k+21, h=c+b and the central one-flip
trace source G. K_n consists of integer pairs(Q,R) with deg Q<=n,
deg R<n and X^T dividing QG-R; every norm includes both components.
Write Delta(U,V)=det(U,V)/X^T. The clocks are
w=2^(2k+25)/a^(2k+18), with a=3 and the multiplier-five control.

## Argument and exact gaps

1. [[theory/g1_tower/L11745_one_flip_partner_defect/_index|The full covolume bound]] gives mean logarithmic height O(T),
   while [[theory/g1_tower/L11744_cheap_trace_contact_space/_index|the many-vector estimate]] gives a large cheap space of
   polynomial rank two. Neither statement excludes a root at the clock.
2. [[theory/g1_tower/L11755_pade_contact_metric_transport/_index|Full Padé coordinates]] identify K_h with an integral congruence
   lattice N_b. Under diagonal normality K_c=0, use a Z-basis U_1,U_2
   of K_(c+1) and its constant cross delta. The exact reconstruction is
   U=(F U_1+J U_2)/delta. A reduced rational module basis with unequal
   coordinate lengths bypasses normality structurally, retaining new
   unpaid metric estimates.
3. **[GAP N/G]** Establish cofinally diagonal normality and the top-parity
   and cyclic first-block inputs. [[theory/g1_tower/L11756_binary_trace_normality_counterexample/_index|Universal binary normality is false]]:
   a primitive decimation over F_256 has border nullity three. It still
   has nonzero rational diagonal determinant, so rational N is not refuted.
4. [[theory/g1_tower/L11757_complete_pencil_dual/_index|Under the structural inputs the full half-coordinate lattice]] is
   L_b=dZ^(2b)+{p g:deg p<=b-2}, d=|delta|/2, with a linear pencil
   g=H(1,X)^t and H invertible modulo d. Its dual recurrence includes
   two boundary parameters. det L_b=d^(b+1) and L_b^*=D_b/d.
5. **[GAP A]** Prove log2(covol(K_(c+1))/|delta|)=o(kT). For a
   Gauss-reduced minimal basis and t=||U_2||/||U_1||, the proved
   symbol distortion is D_t<=2(c+2)||U_1||||U_2||/|delta|.
6. **[GAP D]** Prove lambda_1(D_b^(1/t)) >=
   t^(-1/2)d^((b-1)/(2b))2^-o(kT), for the COMPLETE dual recurrence.
   This is equivalent up to2^O(k log k) to full last-minimum balance.
   [[theory/g1_tower/L11760_trace_pencil_arithmetic_estimates/_index|The exact sufficient estimates remain open]].
   The proved low-grade variant needs balance only at some c+C'(k),
   with C' tending to infinity and C'<=b, under normality and A.
   A and balance transport the full covolume estimate to a full cheap
   independent family and hence to two evaluated directions.
7. A distinct constructive route uses [[theory/g1_tower/L11758_reciprocal_contact_content/_index|integral conjugated reversal and complete-content strata]].
   Raw centring costs the minimal-pair scale. Arbitrary representative
   changes and content reduction give a projective unit-scalar class
   for primitive input classes; other inputs have a precise divisor
   stratification. **[GAP P]** Bound the ACTUAL primitive output of an
   eligible selected class, and obtain nonzero cross with a cheap seed.
8. [[theory/g1_tower/L11759_signed_reciprocal_low_grade_reduction/_index|The fixed-scalar repair has an exact low-grade reduction]]:
   M_2/(2 sqrt(2b)D_t)<=M_rec<=4M_2. Its signed spaces are copies of
   K_(c+2) with one middle K_(c+1) piece. Small rational-height scalar
   changes pay the same reduction; large-height scalars remain possible.
9. The alternative [[theory/g1_tower/L11752_weighted_anchor_separation_supplier/_index|weak-anchor supplier]] remains open at
   log2^+(g_U N(U)/M(U))=o(kT) for one cheap nonzero-evaluating anchor.
   Here N includes(Q,S,R), S=(QG-R)/X^T, M is the largest absolute
   evaluation, and g_U is the complete homogeneous evaluated content.
   [[theory/g1_tower/L11751_triple_content_confluent_quotient/_index|Its confluent quotient estimate]] remains valid independently of PC.
10. Paid separation, whichever route supplies it, enters
    [[theory/g1_tower/L10760_one_flip_paid_space/_index|the complete original-prefix consumer]] with ternary margin
    ((8-5log2(3))/3)kT-o(kT). Independent forms cannot both vanish
    on the original bank. **[GAP H1, separate]** Acquire a paid source
    from one arbitrary ordinary positive integer H1 orbit for L527.

These sufficient estimates have no proved converse from the calibrated
target or from Collatz. None has independently confirmed strictly weaker keystone
standing. The native form is distinct from a uniform floor, L9913,
cofinal b_h<a_h and R7 GAP M.

## Quantitative tests and failures

The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/finite_tests|finite full-kernel tests]] retain exact
witnesses and scope. The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/failures|failure log]] identifies which
inference fails and which repair remains possible. The full dual, projective
selection and weak-anchor estimates concern different objects. A failure
of one construction is not a refutation of the calibrated target.

Every reconstruction uses one fixed original finite source. The integer
condition pays coordinate denominators and complete coefficient content;
it does not turn a trace word or a changing finite realizer into an H1
orbit of a positive integer. Both offset signs remain in the full-prefix
checks. The multiplier-five closing coefficient is negative. The actual
control Delta(s)=9(s-7)/4096 still vanishes at s=7, M=1,Y=8; neither
rank nor the character identities exclude that root.
