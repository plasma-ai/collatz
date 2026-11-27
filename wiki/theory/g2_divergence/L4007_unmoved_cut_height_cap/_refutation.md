---
name: theory/g2_divergence/L4007_unmoved_cut_height_cap/_refutation
title: A fixed-word height cap fails when backward cut movement is omitted — refutation
desc: |
  Complete author-recorded refutation of L4007, with its precise scope.
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# A fixed-word height cap fails when backward cut movement is omitted — refutation

***

**Verification record.** Author-recorded refutation; no independent review.
The finite checks and their limitations are specified in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|evidence contract]].

Paths beginning with `evidence/` are relative to the shared evidence home
linked above.

Use the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/coordinates|shortcut, depth, fixed-seed and height conventions]].

At complete P5 block cuts, the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/content_arithmetic/preperiod_content|preperiod-content calculation]] proves that stripping a
matching backward periodic suffix of odd count h multiplies the raw pair by
3^h. At the resulting canonical cut t*, the remaining power of three is
3^epsilon, where epsilon=0 if the prefix is empty and epsilon=2 otherwise.
The period is rotated, and its numerical gcd g and multiplier difference A
are preserved. The **primitive pair** is preserved.

The one-period cutoff precision s=t+L is not preserved. If ell=t-t*, then

    S1(t,s)=S1(t*,t*+L)+ell.

Consequently the correct bound is

    S <= K_w-log2 Y_t* + ell + v2(z_s-z_t),
    K_w=L-log2(A/g)+2log2 3.                        (3.1)

Omitting ell would give an invalid uniform cap. In particular the
14.31-bit cap in the statement is false. There is
still a useful finite-bank statement: at the canonical cut, full primitive
surplus differs from raw periodic surplus by at most the bank's bounded
log2 g plus 2log2 3. A finite bank adds a bounded numerical-content gain;
backward and forward periodic contact must both remain in the score.

An exact positive-integer counterexample to the omitted term is

    z_0=12846316120425052,
    w=23223233, L=28,
    tape begins ww and first mismatches w^infinity at time 56.

At t=28 the primitive pair is (8674795,13969804), of height 22644599.
The endpoint difference is 2000585294563721859, which is odd. Thus the
forward precision bonus is zero, whereas

    S=56-log2(22644599)=31.567336344... .

The canonical cut is zero and ell=28. The complete gcd is 371*3^20.
The form is nonzero and is evaluated at this exact seed; this is not a
formal or varying-seed assertion. `evidence/util/attack_checks.py` replays it literally.
It refutes the cap, not L528.
