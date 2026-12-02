---
name: theory/spine_potential/L13537_guarded_count_horizon_171/evidence
desc: |
  The certificate of the guarded count at the horizon 171/100, with its
  retained tables: the exact moments of the blocks of 8, 14 and 16
  letters on their menus, the table of rates, and the clock of 10,000
  cells. The bound of the claim is asymptotic and cannot be tested.
tags: []
sources: []
created: 2026-12-02T04:43:09Z
updated: 2026-12-02T04:43:09Z
---

# theory/spine_potential/L13537_guarded_count_horizon_171/evidence

[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|..]]

[[theory/spine_potential/L13537_guarded_count_horizon_171/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13537_guarded_count_horizon_171/evidence/main.py

Exit status 0 means every check passed. The run takes about half a
minute. It works in integers, in units of `10^-12`, and rounds each
real input once, in ball arithmetic at 300 bits, in the direction that
makes the result larger. It writes its tables to `output/` and compares
them with the retained files under `assets/`.

**What is checked.**

1. **`log2 3`** lies between the two rationals that the program uses.
2. **The correlation polynomials** of the blocks of 8, 14 and 16
   letters, computed by a Fourier transform with exact rounding: equal
   to the direct count for every difference at 8 letters and for 51
   differences at 14 and 16; their sum over the differences is
   `(1 + z)^(2b)`; opposite differences give the same polynomial.
3. **Clause (b) of L13533** between the blocks of 8 and 16 letters, at
   three tilts, in exact integers.
4. **The moments on the 61 tilts** at 14 and 16 letters equal
   `assets/moment_rates_14.txt` and `assets/moment_rates_16.txt`.
5. **The table of rates** at the horizon `171/100` equals
   `assets/rates_171_100.txt` and does not increase.
6. **Three rates** are below the values that the source prints.
7. **The clock**: (2.1) and (2.2) of the proof page, and the descent
   from cell to cell.
8. **The clock**: at most 25 heads and at most
   `(611350912827/40000000000) H` odd terms in a descent; the first
   and the last threshold.
9. **The table of the clock** equals `assets/clock_171_100.txt`.
10. **The exponent** `1 - 1777/50000 = 0.96446`.

**The retained files.** `rates_171_100.txt`: the point i and the rate
at `i/2000`, in units of `10^-12`. `clock_171_100.txt`: the cell, the
numerator of its threshold over 100000, and the largest number of
heads of a descent from it. `moment_rates_14.txt` and
`moment_rates_16.txt`: the tilt, the order and the upper bound of
`F_(k,b)`, in units of `10^-12`.

**What the run cannot show.** The bound of the claim holds for large
H, with a threshold that is not effective. The run checks the finite
certificate that the proof uses.
