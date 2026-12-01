---
name: theory/spine_potential/L13532_block_energy_half_floor/evidence
desc: |
  Exact checks for the claim on the energy of blocks: the polynomial
  E_16 by two methods and its retained coefficients, clause (a) at
  small sizes in rationals, the offsets of trimmed words, the exact bin
  of the fourth chunk in a small case, the inequalities of the two rows
  in ball arithmetic, and the clock in fractions. Clause (b) is
  asymptotic and cannot be tested.
tags: []
sources: []
created: 2026-12-01T20:02:03Z
updated: 2026-12-01T20:02:03Z
---

# theory/spine_potential/L13532_block_energy_half_floor/evidence

[[theory/spine_potential/L13532_block_energy_half_floor/_index|..]]

[[theory/spine_potential/L13532_block_energy_half_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13532_block_energy_half_floor/evidence/main.py

Exit status 0 means every check passed. The polynomial, the clock and
the small cases are exact, in integers and fractions; the logarithms
of the rows are in ball arithmetic at 300 bits. With a C compiler the
run also compiles `util/energy.c` and writes its output to the ignored
folder `output/`. The run takes a few seconds.

## What is kept here

- [`util/energy.c`](util/energy.c): a program that counts, for each
  sum j modulo `2^b`, the pairs of residues of that sum by their total
  number of odd letters, and adds the squares of these polynomials. Its
  output for `b = 16` is the retained file.
- [`assets/energy_16.txt`](assets/energy_16.txt): the 65 coefficients
  of `E_16`, one line `<k> <coefficient>` for each power k of z, after
  a first line `b 16`.

## What the checker does

1. **The polynomial `E_16`.** It is computed again from the
   definition by a second method: for each pair of counts, the cyclic
   convolution of the two indicator functions by a floating-point
   transform, rounded to integers, with the largest distance to an
   integer checked; then sums of products in integers. The result
   equals the retained coefficients, which sum to `2^48`. The C program
   gives the same file.
2. **Small cases.** `E_1 = 1 + 6 z^2 + z^4`; at 6 letters the second
   method agrees with the literal sum over the quadruples.
3. **Clause (a).** `E_(b+c)(z) <= E_b(z) E_c(z)` for all `b + c <= 12`
   at five rational z; and the block form on 400 pseudo-random choices
   of weights on 3 positions followed by a block of 3.
4. **Lemma 2.1** on every word of at most 12 letters.
5. **The fourth chunk**, in a small case: exact bins in relation
   modulo M give residues in relation.
6. **The two rows**: the inequalities (3.1) and (4.1) of the proof,
   with `4 (B - F) = 0.99972062368...` and `0.99969560672...`; and the
   saving per letter at `z = 1.48`, `0.24992...` on blocks of 16
   against `0.24949...` on single letters.
7. **The clock** of section 6, in fractions: `V_34 < 0.499997826`,
   `C_34 < 15.880346082`, the early test, and the rounding constants.
8. **The numbers of the remark** on the ceiling of the calculation.

**What the run cannot show.** Clause (b) holds from a size that is not
effective, and its separation step has no content at computable sizes.
The run checks the finite inequalities of the proof and the polynomial
that they use, not the bound.
