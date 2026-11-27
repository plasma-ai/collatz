---
name: theory/models_computation/annular_gluing/L9297_burst_source_clock
title: "Integer source clock for repeated expanding bursts"
desc: "A positive integer divisibility budget bounds repeated expanding runs and transports logarithmic source size through finitely many changes."
tags: []
sources: []
id: L9297
statement: "Let a positive odd integer q follow k>=1 repeats of the expanding burst w=1^(ell-1),b, where ell>=2, b>=2 and B=2^(ell-1+b)<alpha=3^ell. Then 2B^k divides (alpha-B)q+alpha-2^ell, this positive integer is at least 2B^k, and kell<=9log2(q+1)/4. On R consecutive such runs from p, T<=(3/2)((5/2)^R-1)log2(p+1)."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:54:25Z
---

# Integer source clock for repeated expanding bursts

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9297_burst_source_clock/_proof|_proof]]: Positive integer divisibility pays repetitions; transported source bounds pay a bounded number of changes.

[[theory/models_computation/annular_gluing/L9297_burst_source_clock/evidence/_index|evidence/]]: Exact retained checks for the stated claim, with finite coverage separated from its mathematical reduction.

***

Each run may have a different burst and repetition count, and its source is
the actual positive odd integer reached from p. If L=log2(p+1), run j has
ell_j<=(5/2)^(j-1)L. If the body is followed only by valuations >=2,
first descent below p occurs by sigma<=3T+3. In particular, for R<=5,

    ell_j<=40L,  T<=145L,  sigma<=435L+3.

The [proof](_proof.md) is elementary and does not use a logarithm lower bound.
It excludes infinitely many repetitions of a fixed burst, not an infinite
succession of different bursts. The [[theory/models_computation/annular_gluing/L9301_expanding_body_clock/_index|proposed clock independent of the number of changes]] is open.


## Standing and verification

Author-recorded proof and exact executable checks, tier 0. No independent review or Lean verification is claimed.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9297_burst_source_clock/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the exact domains, arithmetic, dependencies and limitations.

## Roadmap

The stated restricted result is complete at author standing. The [[research/models_computation/annular_gluing/coupled_payment/structured_payment|structured-payment sketch]] identifies the open extensions; they are not conclusions of this claim.
