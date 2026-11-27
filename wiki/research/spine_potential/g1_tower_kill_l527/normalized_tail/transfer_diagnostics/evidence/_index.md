---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/transfer_diagnostics/evidence
desc: |
  Rebuild finite adaptive filters, projected source lattices, translated
  boundary controls and the common-content counterexample exactly.
tags: []
sources: []
created: 2026-10-26T22:12:49Z
updated: 2026-10-26T22:12:49Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/transfer_diagnostics/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/transfer_diagnostics/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/transfer_diagnostics/evidence/main.py|main.py]]: ...

***

The [entry point](main.py) checks the finite statements on
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/transfer_diagnostics/_index]].
It uses integer and rational arithmetic from Python and python-flint,
with the repository's Checker. Failed checks raise an error even under
Python optimization. There are no external files or saved discovery outputs.

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/transfer_diagnostics/evidence/main.py
```

The default and `--quick` both run the full finite domain in about five
seconds. The run checks 1710 obligations: adaptive filters at n=3,6,9,12;
full-source projected value classes at these n; one- and two-term repairs;
the n=6 translated boundary diagnostic; sign, multiplier and cyclic roots;
and the (h,N,m)=(2,9,9) common-content counterexample. Every determinant,
coefficient gcd, lattice basis, modular value and returned witness is
recomputed. All precision bounds must resolve the asserted nonzero values.

The polynomial construction, Hermite normal forms, character kernel and
LLL change of basis are checked by exact identities. A finite witness is
not an optimality certificate or an asymptotic height theorem. The evidence
does not independently review L3290 and does not certify any solution of
L527. Its mathematical controls are as scoped on the owning page.
