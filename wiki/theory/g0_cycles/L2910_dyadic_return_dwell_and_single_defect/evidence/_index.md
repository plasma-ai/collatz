---
name: theory/g0_cycles/L2910_dyadic_return_dwell_and_single_defect/evidence
desc: "Exact low-height strip counts, infinite-tail constants, long ordinary paths, the complete one-R word remainder, and a literal obstruction to forgetting Q/R decorations."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T15:46:51Z
---

# theory/g0_cycles/L2910_dyadic_return_dwell_and_single_defect/evidence

[[theory/g0_cycles/L2910_dyadic_return_dwell_and_single_defect/_index|..]]

[[theory/g0_cycles/L2910_dyadic_return_dwell_and_single_defect/evidence/main.py|main.py]]: ...

***

The checker uses exact integers and fractions. It computes the complete
small hole graphs for H=0,...,5; the complete wider rational-strip
language for each H=6,...,127; the two integer comparisons proving the
infinite threshold; and strip counts at H=128,256,512,1024. It constructs
ordinary P/Q paths of 20,100,200 returns at H=128,512,1024, checking
every physical exponent and interval.

The proof reduces every possible one-R cycle to n<=83 P/Q letters.
For each n the checker derives the allowed prefix language at the
smallest permitted height, appends either final letter, and checks
every positive full conductor with K<256. The language has 7031 words
and 5910 positive conductors; all their fixed points are nonintegral.
This is a complete finite remainder after a uniform
reduction, not an extrapolation from bounded heights or words.

The literal Q/R paths at H=8 test the carry correction that prevents
merging decorations in the spacing step. The usual signed and
multiplier cycles are checked separately. All essential checks raise
explicit exceptions and remain active under optimized Python.

The code does not verify Rhin's source proof, does not replace the
uniform argument, and awards no independent tier.
