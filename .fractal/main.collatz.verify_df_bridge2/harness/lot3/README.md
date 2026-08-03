# Lot 3 disjoint reproduction

Run from the repository root:

```sh
.fractal/main.collatz.verify_df_bridge2/tmp/venv/bin/python \
  .fractal/main.collatz.verify_df_bridge2/harness/lot3/reproduce.py \
  --tmax 20 --lmax 18 --prefix-family-max 512
```

The author engines enumerate complete words to fixed total length and use
closed carry formulas.  This leg traverses **strict-past states as a binary
branch tree**, then grows all-one continuations by the endpoint-lift parity
rule, optimizing the open sharpness gap directly.  Its second route is an
analytic long-zero-prefix family with unbounded `delta-hat_delta`; neither is
the author's maximal-run enumeration.

Failing input: add `--overstrengthen`; it replaces the open candidate
`beta >= -delta-1` by the false stronger demand `beta >= -delta+1`, which the
attained family must reject.

