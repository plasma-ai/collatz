---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/fibre_lattice_repulsion_svp/evidence
desc: |
  The executed fourteen-row SVP/LLL probe record: FORMULATION.txt
  (pre-registered, byte-exact, sha256
  6c0d9a7e10b9463e9c9da4e9add160cc367a84a7c4e87aa89bd295248ef3c4ee),
  the proved-mode driver (svp_probe.py, fpylll 0.6.4, exits 1 by design
  on falsification — verdict fields are the record), the independent
  stdlib re-verifier (verify_certificates.py), and the exhaustive 46075
  reconciliation driver (reconcile_46075.py); outputs under output/.
tags: []
sources: []
created: 2026-07-31T16:05:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/routes/fibre_lattice_repulsion_svp/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/routes/fibre_lattice_repulsion_svp/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/routes/fibre_lattice_repulsion_svp/evidence/FORMULATION.txt|FORMULATION.txt]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/fibre_lattice_repulsion_svp/evidence/reconcile_46075.py|reconcile_46075.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/fibre_lattice_repulsion_svp/evidence/svp_probe.py|svp_probe.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/routes/fibre_lattice_repulsion_svp/evidence/verify_certificates.py|verify_certificates.py]]: ...

***

Probe protocol: FORMULATION.txt was written and sha-pinned BEFORE
enumeration (three-valued decision rule pre-registered). The driver
runs proved-mode LLL and proved-mode Euclidean SVP per row with exact
integral scaling; a returned vector counts as a hit only after
exact-integer recovery and direct verification of the original
congruence and rectangular bounds. verify_certificates.py recomputes
all row geometries and every congruence/bound with stdlib exact
integers and needs no shortestness trust: exact membership of one
nonzero vector already refutes absence. reconcile_46075.py fixes two
exhaustive domains (all 2^22 allowed words; all 186,624 common
translations of the certified difference) and completed in 2.7 s.
