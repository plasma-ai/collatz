---
name: theory/models_computation/annular_gluing/L9301_expanding_body_clock
title: "Clock for arbitrary fresh expanding bursts"
desc: "An open original-dependent source clock for a single expanding body with no bound on changes of burst."
tags: []
sources: []
id: L9301
statement: "For every positive odd integer p>1 and every finite initial string of complete expanding bursts 1^(ell-1),b with ell>=2, b>=2 and 2^(ell-1+b)<3^ell along its actual odd 3n+1 orbit, the total number T of odd steps satisfies 2^T<=(p+1)^3."
status: open
depends_on: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T12:12:59Z
---

# Clock for arbitrary fresh expanding bursts

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9301_expanding_body_clock/evidence/_index|evidence/]]: Exact retained checks for the stated claim, with finite coverage separated from its mathematical reduction.

***

The statement GSC3 is T<=3log2(p+1). It permits arbitrarily many
fresh bursts and does not reset p at a change. The
[[theory/models_computation/annular_gluing/L9297_burst_source_clock/_index|single-run clock]]
and the [[theory/models_computation/annular_gluing/L9298_burst_carry_packing/_index|carry packing bound]]
do not prove it.

Every odd original 3<=p<2^26 passes the exact first test, a total of
33554431 sources. The maximal body time in that range is 51 at
p=45657327. The scan below 2^20 has maximum 35 at p=590491.
All 30 original fixtures specified in the shared evidence pass too.
Each test stops at the first nonexpanding burst; it does not test an
arbitrary whole orbit or exclude infinitely many untested bursts.

Replacing coefficient 3 by 2 or even 9/4 is false: p=63 has a body
of 15 steps and four bursts, while log2(64)=6. The proposed coefficient
3 is a repair of this exact failure, not a consequence of the single-run
theorem. A proof would give a finite clock for one expanding body.
It would still leave arbitrary falling interruptions, interval overlap,
and full-orbit original-bank payment open. No strict weakening of C is asserted.


## Standing and verification

Open. The retained finite tests do not settle the quantified statement; no tier is assigned.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9301_expanding_body_clock/evidence/main.py
```

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]] states the exact domains, arithmetic, dependencies and limitations.

## Roadmap

The [[research/models_computation/annular_gluing/coupled_payment/structured_payment|structured-payment sketch]] states the missing native-source input and the tested repairs. Arbitrary censored paths remain a separate obligation.

The [[research/models_computation/annular_gluing/coupled_payment/mixed_motifs|exact source-clock failures and signed repair]] show why a post-exhaustion allowance and a finite family of periodic comparisons do not supply this clock. Restoring the least integer dividend is exact, but its uniform estimate remains open. The mixed-motif clock has a different restricted domain and is not substituted for GSC3.
