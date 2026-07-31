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

# Mutation-witness provenance producer

```sh
.fractal/main.collatz.verify_repair_regrade/tmp/venv_py313/bin/python \
  .fractal/main.collatz.verify_repair_regrade/harness/lot2/teeth_rerun.py \
  --frozen-main .fractal/main.collatz.verify_repair_regrade/tmp/frozen_87_3/math/spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/evidence/main.py
```

Its nine output lines are the byte-source for the mutation block quoted in
`REPORT.md`.  It is intentionally a frozen-code provenance leg, not the
structurally disjoint verdict carrier (`verify.py`).
