# Lot (c) verifier harness

All verdict-bearing arithmetic in the three verifier programs is integer or
`fractions.Fraction` arithmetic. Floating point appears only in a parenthesized
ratio display in `independent_horizon.py`; no assertion reads it. The scripts
need only a standard-library Python 3.

From the worktree root, rerun exactly:

```sh
bash .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_c/rerun_census_horizon.sh
python3 .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_c/independent_horizon.py
python3 .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_c/sufficiency_exact.py
python3 .fractal/main.collatz.g2p.verify_g2p_pool8/harness/lot_c/saturation_check.py
```

The first command is only an author-code rerun. The disjoint census leg is
`independent_horizon.py`: the author obtains `E0` with `bit_length` and locates
edges by bisection around a presumed minimizer; this leg finds `E0` by binary
integer power comparisons and certifies each filed edge directly from its two
adjacent inequalities. It also attacks table labels and equality prose with
cross-power tests. The concrete failing inputs are a high edge mutated from 646
to 645 and each filed `38.3 log2 j` table cell.

`sufficiency_exact.py` uses a closed geometric-series formula and an exact
rational upper bracket, rather than the author's 4000-term loop with an
uncertified tail. Its spike family is a mathematical countermodel to the
claimed necessity/equivalence of exponential DECAY. The count-plus-one mutation
is rejected. `saturation_check.py` checks every `j=2..100000` by an incremental
integer-power recurrence; its decreasing admissible-word profile is the
failing input for the inference from a saturated exit factor to *every* word
census.
