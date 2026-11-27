---
name: theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/evidence
desc: "Exact complete near-cell remainder, uniform-tail constants, recursive commutator identities, rational coverage control and literal integer shadows."
tags: []
sources: []
created: 2026-10-26T11:21:50Z
updated: 2026-10-26T13:30:42Z
---

# theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/evidence

[[theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/_index|..]]

[[theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/evidence/main.py|main.py]]: ...

***

Run the owner's `main.py` from the repository root with
`uv run --no-sync python -O wiki/theory/g0_cycles/L2906_unequal_seed_regrouping_nonintegrality/evidence/main.py`.
The full deterministic run takes seconds and writes no output files. It uses
only exact integers, fractions and the repository Checker; there is no quick
mode. Required inputs are the formulas and finite words in the program and
the literal [split witnesses](assets/split_witnesses.json).

The theorem-critical leg covers 2<=m<40, every 0<=n<21m with
0<2*(2^(17m+16n)-3^(12m+10n))<2^(17m+16n), and every positive
representation m=mu+nu, n=r*mu+s*nu with r<s. All 250 cells and
11766 representations satisfy the fifth-power bound in the proof. The
minimum difference of binary lengths in that comparison is 139 bits.
The exact base and ratio comparisons certify the remaining analytic tail;
they do not prove L328.

Separate finite diagnostics check each pair-operation multiplier and both
centerings; the 912-step rational word AB^12 AB^14 AB^16 has integer half
differences but a 721-bit light denominator. Its positive ordinary finite
shadow realizes all three run lengths and fails closure. Nine trivial,
negative, 3x-1 and 5x+1 cycles satisfy the general fixed-point and cut
identities. These controls are accepted, not misclassified as exclusions.

The two fixed-pair certificates in the linked research argument are checked
exactly, including the nonunit core introduced by the FFGFGG defect. A complete
inverse parser checks that defect against the four concatenations, every cyclic
cut and all final power decompositions. These tests distinguish failure of the
original grammar from the arithmetic repair for each displayed word.

An exploratory leg tests every primitive cyclic three-A word with 41, 42 or
43 B letters, up to cyclic rotation. It computes all nonzero phase-difference
cores and finds a pair satisfying the fixed-seed certificate for each of the
946 words. This finite calibration is separate from the theorem-critical
remainder; it gives no uniform word-selection theorem.

The exact-three certificate is checked on F_4,F_44, where the original
condition fails, together with its exact monotonicity constants.
The separate initial-cell certificate is tested on P=B^7,Q=B^7 A: the original
certificate fails, whereas the exact initial exclusion and the later uniform
tail pass. The retained irregular-word sample has 65 distinct primitive cyclic
words, with A counts through 64 and the smallest positive B count for each A
count. Every recorded actual split passes the original certificate. The replay
checks the witnesses directly; no assertion that they are optimal is needed.
