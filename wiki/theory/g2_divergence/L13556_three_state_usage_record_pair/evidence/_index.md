---
name: theory/g2_divergence/L13556_three_state_usage_record_pair/evidence
desc: |
  Exact check of the record pair of L13556 on the integers
  themselves: the construction and the two numerals of 25,642,603
  digits; the 84 steps from x to x' and the record; for each of the
  729 tables on three states, the two states between which the block
  of six ones is moved; and, separately, the six edge counts and the
  last state on both complete numerals.
tags: []
sources: []
created: 2026-12-03T08:23:17Z
updated: 2026-12-03T09:25:53Z
---

# theory/g2_divergence/L13556_three_state_usage_record_pair/evidence

[[theory/g2_divergence/L13556_three_state_usage_record_pair/_index|..]]

[[theory/g2_divergence/L13556_three_state_usage_record_pair/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13556_three_state_usage_record_pair/evidence/main.py

The run takes about a minute and a half; `--quick` omits check 4 and
takes about a quarter of a minute. Exit status 0 means every check
passed. All arithmetic is exact. The program was written from the
formulas of the claim and shares no code with the programs of the
text that found the pair.

**What is checked.**

1. The construction: `0 < J < L`, `0 <= m < 2^n`, `0 < S < 2^h`; the
   printed values of R and of `C = R 2^h - D S`, with `0 < R < D` and
   `R = J 2^n - L m - 63 A`; `B (x' + 1) - A (x + 1) = C`; `x + 1`
   and `x' + 1` are odd; and the two numerals are `[P] M 111111 [S]`
   and `[P] 111111 M [S]`, each of 25,642,603 digits.
2. The orbit: 84 steps of the map on the integer x end at `x'`, with
   53 odd terms and the printed parity word, and `x'` is greater than
   each of the 84 earlier terms. Every final part of the word, of
   length j with k odd letters, has `3^k/2^j >= 3^53/2^84 > 1`.
3. For each of the 729 tables on the states 0, 1, 2, started in state
   0: the state after `[P]` and the state after `[P] M` lie on one
   cycle of the digit-1 map, and six ones bring each back to itself.
   The cycle lengths 1, 2, 3 occur for 465, 210 and 54 tables.
4. For each of the 729 tables: the runs on the complete numerals of
   `x + 1` and of `x' + 1` take each of the six edges equally often
   and end in the same state, and the counts add up to the number of
   digits. This check uses neither the split of the numerals nor
   check 3.
5. The two smaller pairs that the card gives beside the claim:
   `18180086 -> 23009174` in 6 steps and `29479926 -> 33164918` in 3
   steps are strict records with `x + 1` odd and numerals of 25
   digits; the tables with two and with three states that read the
   two numerals alike number 16 and 565 for the first pair, 11 and
   407 for the second; and the second pair has the same windows of
   each width up to 4, and not of width 5.

**What is not checked.** Nothing is left to the proof page except
Lemma 3.1 and the remark that every automaton with at most three
states is one of the 729 tables after renaming; check 4 confirms the
lemma's conclusion on the tables directly.
