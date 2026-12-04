---
name: theory/g2_divergence/L13566_slowly_displaced_correction_exponents/evidence
desc: |
  Exact checks of the proof of L13566: the powers of 3 modulo powers
  of 2, the two lemmas on a pair of payments for every odd residue at
  four block lengths, the walks of clauses (a) and (b) built from 2
  with exact integers through 5000 payments with every batch checked,
  and single batches of the kind used for clause (c). The clauses are
  about infinite walks and no run decides them.
tags: []
sources: []
created: 2026-12-03T20:16:44Z
updated: 2026-12-03T20:16:44Z
---

# theory/g2_divergence/L13566_slowly_displaced_correction_exponents/evidence

[[theory/g2_divergence/L13566_slowly_displaced_correction_exponents/_index|..]]

[[theory/g2_divergence/L13566_slowly_displaced_correction_exponents/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13566_slowly_displaced_correction_exponents/evidence/main.py

The run takes about 3 seconds. Exit status 0 means every check
passed. All arithmetic is exact, in integers.

**What is checked.**

1. Section 1: `v_2(3^(2^r) - 1) = r + 2` for `r <= 16`; for
   `2 <= k <= 8` and the blocks of `2^k` exponents from 0 and from
   777, the powers of 3 are the residues 1 and 3 modulo 8, once each
   modulo `2^(k+2)` and twice each modulo `2^(k+1)`.
2. Lemmas 2.1 and 2.2, for `L = 16, 32, 64, 128` (without 128 with
   `--quick`), both rules, the blocks from 0 and from 777, and every
   odd x modulo `4L`: exactly `L/2` exponents b are in a pair, each
   in one; no a is in more than two pairs; at most one pair has
   `a = b`; each pair gives an odd state and then a multiple of L.
   1,920 cases in the full run.
3. Clause (a), with `g(j) = floor(sqrt(j + 1))` and, without
   `--quick`, with g four times the bit length of j: the scaled walk
   from 2 through 5000 payments (1300 with `--quick`). Each batch
   uses each exponent of its block once, `|pi(j) - j| <= g(j)`, every
   trial is sound, and each batch has at least `L k / 16` free steps.
4. Clause (b), with `g(j) = floor(sqrt(j + 1))`: the unscaled walk
   from 2 through 5000 payments (1300 with `--quick`).
   `0 <= d_j <= g(j)`, and each batch has at least `L k / 2` free
   steps.
5. Section 6: along the first 600 payments of that walk, `3^j x`
   follows the scaled rule with the exponents `j + d_j`.
6. Clause (c): single batches of kind (S) with `L = 128, 256, 512`
   (without 512 with `--quick`), entered at the payment `L^2 - 1` of
   the native walk from 2. The numbers of trials are 1, 2 and 5; the
   scaled batch uses its block once and moves at most `4 tau`
   exponents (2, 4 and 14 moved), the unscaled batch has at most
   `2 tau` exponents that are not 0, and each has at least `tau k`
   free steps.

**Data.** The share of payments among the steps made, in the full
run:

| walk | payments | free steps | share of payments |
| --- | --- | --- | --- |
| scaled, `g = floor(sqrt(j + 1))` | 5055 | 6075 | 0.4542 |
| scaled, g four times the bit length | 5023 | 6022 | 0.4548 |
| unscaled, `g = floor(sqrt(j + 1))` | 5055 | 14589 | 0.2573 |

The native walk from 2 has the share 1/2. The share falls slowly
because a batch that begins at the payment J has at most
`sqrt(J + 1)` payments.

**What is not checked.** The limits of the three clauses, which are
statements about infinite walks.
