---
name: theory/models_computation/L12015_zero_overlap_binary_coding
title: "Zero-overlap tails with exponentially many binary prefixes"
desc: "For beta=243/128 a real-tail subsystem avoids the branch overlap while supporting exponentially many binary prefixes; ordinary integrality is not supplied."
tags: []
sources: []
id: "L12015"
statement: "Put beta=243/128 and D_k=(beta-1)sum_(m>=1)b_(k+m-1)beta^(-m). Every infinite binary word avoiding 000 and 111 has each tail D_k outside [115/243,128/243]. Concatenations of arbitrary 01 and 10 blocks give 2^m distinct prefixes of length 2m within this subsystem, with injective real coding. Thus zero overlap visits do not force zero combinatorial entropy or rotation coding in the relaxed real system. No infinite ordinary integer quotient realization is claimed."
status: proved
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T10:22:37Z
---

# Zero-overlap tails with exponentially many binary prefixes

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12015_zero_overlap_binary_coding/_proof|_proof]]: For beta=243/128 a real-tail subsystem avoids the branch overlap while supporting exponentially many binary prefixes; ordinary integrality is not supplied.

***

**Statement.** Put beta=243/128 and D_k=(beta-1)sum_(m>=1)b_(k+m-1)beta^(-m). Every infinite binary word avoiding 000 and 111 has each tail D_k outside [115/243,128/243]. Concatenations of arbitrary 01 and 10 blocks give 2^m distinct prefixes of length 2m within this subsystem, with injective real coding. Thus zero overlap visits do not force zero combinatorial entropy or rotation coding in the relaxed real system. No infinite ordinary integer quotient realization is claimed.

**Standing.** Author-recorded, tier 0. The [full argument](_proof.md) has no independent examination or Lean verification. No full Collatz proof or global reserve payment is asserted.

**Dependency roles.** The proof uses elementary exact arithmetic and the displayed native paths.

**How to verify.** Read the proof and run the shared [exact evidence](../../../research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/evidence/main.py):

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/evidence/main.py
```

The finite replay does not prove the infinite statements without the argument. All checks remain active under python -O; no Lean or external theorem is used.

## Roadmap

The stated result is closed at author standing. The [[research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/_index|growing merger sketch retains the all-input coverage and switching gap]]; the three block exclusions and optional floors remain separate.
