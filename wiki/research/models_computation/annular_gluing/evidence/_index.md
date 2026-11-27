---
name: research/models_computation/annular_gluing/evidence
title: "Exact evidence for annular gluing"
desc: "Deterministic integer screens for exact charts, finite envelopes, center transport, and the retained obstruction families."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Exact evidence for annular gluing

[[research/models_computation/annular_gluing/_index|..]]

[[research/models_computation/annular_gluing/evidence/main.py|main.py]]: ...

***

This is author evidence. The default run rebuilds every required witness
and finite range; no cached output is read. All arithmetic deciding an
inequality is integral or rational. Inputs are the explicit formulas, ranges,
and finite burst certificates in `util/annular.py` and `util/centers.py`.
The shared `tools.Checker` records failures without relying on bare assertions.

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/annular_gluing/evidence/main.py
```

The full run takes roughly tens of seconds on a typical development machine
and stays below 1 GiB. It writes disposable JSON under `evidence/output/`;
`--outdir` can select another working location. `--select L5000`, through
`--select L5006`, selects exactly the corresponding claim's finite scope.
There is no reduced quick mode. Each claim's `evidence/main.py` selects its
scope from the same implementation.

## Coverage

| Scope | Exact checks |
| --- | --- |
| L5000 | Every odd source below 2048, and every step through first descent in 54 canonical chains; 2356 distinct points; non-return payments and exact return failures; four controls. |
| L5001 | Finite-domain envelopes at cutoff exponents 8,10,12,14,16,18,20,22; all odd starts below 2048 and canonical-chain starts; monotonicity, interior inequalities, retained cycles. |
| L5002 | Finite fiber maxima against direct enumeration in 256 cases; all 1023 nonterminal odd starts below 2048 at precisions 0 through 3; 380 first-return edges in D_3 through D_9. |
| L5003 | Binary lifts N=1,5,21,53,117,245,757 with growing renewal depth; every forced step directly for N<256 and exact compressed formulas throughout. |
| L5004 | The fixed n=3 pole family at r=1 through 9, and the full-rebate pole at n=11. |
| L5005 | Exact maximizing-center and upper-bound calculations at 41, a lower witness at 47, and suppression of the n=3 pole family. |
| L5006 | The actual non-return at 4001 and arbitrarily long dwell constructions at lengths 1,4,8,16,32,64,128. |

The full run additionally regenerates the naive failure at 7->11, the
renewal family at k=1 through 24, rational 112 shadows, first-return order
and collision witnesses, scalar/joint envelope failures, 16 positive
predecessors of 5, affine resultants, and the finite separation certificates.
Both scalar and joint scores are tested on all 2066 steps in the 54 canonical
chains. The control maps are evaluated at their actual positive integer
cycles, not through a surrogate law.

## What this does not establish

These finite calculations do not establish Collatz, local chart finiteness
for all integers, anchored boundary tightness, or a uniform bound on center
exchanges. Universal proofs and their conditions are on the claim pages;
the [[research/models_computation/annular_gluing/_index|research sketch]] keeps the global gap explicit. The
driver fails if an exact identity, an asserted bound, a named witness, or
the declared finite coverage is wrong. Runtime caps in the return probe
raise an unresolved-case error rather than assert a nonexistent return.
