---
name: theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence
desc: |
  Exact checks for the endpoint count in fourfold bands: the constants
  and exponents in ball arithmetic, the clock window, the local counts 6
  and 15, the schedule facts and identities on true paths with and
  without exceptional edges, pinned endpoint counts, the table of a fixed
  schedule, the energies of the four pieces, an admissible tolerance, and
  controls, among them the failure of the energy bound at X = 2^48.
tags: []
sources: []
created: 2026-11-29T23:41:52Z
updated: 2026-11-30T01:34:45Z
---

# theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|..]]

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/_index|verify/]]: Independent verification records for L13503: refutation_review/ holds
the fresh-context refutation-charge whole-claim review of the claim as
frozen on 2026-11-30 (verdict refutation-failed; grade pass, tier 1
asserted as a theorem conditional on a published Subspace theorem), the
record L13503's tier 1 cites.

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/main.py

The full run takes about three seconds; `--quick` takes under a second
and uses shorter ranges. Exit status 0 means every check passed.

Integer and fraction arithmetic is exact. Logarithms enter only in ball
arithmetic, where a comparison counts only when it holds for every real
number in the balls.

**What the checks can and cannot show.** [The claim](../_index.md) is
asymptotic and its threshold is not effective, so no finite computation
tests it. The first control below shows that one step of
[the proof](../_proof.md) is false at an explicit size. The checks
confirm the identities, the local counts, the constants and that the
objects counted are the ones the statement names.

**What is checked.** Section and lemma numbers are those of the proof
page.

1. The constants of section 1 and the exponents `eta_s` and `eta_l` of
   section 9, both below 0.4974; the limit of `r / k`; and the size
   conditions of Lemma 8.2.
2. The clock window of section 12: the exponent crosses `1/2` between
   the clocks 0.6927 and 0.6928, and the pieces stop fitting between
   0.708 and 0.709.
3. The counts 6 and 15 of Lemma 8.3.
4. Every clean path in the one band `[X/4, X)` for `X = 2^14`, `2^16`,
   ..., `2^24`: the facts of Lemma 3.1, the identity of Lemma 2.1 and
   the least residue of Lemma 2.2. The numbers of distinct endpoints,
   33, 45, 82, 247, 296 and 801, are pinned and are below `X^0.499`.
5. Paths with exceptional edges in the bands `[2048, 8192)` and
   `[16384, 65536)` at `X = 2^16`: the same identity across exits, the
   rise bound of Lemma 8.1 and the exact form of display (8.2). The
   endpoints with at most 0, 1 and 2 exceptional edges number 47, 106
   and 250, and one pinned path with two exceptional edges rises above
   X.
6. A table for one fixed schedule at `X = 2^24`, `2^28`, `2^32`: the
   label strings that the schedule allows, the odd least residues in
   the target interval, and the endpoints that survive a backward
   replay with every test of the statement: 8748, 278, 22; then 52488,
   982, 69; then 314928, 3582, 186.
7. The four pieces at `X = 2^100` on that schedule, in a model that pairs
   each position of advance 1 with the next (the proof's own `p` is 0 on
   a piece of 6 positions): the integer energy
   of each piece equals `6^(r-2p) 15^p`, the energy of the bins is at
   most that, and the inequality of Lemma 8.4 holds for the largest
   fourfold count in a bin.
8. The pair `(m, eps) = (40000, 10^-9)` is admissible: both left sides
   of display (9.1) are below 0.499.
9. The constant of clause (c).
10. Controls, each of which must fail the conclusion it is named for:
    the energy bound of Lemma 8.3 at `X = 2^48`, where three true paths
    give equal bin sums with integer sums 84 and 83, and the bin energy
    is 156 against 90 in a model that pairs position 8 with position 9
    (the proof's own `p` is 0 on a piece of 3 positions); the short
    clock at `X = 2^16`, with 352
    endpoints, above `X^0.499`; the pair `(40000, 2.5 * 10^-9)`, which
    display (9.1) rejects; a pair of positions with all four states,
    which has 36 quadruples and not 15; and the tolls 1, 2, 4 of a
    wider band, whose sums collide modulo 3.

**Limits.** The program tests no statement at large X and does not
touch the published theorem of section 7. Lemma 3.2, Lemma 4.2 and
Lemma 7.1 have no finite check here. The pinned counts are what this
program computes; they are not taken from a source.
