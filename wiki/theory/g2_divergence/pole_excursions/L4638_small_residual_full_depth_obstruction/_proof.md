---
name: theory/g2_divergence/pole_excursions/L4638_small_residual_full_depth_obstruction/_proof
title: "A small cleared residual need not give a bounded full-depth exit: proof"
desc: "Exact argument, integrality, controls and scope."
tags: []
sources: []
created: "2026-10-27T14:00:00Z"
updated: 2026-10-27T14:11:41Z
---

# A small cleared residual need not give a bounded full-depth exit: proof

***

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/reset_returns/notation|the exact words, original acquisition and 341 completion proof]] and L4636.

A uniform actual cofactor-depth bound at the cleared state is false on this original family.
Use the paid padding p=96, and after Wz append

    input  V U^q 11111,
    output 1^13 1^(11q) [the guarded continuation],       q>=0.

At the (7,-17) state after V, the input shadows the negative -17 cycle.
After q U blocks its slope is 3^(7+4q)/206. The terminal input 11111
agrees with -17 for four bits and disagrees on the fifth, so

    v2(x+17)=4,       d_y=3

at that last phase. Hence the output cofactor immediately after the
47-zero block has EXACT odd depth

    d(u)=13+11q+3=16+11q.

For the whole original input word, the 341 completion construction
in the exact notation supplies arbitrarily large ordinary n with n=6 mod103 and
full terminal input D=0. Original m is fixed by A. Every displayed source
prefix is paid. Exact finite-word envelopes give

    D_n(G)=3,        D_n(at the cleared J=0 state)=3,
    D_m(at that state)>=48+33q,
    D_m(at the zero-head beginning)>=max(0,33q-46).

For the all-q input-depth assertion, the fixed word from G through V
has length175. Each later U has maximum odd run four and begins at
offset175+11i, contributing at most12-2*(175+11i); the terminal five
ones contribute15-2*(175+11q). These are negative. At the cleared
state the same suffix starts with V: its largest contribution is three
from the odd run at offset3, and later U or terminal runs begin at
offset13 or later and contribute negatively. This proves the envelope
values for every q, rather than extrapolating the finite tests.

The owned modular replay checks q=0,1,2,4,8,16,32,64, including the
original acquisition's full denominator 2^37, the complete input word,
the original 103 residue, and EXACT cofactor depth. It never materializes
the huge powers of two in the input completion. The general shadow and
completion arguments prove the family.

At the cleared state the exact original price is
K_m=gamma*K_n+199*gamma/P_n. Through the paid word, P_n>=1 and
K_n<=n+1+L. Again choose M>3L+30, so n>2^L and
gamma*(n+1+L+199)<(n+1)/10. The output takes only odd steps during
the displayed subsequent burst, so its original K remains at this cap.

This family retains the complete original unit, small nonzero C=-7,
J=0, bounded pole -200, uniform full input depth and original payment.
It refutes a uniform full-depth exit at that reset on all such finite
histories. It does not refute a later-exit theorem on a hypothetical
divergent source, and does not establish convergence of every companion.

The exact source construction retains the original odd-prime guard and every power-of-two division. Its words and all-parameter shadow identity use the plus-three -17 cycle. Under either cousin the unchanged Wz or U identity fails; the evidence records the Wz residuals and the argument assumes neither cousin exclusion nor companion convergence.
