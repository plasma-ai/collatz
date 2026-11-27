---
name: theory/g0_cycles/L2465_coordinated_exponent_surgery/evidence
desc: "Deterministic exact evidence for the stated domain, with no cached-success premise."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:14:42Z
---

# theory/g0_cycles/L2465_coordinated_exponent_surgery/evidence

[[theory/g0_cycles/L2465_coordinated_exponent_surgery/_index|..]]

[[theory/g0_cycles/L2465_coordinated_exponent_surgery/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2465_coordinated_exponent_surgery/evidence/main.py
```

Default and `--quick` have identical declared scope. Enumerates all allowed single division transfers and all disjoint cancelling pairs for the three stated exact source words, including the strict-exit and equal-exit minimum counts. It checks every generated target literally, all 480 small two-exit trap presentations, the large analytic trap and both native offset controls. It also checks the separate gcd-seven obstruction for the precise L2459 target classes. Allow two seconds and 256 MiB.

Required inputs are explicit integers, source words and ranges in the
driver and its helpers. Arithmetic acceptance uses integers and
Fractions. The shared calculus lives at
`wiki/research/g0_cycles/integral_return_folding/evidence/util/closure_calculus.py`;
the driver resolves every helper from the repository tree. It uses the
shared Checker, remains active under optimized Python, and writes no
cached evidence. The exact checks do not confer independent review of
the mathematical reduction or of the stated dependencies.
