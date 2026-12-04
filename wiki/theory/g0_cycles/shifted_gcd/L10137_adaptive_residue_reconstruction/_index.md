---
name: theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction
title: "L10137: Adaptive residue reconstruction and failed minimum selection"
desc: "Outgoing-height dyadic floors characterize ordinary cyclic closure; explicit high rational cycles defeat fixed coast floors and minimum-only mixed moduli."
tags: []
sources: []
id: "L10137"
statement: "Let positive rational cyclic values V_i with odd denominators satisfy 2^e_i V_(i+1)=3V_i+d*t_i, with e_i>=1 and d,t_i nonnegative integers, and suppose the composed affine map has a unique fixed point. Choose powers of two Q_i divisible by 2^e_i and strictly larger than 3V_i+d*t_i. If R_i is the least nonnegative residue of V_i modulo Q_i, then all R_i<=V_i if and only if all V_i are ordinary integers. The weaker condition Q_i>V_i is insufficient, as shown by the word (1,2,2) at H=1,d=1. In the literal-unit H=2,d=1 trial recurrence there exist primitive positive rational cycles of minimum greater than one which are high in the sense of L10136 and pass every one-coast two-sided CRT floor; one has a phase V<2^(H+g_max). There also exists such a high cycle whose unique minimum V passes every mixed-modulus residue floor with Q=2^a*3^b and 3V<Q<=9V. The exact compressed words and rational certificates are retained. These are nonordinary trial cycles, not counterexamples to L2730. Uniform all-phase rejection at the outgoing precisions for every high word and odd trial d<2^H-1 prime to three remains equivalent to L2730."
status: proved
tier: 0
depends_on: ["L2731", "L10136"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:41:39Z
---

# L10137: Adaptive residue reconstruction and failed minimum selection

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/_proof|_proof]]: Proof of outgoing-height reconstruction, its exact cyclic scope and the failed naive threshold.

[[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/evidence/_index|evidence/]]: Exact adaptive reconstruction checks and two compressed complete cyclic countermodels.

[[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/fixed_floors|fixed_floors]]: A primitive compressed literal cycle passes all one-coast CRT floors, including a phase below the proposed dyadic size threshold.

[[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/minimum_phase|minimum_phase]]: A high primitive closed cycle passes every smooth-modulus floor between three and nine times its unique minimum.

***

The [reconstruction proof](_proof.md) synchronizes adjacent integer
representatives using their outgoing heights. The [fixed-floor control](fixed_floors.md)
and [minimum-phase control](minimum_phase.md) retain complete cyclic closure,
not only permitted prefixes. They refute the stated selection shortcuts.

**Dependency roles.** [[theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator/_index|The full denominator normalization]]
identifies ordinary trial closure with divisibility by the normalized denominator.
[[theory/g0_cycles/shifted_gcd/L10136_phase_floor_content/_index|The phase-floor bound]]
defines the high domain and covers its complement. Neither supplies the
unbounded all-phase rejection theorem.

**Standing.** Author-recorded, tier 0. The reconstruction theorem and explicit
countermodels are proved at their stated scope; the global shifted-gcd bound
remains open. The finite certificates are author evidence, not independent review.

**How to verify.** Read the proofs and run [the local evidence](evidence/_index.md).

## Roadmap

Forcing a strict residue/height mismatch at some phase of every candidate
ordinary high cycle is still the original closing problem. Testing only the
minimum, even with every smooth modulus in the stated height interval, cannot
replace this step. Other phase choices and larger moduli remain possible.
