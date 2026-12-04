---
name: theory/wall/wallb/d1/L298_floor_word/evidence
desc: |
  Machine evidence for L298: WD0 collapse against orbit truth on
  a fresh battery (with a perturbed-recursion control), WD1
  uniqueness by two independent enumeration methods including the
  full 3,124,550- and 20,030,010-word brutes, the exact funded
  ladder boundary with its slope certificate, WD2 threading
  values, and the WD3 census with all counts. Exact integers
  everywhere. Quick ~1 s, full ~2 min, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:06:41Z
updated: 2026-12-04T02:12:50Z
---

# theory/wall/wallb/d1/L298_floor_word/evidence

[[theory/wall/wallb/d1/L298_floor_word/_index|..]]

[[theory/wall/wallb/d1/L298_floor_word/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/wall/wallb/d1/L298_floor_word/evidence/main.py` (full) or
`uv run --no-sync python wiki/theory/wall/wallb/d1/L298_floor_word/evidence/main.py --quick`; exit 0
with 12 checks (full) / 8 checks (quick) is green. Quick ~1 s;
full ~2 min, dominated by the two exhaustive brutes (all
C(26, 17) = 3,124,550 interior words at (17, 27), all
C(29, 19) = 20,030,010 at (19, 30)) -- the brutes are cheap
enough to re-run and carry no evidentiary weight as bytes.
