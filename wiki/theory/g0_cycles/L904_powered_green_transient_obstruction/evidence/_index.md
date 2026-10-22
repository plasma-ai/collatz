---
name: theory/g0_cycles/L904_powered_green_transient_obstruction/evidence
desc: |
  Literal forward iteration classifies every odd start at most
  100000 by its first arrival at 3077. Four other incoming paths,
  the path from 27, and exact infinite-tail constants are checked.
tags: []
sources: []
created: 2026-10-21T07:13:58Z
updated: 2026-10-21T07:13:58Z
---

# theory/g0_cycles/L904_powered_green_transient_obstruction/evidence

[[theory/g0_cycles/L904_powered_green_transient_obstruction/_index|..]]

[[theory/g0_cycles/L904_powered_green_transient_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run `uv run --no-sync python` followed
by this folder's `main.py` path. Default and `--quick` agree. The
input is `assets/transient.json`; the checker uses only Python's
standard library and `tools.Checker`, writes nothing, and normally
finishes in a few seconds. All checks remain active under `python -O`.

For every one of the 50000 positive odd starts at most 100000,
the program follows the literal odd map to one and records any
first arrival at 3077. A repeated value or the 1000-step cap is a
failure, not an incomplete success. The complete list arriving by
a predecessor other than 2051 must equal the four retained rows,
with their exact lengths, exponent sums and last predecessors.
The path from 27 and the root's own entry to one are checked too.

The remaining checks verify the exact rational constants in the
proof. The integral comparison that bounds all starting integers
above 100000, and its extension to all real `s>=3,r>1`, are
mathematical proof steps. The finite classification is not used
as a claim that all positive integers reach one.
