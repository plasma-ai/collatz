---
name: spine_potential/L315_reaching_one_iff_kills/leads/conditional_routes_market/evidence
desc: |
  Exact normalized-coordinate probe for the candidate ESS
  quantitative strengthening: 149720 L580 bridge windows, widths
  one through five, with ratio recovery and a genuine mutation.
tags: []
sources: []
created: 2026-07-30T00:00:00Z
updated: 2026-07-30T05:32:11Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/conditional_routes_market/evidence

[[spine_potential/L315_reaching_one_iff_kills/leads/conditional_routes_market/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/conditional_routes_market/evidence/ess_bridge_probe.py|ess_bridge_probe.py]]: The exact bridge-coordinate probe: normalizes the endpoint-only
identity on 149,720 real anchor windows in Fraction arithmetic,
checks all recovery ratios, and carries the corrupted-gap-word
implementation mutation.

[[spine_potential/L315_reaching_one_iff_kills/leads/conditional_routes_market/evidence/ess_bridge_report|ess_bridge_report]]: The probe run report: 149,720 windows of exact Fraction checks
of the normalized bridge identity and all recovery ratios, with
the corrupted-gap-word implementation mutation caught.

[[spine_potential/L315_reaching_one_iff_kills/leads/conditional_routes_market/evidence/ess_bridge_results.json|ess_bridge_results.json]]: The probe payload — 149,720 windows across widths 1 through 5,
per-width ESS exponents, and the mutation verdict.

***

`ess_bridge_probe.py` independently checks, in Python integers and
`Fraction`, the normalized \(2W+1\)-coordinate ESS equation and every
exponent-recovery ratio on harvested L580 bridge windows.  On every window
it corrupts the gap word (\(g_0\mapsto g_0+1\)), rebuilds the coordinates
through the same construction, and requires the normalized-equation check
to reject the corrupted word.  It does not test the published ESS theorem
and supplies no evidence for a height bound.

Rerun:

```sh
python3 \
  math/spine_potential/L315_reaching_one_iff_kills/leads/conditional_routes_market/evidence/ess_bridge_probe.py \
  --output-dir /tmp/l315-ess-bridge-check
```

Expected sentinel:

```text
ESS_BRIDGE_PROBE_PASS windows=149720
```
