---
name: theory/g0_cycles/L11659_balanced_positive_tap_exclusion/_proof
desc: "Exact argument and scope of L11659."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11659_balanced_positive_tap_exclusion/_proof

***

Let T be the largest offset. Divide each proposed row by 2^S_(j-T).
For each i the exponent difference S_(j-t_i)-S_(j-T) is a cyclic
window sum of length T-t_i, so its possible values differ by at most one.
The T term is the fixed positive constant gamma_T. If L is the sum of
the separate minimum terms, every normalized row lies in

    [L,2L-gamma_T].

This positive interval has ratio strictly less than two, hence contains at
most one power of two. Therefore H_j-S_(j-T) is a fixed integer for all j.
The target exponents H_(j+1)-H_j are exactly e_(j-T), a rotation of w.

Define Y_j by dividing the same prefix-weighted sum of source values by
2^H_j. The literal source edges show 3Y_j+d=2^(H_(j+1)-H_j)Y_(j+1).
The weights are strictly positive and sum to one. The target is cyclic
because H_(j+K)=H_j+A. Uniqueness of the rational fixed point for a given
word and forcing makes Y the corresponding rotation of X. But its rows
mix at least two distinct phases of a primitive deterministic cycle, so
every Y_j is strictly smaller than max X. A rotation attains max X,
a contradiction.

A simpler restriction on lag rules holds for every word on two consecutive
exponent values, including nonbalanced ones: neighboring length-t window
sums differ by at most one. A cyclic walk with this property cannot take
exactly two levels separated by g>=2. Neither restriction excludes such
words from hypothetical ordinary cycles. Signed coefficients or nonzero,
state-dependent carry rows lie outside the positive constant-tap statement.
