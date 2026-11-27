---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/evidence
title: Exact evidence for signed values and primitive image maps
desc: |
  Reconstructs cone and signed minima, full integer kernels, shared-fiber transports, finite gap-rank jets, and the image-preserving correction norm.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T21:16:01Z
---

# Exact evidence for signed values and primitive image maps

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/evidence/main.py
```

The default run checks every domain below. The `--quick` option omits
all three complete block experiments and says so. Exact arithmetic uses
Python integers and fractions and single-threaded python-flint from the
repository environment. Runtime is several minutes. `python -O` keeps
every obligation active. Disposable exact matrices and rational ratios
are written to ignored `output/results.json`; cached output is never an
input. The word rules, deterministic random seed and finite domains are
in the code; no private path or external service is required.

The checker supports the author-recorded
[[theory/g1_tower/L3486_positive_cone_limit/_index|cone limit]],
[[theory/g1_tower/L3487_integer_root_free_envelope/_index|integer-root-free envelope]],
[[theory/g1_tower/L3488_zero_gap_nonlinear_rank/_index|zero-gap rank theorem]],
and [[theory/g1_tower/L3489_quadratic_linear_image_map/_index|quadratic-to-linear image map]].
Their infinite conclusions use the separate proofs; these tests confer
no independent verification tier and no universal H1 supplier.

- All 8190 residues through nu=12: cone inverse hypotheses, 1373 eligible
  inverse cases and 73 finite integer traps. The threshold uses exact
  rational B0=B_nu, not its floor. There are 2992 reduced-rational bound
  checks, including p=q=1.
- All 510 signed residue diamonds through nu=8, independently enumerated
  counts and minima; integer/rational controls and word monotonicity
  through nu=256; actual plus/minus and multiplier-five ceilings.
- Two geometric H1 ramps through index 19, with exact primitive content.
- The 156-operation original full block walk, reconstructed through
  complete HNF kernels; 48 independent two-symbol fillings, with 2501
  updates; all 32 repeated six-bit cells in block 5 and basic block 8,
  with 1339 updates. Full shared fibers and odd image indices are paid.
  The negative block-8 credit, unique optima and retained-precision
  repair are checked as exact integers and rational inequalities.
- 180 arbitrary signed gap windows at L=1..6; ten actual-word jets at
  L=1,2,3,4,6 with full weighted Smith stops; eight sign/multiplier
  variants and five cyclic rank controls. The non-word integer-value
  control has 62 deposit bounds, five full-rank jets and value 2
  checked through dyadic precision 512.
- Eighteen full integer kernels with 169 basis vectors: both evaluated
  coordinates, the reduced linear cutoff, full gcd and finite correction
  norm. Five zero images and 142 actual-root control vectors remain
  excluded from nonzero gains.

Local helpers live in `util/`. The corpus-relative loader reuses the
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/evaluation_fibers/evidence/_index|existing exact integer-kernel and Smith routines]].
The two-symbol endpoint fixtures there are checked against freshly
computed kernels. No success manifest is trusted. All new internal
mathematical obligations raise on failure, and the entry point uses the
shared Checker and evidence_parser.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/transport|transport account states the exact canonical-image hypothesis and open cofinal estimate]].
The coefficient-norm comparison remains distinct from evaluated height.
The uniform ceiling is checked only as the proved conditional implication;
the reciprocal-sum premise is not established by these finite tests.
