---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/evidence
desc: "Portable exact checks of primitive content, unequal blocks, full-source heights and controls."
tags: []
sources: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:51:32Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/evidence/main.py
```

The default run regenerates every calculation before checking it. It uses
one FLINT thread and exact integer/rational arithmetic, and checks:

- 17 saturated two-free coefficient kernels, their HNF transformations,
  independent Smith reductions, mixed-minor ideals and actual source cutoffs;
- all 170 sampled directions, complete coefficient charges, full image gcds,
  original roots and local-bank roots; 34 displayed pair witnesses and the
  exact input prefixes are retained under `assets/`;
- 63 one-free polynomial and modular replacements, including the
  one-free loss $665\to5$ and the full-kernel loss in L3963;
- 46 certified successive-minimum pairs using complete bounded enumeration,
  eight failed coordinate-divisibility bounds and 57 exact area/root checks;
- the original seed-seven zero and the signed three-map and five-map cycles.

The data assets are witnesses, not cached success reports. All input
matrices, source residues, gcds, norms and valuations are reconstructed.
The existing folded-contact evidence's exact source helpers and retained
coefficient witnesses are read by repository-relative paths; no private
scratch file, old output or machine-local path is needed.
Generated diagnostics go under ignored `output/`. Every check remains
active under `python -O`. No network, installation or Lean is required.

`--quick` explicitly restricts coverage to the quadratic-depth
$(m,N)=(2,6)$ full kernel, its ten directions, two retained witnesses,
the modular counterexample, its area/root bound, and signed controls.
It does not replace the full run.

The universal algebra and geometric claims rely on their written proofs.
Numerical tables have only their stated finite scope. This evidence is
author-recorded and does not establish cofinal gain, arbitrary-H1
selection or L527.
