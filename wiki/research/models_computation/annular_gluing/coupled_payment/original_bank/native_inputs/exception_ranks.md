---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/native_inputs/exception_ranks
title: "Exception classification and failed native ranks"
desc: "Reflection identifies the two allowed integer exceptions; normalized carries, depth-size ranks and ordinary digit sparsity do not supply a clock."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Exception classification and failed native ranks

***

For the native recurrence `8y_next=9y+e`, a legal integer has residue 0 or 7
modulo 8 and its digit is forced. The positive 3x+1 dictionary is n=2y-5,
with shortcut blocks 110 and 101. For 3x-1 it is N=2y+7, with those blocks
exchanged. Native y=0,-1 are N=7,5, the 3x-1 cycle. Positive y=1,2 fail at
once. Reflection y -> -1-y exchanges digits. Thus excluding positive native
integers is equivalent to classifying all integer points of the 2-adic digit
set as exactly 0,-1. It is not a proof of that classification.

For a legal prefix put

    a_s=(8^s y_s-9^s y_0)/9^s,
    b_s=-(8^s(y_s+1)-9^s(y_0+1))/9^s.

Then their increments are respectively `e_s 8^s/9^(s+1)` and
`(1-e_s)8^s/9^(s+1)`, and `a_s+b_s=1-(8/9)^s`. These bounded discounted
increments do not buy unit time. Strict real monotonicity on a compact
interval is not a well-founded rank; rescaling the increments to constants
leaves the weighted total unpaid.

[[theory/models_computation/annular_gluing/L12842_native_exception_rank_obstruction/_index|L12842 rules out the fixed depth-plus-log-size repair]].
It uses the actual native edge 7 -> 8, which corresponds to 9 -> 7 -> 11 in
the positive odd map. The renewed depth family and its exact proof are on the
claim. This obstruction does not cover original-dependent or nonlocal banks.

Two-base sparsity also fails in its proposed ordinary-digit form. Start
`y_0=8^(2h)-1` and follow 2h one digits. The midpoint is `y_h=72^h-1`.
Its first h base-8 digits are all 7, and its first h base-9 digits are all 8.
Both low-digit counts are maximal on one actual positive integer path.
Full alphabets at individual positions alone would not refute every global
correlation; this same-path family specifically refutes small nonzero-digit
counts. Different two-base structure is not excluded.

The evidence checks both native dictionaries on all 4096 length-12 words,
the normalized carry identities on 49152 edges, the renewed depth family for
k=1..12, and the dense midpoint family for h=1..24. Those finite checks
support the displayed identities and witnesses, not an integer exclusion.
