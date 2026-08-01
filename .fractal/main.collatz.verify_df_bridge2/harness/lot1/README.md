# Lot 1 disjoint reproduction

Run from the repository root:

```sh
.fractal/main.collatz.verify_df_bridge2/tmp/venv/bin/python \
  .fractal/main.collatz.verify_df_bridge2/harness/lot1/reproduce.py \
  --qmax 10 --rmax 12
```

The author's drivers evolve carries forward and/or enumerate forward `T`
orbits.  This leg instead solves each prefix from its **terminal endpoint
congruence modulo `3^O`**, then reconstructs the seed backward through the
inverse affine branches.  Every prefix used for an overlapping subwindow is
solved afresh; no prefix-residue recurrence is shared.

Failing input: add `--delete-plus-one`.  It deletes the sign-site in (6), so
the leg must print a positive mismatch count and terminate unsuccessfully.

