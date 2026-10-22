[cut]

The maintained entry point `main.py` checks the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_matrix_transcendence|primitive-matrix
theorem's finite identities and scope controls]]. From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/evidence/main.py
```

The full run uses 16384 seed bits; `--quick` uses 4096 bits. Both compare
the per-one sum, an independently updated cylinder carry, and the
two-variable-block monomial evaluation, with exact integers. A separate
rational check retains the finite telescope's terminal term. Controls
cover a primitive matrix with reducible characteristic polynomial and
constant gaps, a singular primitive matrix, the 7B/11B family outside
every tail of L765's cone, and signed observations requiring a
positive-coordinate shift. Nonempty prefixes and the actual discarded
block prefix are restored explicitly.

Orientation, missing-constant, omitted-normalization and missing-boundary
mutations must fire. The zero-gap all-ones control has rational seed -1,
demonstrating the positive-gap boundary. There are 16 exact recurrence
indices per example; these do not prove the corresponding infinite
statements. Runtime is a few seconds to a minute, depending on the
machine. The script uses the standard library and `tools.Checker`,
writes no files and exits nonzero on failure, also under `python -O`.
It does not verify transcendence, the infinite height/coset arguments,
infinite membership, or the external arithmetic theorem.

[cut]

The exploratory `perron_witness_probe.py` checks 27 blocks at 2048 bits,
with finite anchor-score and clearance tests. It uses bare assertions and
writes `blocks.tsv` beside its source, so it must be copied to scratch
before running and must not be run with Python optimization. It is not the
maintained verification entry point and its successful run proves no
infinite membership or independence statement. Its explicit initial
vectors are also retained in L765's driver.

[cut]
