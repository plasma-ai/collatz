---
name: theory/g0_cycles/L2806_source_conditioned_word_rule/_proof
desc: "Exact control set, parity reconstruction, native cancellation and the ordinary 169 counterexample."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g0_cycles/L2806_source_conditioned_word_rule/_proof

***

Let B(e_0,...,e_(K-1)) concatenate the blocks 1*0^(e_i-1). The finite
control set C consists of (0), (1), and B applied to each of

    (2), (1,2), (1,1,1,2,1,1,4), (1,1,5), (1,3,3),
    (1,2,2), (1,1,3), (1,2,1,2,2), (1,1,3,1,3,1),
    (1,1,2,1,1,3,3,4,1,2,1,1,1,2), (1,1,2,2,1,3).

These include both signed 3x+/-1 controls, the 5x+1 controls, and the
retained native changed-forcing cycles. Fixing their tapes pointwise
fixes their periodic points for each corresponding map.

For a parity tape a of length n and k ones, compute its carry by starting
at C=0 and replacing C by 3C+2^i at a one in position i. Its unit fixed
point is C/(2^n-3^k). The literal parity and every shifted phase follow
from the inverse branches R_0(z)=2z and R_1(z)=(2z-1)/3. A finite parity
prefix determines a unique residue modulo its power of two; hence the
eventual-tape reconstruction agrees with the ordinary orbit when that
orbit is known. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

Read the exact table in
`wiki/research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/assets/source_rule.json`.
At each of the 24 cyclic windows of B(1^12,2,3,7), the rule emits the
corresponding bit of (11111000)^3. The primitive target has length eight,
five odd bits, carry 211 and determinant 2^8-3^5=13. Its odd phases are

    (211,323,491,743,1121)/13,
    exponent word (1,1,1,1,4).

All phases are distinct. The source has 15 distinct odd phases, denominator
b=2428309=13p, p=186793, and anchor 14455403/b. Native forcing b scales
every target phase to the positive odd integer p times its numerator.
Every fixed control window reads its first input bit; unlisted windows
also do so by definition. The evidence verifies each occurrence directly.

The source-conditioned inverse at these anchors is

    X_0=(14455403/(211p))*Y_0,   Y_0=211/13.

It recovers X_0=14455403/(13p), and the retained whole source word recovers
every source phase and its exact valuation. Arbitrary inverse decorations
are not admitted without those checks. The target has smaller actual odd
period; repeating its presentation three times does not alter that period.

For the ordinary counterexample, 169 reaches 1 after 33 shortcut steps.
Append the periodic tape (10)^infinity to its finite parity prefix and
apply exactly the same nine-window table. The tail remains (10)^infinity.
For the transformed length-33 prefix v, its reconstructed value is

    (2^33-C_v)/3^(number of ones in v)=4591/3.

The evidence recomputes the ordinary input trajectory, all transformed
prefix bits, the carry and the rational value; it checks every literal
prefix row. Thus this counterexample concerns a genuine positive ordinary
integer, not a symbolic or rational source substituted for one.

**Current verification.** Author-recorded exact finite checks only. The
[[research/g0_cycles/nonaffine_words/literal_returns/word_inverse/evidence/_index|evidence
entry point]] reconstructs the table properties and counterexample, and
independently enumerates the source-window assignments. No global integer
preservation or independent verification tier is asserted.
