---
name: theory/spine_potential/L13533_joint_projection_half_floor/evidence
desc: |
  Exact checks for the claim on several pieces charged by one
  projection: the moments of a block of 8 letters, clause (b) and the
  finite lemmas of the proof at small sizes, the duality of the
  budget, and the certificate with its retained tables: the rates at
  the horizon 5/3, the clock, and the two bounds at the tilt 8/5.
  Clauses (a), (c), (d) and (e) are asymptotic and cannot be tested.
tags: []
sources: []
created: 2026-12-01T21:51:45Z
updated: 2026-12-01T21:51:45Z
---

# theory/spine_potential/L13533_joint_projection_half_floor/evidence

[[theory/spine_potential/L13533_joint_projection_half_floor/_index|..]]

[[theory/spine_potential/L13533_joint_projection_half_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13533_joint_projection_half_floor/evidence/main.py

Exit status 0 means every check passed. The run takes about half a
minute. It writes the two tables it computes to the ignored folder
`output/` and compares them with the retained copies.

**How the certificate is computed.** Every real input is rounded
once, in ball arithmetic at 300 bits, to an integer number of units of
`10^-12`, in the direction that weakens the result: the values
`F_(k,8)(z)` on the menu, from the exact polynomials; `log2 z` on the
menu; `log2 3`; and the entropy at the points `i/2000`. Everything
after that is integer and rational arithmetic, with no rounding that is
not upward.

## What is kept here

- [`assets/rates_5_3.txt`](assets/rates_5_3.txt): 2001 lines
  `<i> <R>`. `R/10^12` is the certified upper bound of the rate
  `R_L(i/2000)` of the proof page at `L = 5/3`.
- [`assets/clock_5_3.txt`](assets/clock_5_3.txt): 5000 lines
  `<c> <i> <n>`, one for each cell `(1/2 + c/10^4, 1/2 + (c + 1)/10^4]`
  of `v`: the threshold `i/2000` of the cell, and the largest number n
  of heads of a descent that starts in it.

## What the checker does

1. **The moments.** The polynomials `A_(k,8)` for the ten finite
   orders, exactly: the sums of their coefficients, their values at 2,
   3 and `1/2` against the definition, and `A_(2,8) = E_8` by sums of
   two residues instead of differences. `A_(1,b) = (1 + z)^(2b)`.
2. **Clause (b)**: `A_(k,t+b)(z) <= A_(k,t)(z) A_(k,b)(z)` for
   `t + b <= 8`; the weighted form on pseudo-random weights; and the
   inequality between a cross moment and two moments that its proof
   uses, in exact rationals.
3. **Corollary 3.1** on all the words of 6 and of 9 letters, for each
   number of ones: the pairs with a given difference of offsets, their
   moments of orders 2 and 3, and `A_(k,9) <= A_(k,8) A_(k,1)`.
4. **Lemma 2.1** on pseudo-random instances with three pieces and four
   families of projections.
5. **Clause (a), its algebra only**: the identity (1.1) of the proof,
   the value of the last form, and the product over the three places,
   on pseudo-random data.
6. **The step of Lemma 4.1** on pseudo-random words.
7. **Lemma 5.1** on small pseudo-random profiles, by enumeration in
   exact rationals.
8. **The envelope routine** against its definition.
9. **The table of rates** at `L = 5/3`: it equals the retained file
   and does not increase.
10. **The clock**: (6.1), (6.2) and (6.3) of the proof page, the two
   end thresholds, and the retained table.
11. **The two bounds at the tilt `8/5`**: the losses are below
   `0.009440` and `0.069283`, so below the `9701/10^6` and
   `69494/10^6` of clause (e); the second is also below
   `L (1 - H_2(8/13)) = 0.0701617...`.
12. **Small sizes, as data**: at 15 and 18 bits, on `[0, 2^h)` and on
   `[-2^h, -1]`, the counts at every threshold and the two sums are
   below the certified bounds.

**What the run cannot show.** Clause (a) holds from a size that the
Subspace theorem does not give, and clauses (c), (d) and (e) inherit
it. The run checks the finite statements that the proofs use and the
arithmetic of the certificate. Check 12 compares the bounds with sizes
at which they are not claimed; it is no test of them.
