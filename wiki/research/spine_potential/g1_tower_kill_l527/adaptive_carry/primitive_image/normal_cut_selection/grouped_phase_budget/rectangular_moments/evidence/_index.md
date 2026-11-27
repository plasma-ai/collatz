---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/evidence
desc: Exact reconstructions of joint contact metrics, signed rectangular lifts, original-source counterexamples and endpoint primitive saturation.
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:08:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/evidence/main.py|main.py]]: ...

***

This evidence supports the finite statements in the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/_index|source-conditioned rectangular construction]]
and its [exact failures](../repairs.md). It does not prove a cofinal rate
or independently review L3213--L3216.

From the repository root, with the repository's existing Python environment:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/evidence/main.py
```

The deterministic full run normally takes several minutes. The dependencies
are the standard library, the installed `python-flint`, the shared `Checker`,
and the existing local carry/module and guarded-chart implementations in
the adjacent evidence folders. The driver builds each input it subsequently
reads in the same run. Output under `output/` is disposable and ignored;
no cached success is an input. All decisive comparisons use integer or
rational arithmetic. Floating-point logarithms are display only.
Checks remain active under `python -O`.

The Thue--Morse word has $d_0=4$,
$d_{i+1}=d_i+1+\operatorname{parity}(\operatorname{popcount}(i))$
and gap one. The burst word has $d_i=16+i$ followed by one zero and
$(10)^{b_i}$, where
$b_i=\lfloor(3(d_i+1)-(\lfloor\sqrt{d_i-1}\rfloor+1)-2)/4\rfloor$.
Both are generated for 120 blocks, beyond every retained horizon.
The actual-seed word generator uses 160 actual shortcut letters before
its explicit separator and formal tail; every claimed integer test
checks that its horizon stays within those 160 letters. Endpoint tests
additionally check the horizon against the first arrival at 1. The
prefix-quantifier audit explicitly separates the 149-letter actual orbit
of 16063 from its appended formal tail.

Full coverage includes:

- Four complete block Schur metrics, including the expanding 80-to-84
  Thue--Morse block and an actual-27 control; the short block also checks
  each nontrivial rank-one contact update.
- Two source-conditioned innovation reconstructions and exact failures
  of the diagonal-covariance upper bound.
- Three families of positive smoothing filters, complete operator costs
  and the universal same-image slope floor.
- Five rectangular families, with 22 stated degrees in total, full
  contact checks, images, denominator clearings, primitive gcds and
  original-source valuations. The moment descriptions and silent-column
  counts are checked separately; two intermediate-degree metrics are
  reconstructed from the moment Schur formula independently of the
  polynomial-module metric.
- Twenty-two guarded one-extra-degree l1 optima found by exhaustive
  two-dimensional arrangement vertices.
- Two actual-integer endpoint constructions, the exact seed-seven root,
  and sign/multiplier cycles for $3x+1,3x-1,5x+1$.
- The original-source payment inequality on four cuts of the finite-prefix
  audit, including explicit flags for its formal continuation.

`--quick` retains the full Thue--Morse 40-to-80 family, its contact-price
counterexample and intermediate moment identity, two one-degree lifts,
the seed-27 endpoint and all root controls. It explicitly omits the other
blocks, the longer rectangular families and the finite-prefix audit.
No finite domain is used as an upper bound on all kernel directions or
as a universal estimate over H1 orbits.
