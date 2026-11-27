---
name: research/g0_cycles/cyclic_lag_minors/evidence
desc: >-
  Exact rerunnable witnesses, native controls, local lifts and deterministic finite minor censuses.
tags: []
sources: []
created: 2026-10-27T13:24:38Z
updated: 2026-10-27T13:24:38Z
---

# research/g0_cycles/cyclic_lag_minors/evidence

[[research/g0_cycles/cyclic_lag_minors/_index|..]]

[[research/g0_cycles/cyclic_lag_minors/evidence/main.py|main.py]]: ...

***

This entry point supports the mathematical statements in
[[research/g0_cycles/cyclic_lag_minors/_index|the cyclic-lag-minor argument]]
and L2950--L2953. It uses Python integers and `Fraction`, plus the repository's
`Checker` and `evidence_parser`. No numerical package or external service is
required. The literal 306-exponent input is read relative to the script from
the L2171 fixture; all other words, row sets, coefficients and search limits
are explicit in the retained code and proof pages.

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/evidence/main.py
```

The default runs all declared censuses and takes about five minutes on one
core, with observed resident memory below 100 MiB. The expected result is
`ALL CHECKS PASS (9 checks)`. It checks calibrations, all prescribed denominator
perturbations, canonical divisors, the two polynomial-divisor algorithms,
minimum-window formulas, the multiple-switch and rotation witnesses, mixed
minor identities, changed-forcing charges, exact prefix valuations, height
endpoints, ordinary local lifts and native controls. The final check reruns
the complete finite searches described in
[[research/g0_cycles/cyclic_lag_minors/finite_tests|the scope page]].

The optional `--quick` skips the large row censuses but retains every named
certificate, native control, local lift and identity comparison. It reports
that reduced coverage explicitly and expects eight checks. Obligations fail
with nonzero exit even under `python -O`; none relies on `assert`. The
implementation reads no cached success output and uses no private path.

The local `util/` modules separate exact arithmetic, window construction,
polynomial normalization, directional contexts, certificate verification and
deterministic enumerations. All input data needed to replay the finite claims
is in the ordinary repository. No generated output is required for acceptance.

**Logical limit.** The checker proves finite clauses by exact enumeration or
witness verification. The general identities, conditional exclusion reduction,
and infinite ordinary-lift family use the written proofs. Neither successful
execution nor the finite rational witnesses supplies uniform closed-source
coverage or an independent mathematical review.
