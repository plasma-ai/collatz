---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/fiber_lattice_repulsion_svp/evidence
desc: |
  The executed fourteen-row SVP/LLL probe record: FORMULATION.txt
  (pre-registered),
  the proved-mode driver (svp_probe.py, fpylll 0.6.4, exits 1 by design
  on falsification — verdict fields are the record), the independent
  stdlib re-verifier (verify_certificates.py), and the exhaustive 46075
  reconciliation driver (reconcile_46075.py); outputs under output/.
tags: []
sources: []
created: 2026-07-31T16:05:00Z
updated: 2026-12-09T06:58:27Z
---

# research/g2_divergence/coset_minimum_reduction_l568/routes/fiber_lattice_repulsion_svp/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/routes/fiber_lattice_repulsion_svp/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/routes/fiber_lattice_repulsion_svp/evidence/FORMULATION.txt|FORMULATION.txt]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/fiber_lattice_repulsion_svp/evidence/reconcile_46075.py|reconcile_46075.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/fiber_lattice_repulsion_svp/evidence/svp_probe.py|svp_probe.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/fiber_lattice_repulsion_svp/evidence/verify_certificates.py|verify_certificates.py]]: ...

***

Probe protocol: FORMULATION.txt was written BEFORE enumeration
(three-valued decision rule pre-registered). The driver
runs proved-mode LLL and proved-mode Euclidean SVP per row with exact
integral scaling; a returned vector counts as a hit only after
exact-integer recovery and direct verification of the original
congruence and rectangular bounds. verify_certificates.py recomputes
all row geometries and every congruence/bound with stdlib exact
integers and needs no shortestness trust: exact membership of one
nonzero vector already refutes absence. reconcile_46075.py fixes two
exhaustive domains (all 2^22 allowed words; all 186,624 common
translations of the certified difference) and completed in 2.7 s.

`svp_probe.py` needs `fpylll` and `cysignals` at the versions the
formulation names, neither in the repository's dependency groups; the
other two scripts are standard library only and read its verdict from
`output/`. From this evidence directory:

```sh
uv run --no-sync --with 'fpylll==0.6.4' --with 'cysignals==1.12.5' \
  python svp_probe.py
uv run --no-sync python verify_certificates.py
uv run --no-sync python reconcile_46075.py \
  --max-words 4194304 --max-translations 186624
```

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
