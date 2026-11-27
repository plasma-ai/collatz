---
name: theory/g0_cycles/L2654_full_window_endpoint_modulus/_proof
desc: "A window endpoint congruence uses the full target determinant, even when the carry criterion cancels forcing factors. Argument and scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2654_full_window_endpoint_modulus/_proof

***

The carry R=sum_(i=0)^(t-1)3^(t-1-i)*2^S_i does not depend on
the closing exponent k, because its prefixes S_i stop before that
letter. Composing the actual source rows therefore gives

    bR=2^N*Y-3^t*X.

The candidate cyclic start is bR/D'. It is integral exactly when
D' divides bR, equivalently E' divides R. Every rotated numerator
is odd and successive carries satisfy the exact row identity;
since D' is odd, integrality propagates around the word. Positivity
and e_i>=1 make the resulting states positive odd and the word
literal, including its closing row.

Modulo D', replace 3^t by 2^n. Both 2 and 3 are units modulo
D', so the same condition is

    X=2^(N-n)*Y mod D'.

Negative exponents here mean modular inverses. There has been no
second factor cancellation in this endpoint equation.

For an explicit failure with a lost prime power, use the 3x+5
source in the evidence's `assets/window.json`. Its word is
(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5). The window starting at
zero-indexed phase 8 has t=4, X=2461,Y=781 and N=n=8, with
target word (2,1,2,3). Then

    R=119, D'=175, E'=35, bR=595, X-Y=1680.

Both bR and X-Y are divisible by 35 but not 175. The purported
target start is 17/5, so using the reduced endpoint modulus would
falsely admit a rational target. The evidence checks every source
row and all these equalities.

Separately, if b is coprime to a target determinant and the target
closes, all its states are b times an ordinary cycle. This useful
scaling fact does not imply that a source-conditioned ordinary proof
must be uniform in b. An argument can use the full ordinary cofactor
and fail on normalized rational changed-forcing sources.
