---
name: theory/g0_cycles/L2469_affine_rounding_transfer/evidence
desc: "Exact simple-cycle censuses, all 293 height-two strip optimizations, a dyadic carry certificate, and the native controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:03:01Z
---

# theory/g0_cycles/L2469_affine_rounding_transfer/evidence

[[theory/g0_cycles/L2469_affine_rounding_transfer/_index|..]]

[[theory/g0_cycles/L2469_affine_rounding_transfer/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2469_affine_rounding_transfer/evidence/main.py
```

Default and `--quick` run the same complete finite domains: reciprocal
simple cycles for odd denominators through 10001; the coprime numerator
pairs for odd denominators through 101; every admitted normalized
height-two target of the displayed K29 source; the exact scalar and
affine strip optima; the dyadic certificate; the guard counterexample;
and the positive 3x-1 and 5x+1 native cycles. These are simple-cycle
censuses, not censuses of arbitrary closed walks.

All decisions use exact integers or rational numbers. The implementation
uses the repository Python environment, the shared `Checker` and
`evidence_parser`, and the retained L2466 enumeration utilities, resolved
by repository-relative location. Checks remain active under `python -O`
and exit nonzero on failure. Expected runtime is a few minutes or less;
a four-GiB memory ceiling suffices. Reports go only to ignored `output/`
and are not replay inputs. The exact source word, bounds, target and
certificate constants are retained in code and on the proof page.

This is author evidence for the [owning claim](../_index.md). It does not
supply ordinary-source selection, all-depth language bounds, independent
review, or a stronger verification tier.
