---
name: theory/models_computation/moving_scale_hubs/L5445_adaptive_residual_bound
title: "An open arithmetic-cell residual estimate"
desc: "The actual uncovered integer packets must have a subcritical total positive-growth cost over the complete future."
id: "L5445"
statement: "For the precise ternary-plus adaptive-cell schedule and complete residual quantity D_hi(R) of L5444, there exist C and R0 such that D_hi(R)<=C R^(11/8) for every dyadic R>=R0."
status: "open"
depends_on: ["L5444"]
created: "2026-10-27T03:37:00Z"
updated: 2026-10-27T09:15:07Z
---

# An open arithmetic-cell residual estimate

[[theory/models_computation/moving_scale_hubs/_index|..]]

***

[[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|The adaptive residual consumer]] proves that this would imply boundedness
and \(M(n)=O(n^{63})\). The weaker cofinal condition
\(D_{\rm hi}=o(R^{45/32})\) would already prove boundedness. These are
distinct quantifiers; no converse or strictly weaker classification is proved.

The unresolved object is the residual left after common integer weights have
been extracted on complete nearby arithmetic cells. Its sources are the actual
images of \(1\le n<R\), with all earlier merges and complete terminal labels.
It is not an arbitrary input or an independently resampled word law.

An uncovered packet can increase: at \(R=32768\), the second adaptive stage
has residual mass 3 at 175, whose seven-step endpoint is 334. Its positive
cost is retained. Positive residual charges persist well beyond the first
few stages of the complete finite test. A bound only on an initial prefix,
or a pointwise binomial image average, does not supply this assertion.

The [[research/models_computation/moving_scale_hubs/cell_transport|research account]]
records the arithmetic-deficit mechanism, its first tests, and the exact
remaining task: control the uncovered positive-growth costs after all repeated
transport and merging, including heavy moderate endpoints.

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the finite
paths, arithmetic cells and complete weighted cohorts. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --transport-only
~~~

Finite checks do not prove an asymptotic upper estimate or independent standing.

## Roadmap

The assertion remains open. The stated conditional consumer supplies no upper estimate.
The [[theory/models_computation/moving_scale_hubs/L5447_scalar_credit_maximum/_index|complete scalar-credit identity]]
gives an alternative sufficient maximum bound, without proving this total
positive-residual estimate or a converse between their asymptotic rates.
