---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/adaptive_residue_closure
title: "Phase floors, adaptive residues and the full closing divisor"
desc: "The low-phase bound is complete; fixed floors and minimum-only adaptive selection fail, while arbitrary-word phase or commutator selection remains open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Phase floors, adaptive residues and the full closing divisor

The target is [[theory/g0_cycles/shifted_gcd/L2730_global_bound/_index|the open global shifted-gcd bound]].
Use [[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|the full cyclic normalization]]:
H=gcd(e_i-1), M=2^H-1, D=2^E-3^K>0,
d0=D/gcd(D,N_i), U_i=d0*N_i/D and G/(2q)=M/d0.
The U_i are shared positive ordinary integers of gcd one. Trial
values V_i=d*N_i/D are generally rational. Confusing these two
sequences would erase the question.

## Complete sketch and standing

1. **Proved.** [[theory/g0_cycles/shifted_gcd/L10136_phase_floor_content/_index|The phase-floor content theorem]]
   gives Y_i=(x_i+1)/(2^(a_i+1)*3^b_i)=(M/d0)*w_i,
   w_i positive integers with gcd one for every alphabet. Thus
   G/(2q)<=min Y_i. A failure has H>=2 and min Y_i>=M/(M-2).
   Call this latter domain high. The theorem covers every non-high
   word, including the H3 six-coast control (3,3,3,7,7,7). Covering
   a rational cycle means proving its bound, not denying its existence.
2. **False supplier.** High words are not excluded by the real rows
   and these size floors. For any high word, trial d=M-2 satisfies
   them. Adding the one-coast oddness and two-sided CRT floors still
   fails on the fully closed Q B^322522 control of
   [[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/fixed_floors|the compressed floor certificate]].
   Its long-coast trial value is below 2^(H+g_max), disproving the
   proposed large-height classification as well. This does not
   prohibit stronger adaptive valuation methods.
3. **Proved criterion, open supplier.**
   [[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/_proof|Outgoing-height reconstruction]]
   chooses powers of two Q_i divisible by 2^e_i with
   Q_i>3V_i+d*t_i. All least residues R_i<=V_i if and only if
   every V_i is ordinary. The theorem synchronizes adjacent
   representatives, retaining the closing row. To prove the target
   one must still force R_i>V_i somewhere for every high word and
   every trial d<M. This uniform supplier is equivalent to the target.
4. **False selection repair.** Restricting the adaptive test to a
   global minimum is insufficient. The exact primitive high word
   [[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/minimum_phase|F (1,1,1,3)^r (1,1,3)^s P]]
   has unique minimum 59013870.78<V<59013870.79. Its least residue
   is 58720256<V for every Q=2^a*3^b with 3V<Q<=9V. All-phase
   reconstruction rejects it at physical phase two. Choosing other
   phases or larger moduli remains outside this obstruction.
5. **Proved fixed-family repair, open coverage.**
   [[theory/g0_cycles/shifted_gcd/L10138_fixed_defect_closing_divisor/_index|The full affine commutator]]
   for J F^t gives (c-a)*N-b*D=a^t*L and gcd(D,N)|L.
   Fixed F,J with a<c and L nonzero therefore force an exponentially
   growing ordinary denominator. The compressed floor control has
   exact gcd one, not merely a detected nonintegral phase. Five fixed
   high words admit a cyclic factorization with |L_23|<D/M.
   **[GAP U]** Every arbitrary primitive high word still needs such a
   factorization or a sharper joint-divisor argument. No uniform
   selection theorem is proved, and no strictly weaker keystone
   relationship is certified.

## Why the failed repairs matter

The minimum-selection countermodel places a real closed value just
above an ordinary finite past and future. Its local residues agree
with the nearby ordinary value at every selected height-scale modulus.
Yet a different phase rejects it. Consequently a valid repair must
use phase interaction, greater precision, or the whole closing divisor;
minimum height by itself does not supply the missing phase.

The full commutator is one tested way to retain that interaction.
The five fixed-word tests include all rotations and repeated terminal
blocks, with exact inputs in the claim's evidence. They justify
continuing the selection question, not extrapolating a universal
cover. Allowing the blocks to vary also retains
[[theory/g0_cycles/shifted_gcd/L10134_primitive_cyclic_gcd_factors/_index|the obstruction to uniform power saving]].
An exact calculation of gcd(D,N) is a decision for one word, not
an unbounded proof.

## Controls and remaining obligations

The unit cycle, q5 word (1,1,3) attaining 3/5, q13 and q47 equality
controls, offset-five/59 clearings and changed-sign and multiplier-five
cycles remain intact. The segment 169->32->48->72->108->162->243
is permitted and unclosed; none of these arguments assigns it a
closing numerator. The high countermodels are exact literal-unit
rational cycles but nonordinary at their trial d, so neither refutes
the target. Ordinary integrality is used in the shared phase cofactors
and in synchronizing bounded integer representatives.

The symbolic zero-source and arbitrary-switching gap,
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/cyclic_sum_factors|the selected-root and full-divisor routes]],
and the separate mixed-return and crossing obligations remain open.
No exhaustion of credible continuation or general barrier to cyclic
arithmetic is established.
