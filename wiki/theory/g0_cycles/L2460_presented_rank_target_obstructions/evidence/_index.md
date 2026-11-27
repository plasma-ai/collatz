---
name: theory/g0_cycles/L2460_presented_rank_target_obstructions/evidence
desc: "Exact numerators, target exhaustion, primitive-power repairs and native controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:24:51Z
---

# theory/g0_cycles/L2460_presented_rank_target_obstructions/evidence

[[theory/g0_cycles/L2460_presented_rank_target_obstructions/_index|..]]

[[theory/g0_cycles/L2460_presented_rank_target_obstructions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2460_presented_rank_target_obstructions/evidence/main.py
```

Default and `--quick` have identical complete scope. The checker replays
every positive two-run composition for the K14,A24 rank trap and each
of the six full-gcd counterexamples; it exhausts the three-run domain
for the stated K44,A72 failure. It independently checks each available
three-exit and primitive-power repair against the full source gcd.
The unbounded rational minimum argument is a proof, not a numerical
extrapolation. Allow a few seconds and 256 MiB.

Exact inputs are in
[[research/g0_cycles/integral_return_folding/evidence/assets/source_target_witnesses.json|source_target_witnesses.json]]
and [[research/g0_cycles/integral_return_folding/evidence/assets/low_exit.json|low_exit.json]].
The shared [[research/g0_cycles/integral_return_folding/evidence/source_targets.py|entry point]]
also checks the guarded fold and complete260-source interface used by
the research account. No independent verification tier is supplied.
