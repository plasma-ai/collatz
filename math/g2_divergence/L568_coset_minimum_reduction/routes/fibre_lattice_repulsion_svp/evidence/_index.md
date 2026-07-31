---
name: g2_divergence/L568_coset_minimum_reduction/routes/fibre_lattice_repulsion_svp/evidence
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
updated: 2026-07-31T16:08:17Z
---

# g2_divergence/L568_coset_minimum_reduction/routes/fibre_lattice_repulsion_svp/evidence

[[g2_divergence/L568_coset_minimum_reduction/routes/fibre_lattice_repulsion_svp/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/routes/fibre_lattice_repulsion_svp/evidence/FORMULATION.txt|FORMULATION.txt]]: The pre-registered probe formulation, adopted byte-exact (sha256
6c0d9a7e10b9463e9c9da4e9add160cc367a84a7c4e87aa89bd295248ef3c4ee):
lattice definition, naive box, exact integral scaling, and the
three-valued decision rule, all fixed before enumeration.

[[g2_divergence/L568_coset_minimum_reduction/routes/fibre_lattice_repulsion_svp/evidence/reconcile_46075.py|reconcile_46075.py]]: The exhaustive 46075 reconciliation driver: enumerates all 2^22
allowed words and all 186,624 common translations of the certified
short-vector difference; recovers |V_2| = 10 independently and shows
no translated endpoint lands in the zero-anchored fibre.

[[g2_divergence/L568_coset_minimum_reduction/routes/fibre_lattice_repulsion_svp/evidence/svp_probe.py|svp_probe.py]]: The proved-mode LLL/SVP driver (fpylll 0.6.4) over the fourteen
decided rows; writes one certificate per row and the global verdict;
exits 1 by design on falsification — verdict fields are the record,
never the exit code.

[[g2_divergence/L568_coset_minimum_reduction/routes/fibre_lattice_repulsion_svp/evidence/verify_certificates.py|verify_certificates.py]]: Independent stdlib exact-integer re-verifier of every row geometry,
congruence, and bound; needs no shortestness trust — exact membership
of one nonzero vector already refutes absence.

`output/` (excluded from indexing by repo pattern): svp_verdict.json
(global field short-vector-found; 13 hit rows, one
unresolvable-from-rows), row_01..row_14 per-row certificates,
certificate_verification.json (independent re-verification, 13
certificates + 1 non-certificate verified), reconcile_46075.json
(translation family misses the anchored fibre; min circular distance
250604 > 5q while |V_2| = 10).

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
