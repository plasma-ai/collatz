---
name: theory/g1_tower/L3719_free_chain_energy_floor/evidence
title: Exact free-chain witnesses
desc: Actual chain starts, exact prime-exponent ranks, a same-source loss of freeness and full periodic controls.
tags: []
sources: []
created: 2026-10-27T15:45:00Z
updated: 2026-10-27T15:50:47Z
---

# Exact free-chain witnesses

[[theory/g1_tower/L3719_free_chain_energy_floor/_index|..]]

[[theory/g1_tower/L3719_free_chain_energy_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3719_free_chain_energy_floor/evidence/main.py
```

Allow ten seconds, one thread and 1 GiB. The default and `--quick` run
the same full finite domain. Nothing is written. Checks remain active
under `python -O`.

The entry point reconstructs the source-27 prefixes of lengths 26 and 27,
factors their start marks exactly, and compares rational ranks after each
column deletion. It checks the new relation involving 168 and the drop
from eight free starts to six. Source 65535 at length 23 verifies the
distinction between seven free starts and six private-prime certificates.
Every case also re-expands the complete odd-chain seed product.

The actual source-65535 cycle entry and five later cuts check the full
periodic multiplier bound 176. Three further signed and quinary controls
retain complete norms. The exact character arithmetic and Checker are
shared with the sibling L3717 evidence, located by repository-relative
path. No random sampling, cofinal assertion or independent review is used.
