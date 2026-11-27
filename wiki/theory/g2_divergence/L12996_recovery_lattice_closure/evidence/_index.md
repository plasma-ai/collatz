---
name: theory/g2_divergence/L12996_recovery_lattice_closure/evidence
title: "Exact recovery and residual tests"
desc: "Portable original-row inputs for five small carriers, complete finite recovery banks, and off-fixture integer identity checks."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T07:15:36Z
---

# Exact recovery and residual tests

[[theory/g2_divergence/L12996_recovery_lattice_closure/_index|..]]

[[theory/g2_divergence/L12996_recovery_lattice_closure/evidence/main.py|main.py]]: ...

***

The owning entry point is `main.py`. Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L12996_recovery_lattice_closure/evidence/main.py
```

Both default and `--quick` run the complete declared finite domain, in
about ten seconds. Arithmetic is exact integer and `Fraction` arithmetic.
Dependencies are Python's standard library, `tools.Checker`, and L12992's
retained complete-bank and prefix helpers. Exceptions remain active under
`python -O`; any failed leg makes the entry point return nonzero.

`assets/recovery_prefixes.json` contains mathematical inputs: one positive
source, its fixed initial original and payment, two actual return intervals,
five explicit original-row prefixes and their old comparison endpoints.
The first four prefixes are complementary faces of L12993's retained
affine comparisons. The fifth is an exact paid recovery prefix with
primitive remainder6469705075. It is retained for its arithmetic role;
its additional affine support obligations fail. No private path, search
output or stored success record is required to replay any prefix.

`util/recoveries.py` rebuilds all source states, verifies the initial return,
and checks every prefix's current and next-cut body. It constructs one
complete colored ratio superset covering cuts104,109,112,118,140,148,
then rechecks each recovery at its own cut and next grid cut, through149.
The code separately charges the full price, both leadings, outgoing
numerator support and fixed-basis coefficient support. It checks the
stated counts and both old-endpoint and two-recovery contraction tests
from the rebuilt bank. Scope and the support failures are explained in
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/recovery_lattice|the finite recovery analysis]].

`util/algebra.py` tests both lattice orientations on small primitive
colored triples, including contraction examples away from the fixed
source. It checks the common-native divisibilities, the loss bound,
the contraction restriction and the exact numerator-core formula.
These are finite checks of an independently written algebraic argument,
not an independent verification tier.

Only ignored `output/` receives regenerated logs and JSON. The finite
counts neither establish nor refute the cofinal AF supplier.
