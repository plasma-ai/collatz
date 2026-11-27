---
name: theory/g0_cycles/L2463_balanced_return_profiles/evidence
desc: "Deterministic exact evidence for the stated domain, with no cached-success premise."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T03:14:42Z
---

# theory/g0_cycles/L2463_balanced_return_profiles/evidence

[[theory/g0_cycles/L2463_balanced_return_profiles/_index|..]]

[[theory/g0_cycles/L2463_balanced_return_profiles/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2463_balanced_return_profiles/evidence/main.py
```

Default and `--quick` have identical declared scope. Checks 559 coprime mechanical cells, six larger exact profiles through K9421, literal parity, the bands, cyclic swap, gcd restriction and the declared pin-size and minimum-bound examples. Decimal displays are descriptive only. The proof supplies the infinite family. Allow ten seconds and 256 MiB.

Required inputs are explicit integers, source words and ranges in the
driver and its helpers. Arithmetic acceptance uses integers and
Fractions. The shared calculus lives at
`wiki/research/g0_cycles/integral_return_folding/evidence/util/closure_calculus.py`;
the driver resolves every helper from the repository tree. It uses the
shared Checker, remains active under optimized Python, and writes no
cached evidence. The exact checks do not confer independent review of
the mathematical reduction or of the stated dependencies.
