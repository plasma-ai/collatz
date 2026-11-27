---
name: theory/g1_tower/L3477_constant_window_paid_access/evidence
desc: Exact construction of paid constant-window approximants, full prefix costs, finite tail valuations and failed interior-bit mutations.
tags: []
sources: []
created: 2026-10-28T02:45:00Z
updated: 2026-10-28T02:49:41Z
---

# theory/g1_tower/L3477_constant_window_paid_access/evidence

[[theory/g1_tower/L3477_constant_window_paid_access/_index|..]]

[[theory/g1_tower/L3477_constant_window_paid_access/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
The default exact-rational test uses n=1,2,4,8,12, epsilon=0,1, and zero,
one and deterministic mixed prefixes, with deterministic mixed futures.
It reconstructs every Q and P coefficient, checks paid coordinate
divisibility, all contact equations, the full norm bound, the exact first
error valuation and five further error coefficients. An interior bit flip
must break contact. The positive multiplier-three budget and negative
multiplier-five budget are checked by integer powers.

The full run takes about half a minute; `--quick` uses n=1,2,4. No cached
output or external witness is read. Checks remain active under Python -O.
These are finite author checks. The proof supplies the infinite-tail and
all-order implications; there is no independent verification record.
