# Lot 2 independent reproduction

Run from the repository root:

```sh
python3 .fractal/main.collatz.verify_repair_regrade/harness/lot2/verify.py
```

The leg deliberately excludes the already-survived fourth-lane section.
Closed positional sums plus exhaustive residue search replace the author's
forward affine recurrence and modular inverse. Local valuation filtering and a
suffix carry sum replace the author's endpoint lift and forward carry. All
output is exact, and every family prints the input on which a false mutation
fails.
