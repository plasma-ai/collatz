---
name: theory/g2_divergence/L13504_wide_band_endpoint_count/evidence
desc: |
  Exact checks for the endpoint count in bands of width five and eight:
  the finite certificate of the proof, E_3 below 2^285 and 2^354 on every
  phase cell at block length 120, by a recurrence over carries; the same
  count by a second recurrence and by direct enumeration on short
  records; the exponents in ball arithmetic; the three-label identity on
  true paths; a carry example; and controls.
tags: []
sources: []
created: 2026-11-30T02:06:34Z
updated: 2026-11-30T04:06:03Z
---

# theory/g2_divergence/L13504_wide_band_endpoint_count/evidence

[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|..]]

[[theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/_index|verify/]]: Independent verification records for L13504: refutation_review/ holds
the fresh-context refutation-charge whole-claim review of the claim as
frozen on 2026-11-30 (verdict refutation-failed; grade pass, tier 1
asserted as a theorem conditional on a published Subspace theorem), the
record L13504's tier 1 cites.

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/main.py

The full run takes about a minute; `--quick` takes about ten
seconds and uses reduced ranges. Exit status 0 means every check passed.

Integer and fraction arithmetic is exact. Logarithms enter only in ball
arithmetic, where a comparison counts only when it holds for every real
number in the balls.

**What the checks can and cannot show.** [The claim](../_index.md) is
asymptotic and its thresholds are not effective, so no finite
computation tests it. Item 4 is different in kind: it is the finite
computation that [the proof](../_proof.md) uses in its section 4, and
the proof is wrong if it fails. The other items confirm the definitions,
the identities and the constants.

**What is checked.** Section and lemma numbers are those of the proof
page.

1. The phase cells of section 3 at length 120: 242 cells for width five
   and 121 for width eight, the record at the left end of each cell
   equal to the record at its midpoint, every advance 1 or 2, and every
   cap 2 at width eight.
2. On every cell of every length up to 6, both widths: the carry
   recurrence of Lemma 4.1 over two pairs of labels, a second recurrence
   over four ordered labels, and a direct enumeration of the words and
   their pair sums give the same `E_0` and `E_3`.
3. The two recurrences agree on every cell at length 24, both widths.
4. **The certificate of section 4.** At length 120, `E_3 < 2^285` on
   each of the 242 cells of width five and `E_3 < 2^354` on each of the
   121 cells of width eight. The largest values are pinned with their
   cells: for width five it is
   58914920097602107964115543713264593275747015111776837750801367457801046386958563496192,
   on the cell whose left end is `u = 65536/59049`. The largest `E_0`
   have 284 and 350 bits.
5. The exponents: `2^285 < 3^180`; `d_5` below `1/2 - 0.0005`; `d_8`
   between 0.6204 and 0.6205; and the numerical comparisons used in
   sections 7, 9 and 11.
6. Lemma 2.1 with three labels on every path of 12 steps from an odd
   start below `2^13` that lies in a band of one of two band systems,
   one of each width: the
   identity on every edge, `a_i >= -1`, inequality (2.1), the facts of
   Lemma 3.1 on clean edges, the integer identity (2.2), and the least
   residue of Lemma 2.2. One path with a negative advance is pinned:
   23, 35, 53, 5 in the band `[5, 25)`.
7. The carry example at the end of section 4.
8. Controls, each of which must fail the conclusion it is named for:
   the largest fivefold `E_3` is at least `2^284`, so no smaller power
   of 2 would do; `E_0 < E_3` on the extremal cell, so equality of
   integers is not what is counted; `d_8 > 1/2`; and the clean path
   1, 1, 1, 1 in the band `[1, 5)` has a record that no phase has, which
   is why Lemma 3.2 needs its height threshold.

With `--quick`, item 2 stops at length 5, item 3 uses length 12, and
item 4 runs every eighth cell and the two extremal cells.

**Limits.** The program tests no statement at large Y and does not touch
the published theorem of section 6. Lemma 3.2, Lemma 5.1 (ii) and
Lemma 6.1 have no finite check here. The certificate is exact: it is a
count of integers, with no rounding. The pinned values are what this
program computes; they are not taken from a source.
