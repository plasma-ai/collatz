---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/affine_floor_probe/evidence
desc: "Exact finite affine-floor tests with source-relative dependencies, complete declared domains and retained mathematical witnesses."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:50:06Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/affine_floor_probe/evidence

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/affine_floor_probe/_index|..]]

[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/affine_floor_probe/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/affine_floor_probe/evidence/main.py
```

The default runs every finite domain stated by the
[[research/g0_cycles/ordinary_cycle_surgery/source_profiles/affine_floor_probe/_index|mathematical
owner]]. There is no quick mode. Exact integers and fractions, the standard
library, the repository Checker harness and L2466's in-tree layered solver
are the only dependencies. All paths resolve relative to the implementation.
The expected runtime is about five seconds on one processor, within 2 GiB.

Required inputs in assets/witnesses.json are four author constructions:
the complete successful K29 common-offset target, the two native dyadic
certificates, a rational-denominator guard, and the complete width-five
Mersenne prefix ending at a nonbinary source exit. They are mathematical
witnesses rather than success logs. Every value is checked against a fresh
reconstruction. The source words and finite domains are explicit in the
helpers; the complete K29 source also resolves through the held L2466
implementation. Cached output is never read.

The main entry point runs all three helpers. The arithmetic-window stage
receives the newly computed layered family directly. Explicit raising
conditions propagate every failed obligation under optimized Python too;
the shared harness returns a nonzero status on failure. Disposable products
are written only to ignored output/.

The declared bounded native searches retain both signs and both multipliers.
Forty-five wider-strip prefixes stop at a nonbinary source exit. No finite
success count supplies a closed ordinary cycle, a universal nonidentity
selector, an infinite height argument, or independent verification.
