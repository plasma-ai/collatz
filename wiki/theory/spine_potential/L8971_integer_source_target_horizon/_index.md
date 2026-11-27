---
name: theory/spine_potential/L8971_integer_source_target_horizon
desc: "Exact binary/ternary quotient matching and localization of size-window collisions."
tags: []
sources: []
id: L8971
statement: |
  For the positive shortcut map, every m>=0 and t>=0 satisfy
  floor(T^t(m)/3^o_t(m))=floor(m/2^t). Thus m<2^t iff T^t(m)<3^o_t(m).
  If x,x' in B_K have T^K(x)=T^K(x')=y, they have the same odd count o,
  and |x-x'|<=(2^(K-o)-1)(1-(2/3)^o). The classes o=K and o=K-1
  are injective. No independence of late-source residues follows.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:30:36Z
---

# theory/spine_potential/L8971_integer_source_target_horizon

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L8971_integer_source_target_horizon/_proof|_proof]]: Exact binary/ternary quotient matching and localization of size-window collisions. Complete argument and scope.

***

**Standing.** Author-recorded, tier 0. No independent examination or formal verification is asserted.

The [complete argument](_proof.md) supplies the stated hypotheses, boundaries and scope.

**Significance.** The [[research/spine_potential/late_source_green/window_mergers/_index|size-window and merger sketch]] explains the role of this statement in the fixed-source Green problem. L529 remains open.

**How to verify.** Read the stated argument and the [[research/spine_potential/late_source_green/window_mergers/evidence/_index|exact and diagnostic evidence scope]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/window_mergers/evidence/main.py
```

The finite checks establish neither an infinite source-band bound nor an independent tier.

## Roadmap

The stated conditional or structural result is established at author scope. The linked research sketch retains the unresolved full-source estimate.
