---
name: theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision/evidence
desc: "An explicit nonintegral pullback and exact finite prefix and denominator counterexamples."
tags: []
sources: []
created: 2026-10-27T20:30:00Z
updated: 2026-10-27T20:38:33Z
---

# theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision/evidence

[[theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision/_index|..]]

[[theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5507_fixed_original_shadow_precision/evidence/main.py

The retained asset `assets/lift_debt.json` contains the exact original
prefix and compiled residual word, with their integer numerators and
clocks. The driver recomputes both native paths and the nonintegral
pullback. The word was obtained by the constructive L5505 algorithm;
its validity is checked from the word itself, without repeating discovery.

The driver also constructs all41 certified odd heads B<=255 for the17
cycle, checks the123 failures at r=327, and replays the r=24,...,600
panel with its declared5000-step suffix cap. No tested suffix reaches
the cap. It checks the r-to-r+11 exponent identity and the denominator
cost for periods1,2,7,24,25,40. These finite examples support the
qualification analysis. The fixed-interface ceiling itself has the
short ordinary-size proof on the owning page, and is also checked on
the40 denominator217 original instances in L5506's evidence.

All arithmetic is exact. Checker remains active under optimized Python;
no cached success is used. Runtime is a few seconds.
