---
name: theory/models_computation/L12007_compatible_source_mergers
title: "Compatible lower-source merger domains"
desc: "One literal shared endpoint transfers earlier certificates; explicit infinite domains move past the initial odd run."
tags: []
sources: []
id: "L12007"
statement: "With the L12006 constructor, suppose every ternary unit a<n is certified. If n is a unit and actual halted prefixes satisfy T^j(n)=T^k(a) for a unit 1<=a<n and j<=w(n), then n is certified. The three arithmetic progressions, the two n=2*3^D+1 forward domains, and the two guarded Mersenne ancestor constructions in the proof give such literal compatible transfers with their stated unit restrictions. They do not cover all positive units."
status: proved
tier: 0
depends_on: ["L12006"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T07:25:08Z
---

# Compatible lower-source merger domains

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12007_compatible_source_mergers/_proof|_proof]]: One literal shared endpoint transfers earlier certificates; explicit infinite domains move past the initial odd run.

***

**Statement.** With the L12006 constructor, suppose every ternary unit a<n is certified. If n is a unit and actual halted prefixes satisfy T^j(n)=T^k(a) for a unit 1<=a<n and j<=w(n), then n is certified. The three arithmetic progressions, the two n=2*3^D+1 forward domains, and the two guarded Mersenne ancestor constructions in the proof give such literal compatible transfers with their stated unit restrictions. They do not cover all positive units.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) and exact
finite checks have no independent examination or Lean verification.
No global payment or proof of the Collatz conjecture is asserted.

**Dependency roles.**
[[theory/models_computation/L12006_source_ordered_natural_reserve/_index|L12006 supplies the finite dictionaries and their complete-future certificate invariant]]
used to transfer a smaller source's literal certificate.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/evidence/main.py
```

The default check includes the complete declared finite base; `--quick`
omits that base and is not evidence for its coverage. Infinite conclusions
use the written arguments. All checks remain active under `python -O`.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/source_ordered/_index|source-ordered research sketch]]
retains the unbounded coverage, compatible payment and separate block gaps.
