---
name: research/g0_cycles/phase_sensitive_cycle_counting/phase_pairs
desc: "Pair-specific phase separation repairs an overly large global height bound on the seven retained words, with exact exceptions to a pair-only supplier."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T23:14:49Z
---

# research/g0_cycles/phase_sensitive_cycle_counting/phase_pairs

***

The [repeated-prefix rule](run_factors.md) excludes the structured
three-block family uniformly. Its global height comparison fails on
the seven full-denominator (46,29) words: their longest shared prefixes
have lengths only 9,10,9,8,9,10,10, while B=5174657. Using B for every
pair discards their actual phase differences.

[[theory/g0_cycles/L1117_phase_pair_separation/_index|L1117]] gives
the more precise necessary condition for an integer cycle:

\[
|\rho_i-\rho_j|\ge D2^{\ell_{ij}},
\]

where \(\ell_{ij}\) is the shared prefix length of distinct rotations.
Thus one pair violating it excludes the word. The proof uses the
nonzero integer difference of two points in the same orbit, together
with the odd multiplier; it retains the full D. All seven named
(46,29) words admit such a pair, with exact certificates on the claim's
proof page. All six signed and multiplier controls are preserved.

This is a constructive repair of the finite global-height failure.
It does not yield the uniform zero-count bound of the
[whole-target argument](./_index.md).

## A failed stronger supplier and a combined route

Demanding a separating pair for every nonintegral primitive positive
word is false. The retained (8,5) words 11110100 and 10111100 have
minimum pair ratios 15/13 and 17/13. They are the only failures among
the 106 retained small-cell words; all 99 words at (13,8) pass. Each
exception has a short signed auxiliary at the fixed modulus
\(2^{N+J}\), verified from its retained coefficient vector. Hence
the two constructions detect different word structure.

A possible replacement sketch splits the cyclic words by pair
separation. A separating pair excludes its word. For the remainder,
one would construct a nonzero fixed-modulus auxiliary within its
word-height budget, using the simultaneous inequalities
\(|\rho_i-\rho_j|\ge D2^{\ell_{ij}}\). Such a construction would
exclude the remainder and supply the missing global bound. The
implication is proved, but this construction is **open**. There is no
claim that the combined obligation is strictly weaker than L526.

The first test of this split is complete: the seven full-denominator
words and the retained 106 small-cell words are covered, while the
literal controls are not. These finite domains do not prove the
uniform construction. The open task is to extract a usable restriction
from all the pair inequalities, rather than assume that independent
short-vector searches will keep succeeding.

An explicit [fixed-modulus rounding rule](fixed_modulus.md) also makes
the signed criterion complete for q>1 on the stated cells, with its
qualified uniform tail. It does not extract strictness from the
simultaneous inequalities or establish q>1. Positive coefficients
give nonvanishing but lack a proved size bound at that modulus.
[[theory/g0_cycles/L1119_nonseparation_run_obstruction/_index|An
eight-run counterexample]] refutes reducing the remaining class to
one or two odd runs. Neither result refutes the open construction
problem or supplies its uniform estimate.
