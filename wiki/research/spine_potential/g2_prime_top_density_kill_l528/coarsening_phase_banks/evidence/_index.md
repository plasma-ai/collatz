---
name: research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/evidence
desc: Ten exact finite probes retain all original prefixes, coefficients, decoders and stated input domains.
tags: []
sources: []
created: 2026-10-27T10:03:01Z
updated: 2026-10-27T10:04:22Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/evidence/README|README]]: Full finite input domains, exact arithmetic, complete replay command and limits of the ten coarsening-bank probes.

[[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/evidence/main.py|main.py]]: ...

***

The [finite-domain specification](README.md) states all inputs, dependencies,
exact obligations, runtime and limitations. From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/evidence/main.py
```

All ten legs run by default. The entry point uses the shared Checker and
fails under optimized Python if any obligation fails. Required exact inputs
are retained as explicit deterministic parameters in `util/`. Disposable
JSON and transcripts go only to ignored `output/`; they are never evidence
inputs. The complete run ordinarily finishes in less than one minute.

These are author checks of finite domains. The universal conclusions use
[[theory/g2_divergence/L4905_coarsening_primitive_quality_bound/_proof|the source-floor argument]],
[[theory/g2_divergence/L4906_covered_phase_pair_kernel/_proof|the phase-kernel argument]],
[[theory/g2_divergence/L4907_chronological_smooth_pulse_price/_proof|the all-prefix pulse-price proof]]
and [[theory/g2_divergence/L4908_chronological_source_correction/_proof|the exact correction formula]].
No independent tier or whole-L528 result is asserted.
