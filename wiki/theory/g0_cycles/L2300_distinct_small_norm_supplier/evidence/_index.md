---
name: theory/g0_cycles/L2300_distinct_small_norm_supplier/evidence
desc: "Exact replay of two refuting words: every member passes, the two smallest distinct norms sum above six, and their unit combination still certifies."
tags: []
sources: []
created: 2026-10-27T02:21:20Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L2300_distinct_small_norm_supplier/evidence

[[theory/g0_cycles/L2300_distinct_small_norm_supplier/_index|..]]

[[theory/g0_cycles/L2300_distinct_small_norm_supplier/evidence/main.py|main.py]]: ...

***

The entry point reads the two held exponent words, reconstructs each
cycle exactly and checks every obligation stated on the refutation
page: all pairs and canonical triangles nonzero with norm at least one,
the exact list of distinct norms below 8 with their members, the
number of W3 members below 8, the sum of
the two smallest, the actual unit combination of those two members and
the coprimality of their stripped numerators. It also checks that their
norms differ by less than two and that the signed unit difference
certifies. It checks norm
conservation for every pair of W3 positions with equal exponents, and
replays W1 of L2289 to confirm that its two smallest distinct norms sum
to less than six. On W3 and W4 it also checks the stated bounded
pair-plus-triangle certificates, including canonical ordering, common
pair heights, shared support, multiplier bounds, primitive content,
both kernel equations and nonzero strict values. Specific W1/W2 close-norm
members are reconstructed, with their actual signed unit-difference
coefficient vectors. The full original families on the four integer
controls are checked for norm gaps at least two, including equality on
3x-1 through 17. It reads no cached success output and writes no
files. All checks remain active under Python optimization. `--quick`
checks W3 only. No uniform selector and no integer statement is
claimed.
