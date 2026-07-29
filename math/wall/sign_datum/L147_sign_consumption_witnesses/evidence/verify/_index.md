---
name: wall/sign_datum/L147_sign_consumption_witnesses/evidence/verify
desc: |
  Independent second verification route for L147: the campaign's
  rotation sweep (cycle inventories rebuilt from orbit scans, the
  side law with rho > 0 and E >= r certified at every rotation of
  every found cycle), the by-tops window sweep past the main
  suite's boxes (all root partial extractions), and the own-design
  root-extraction invariance of (2^E v_0, rho) with rho a
  word-only oracle. Shares no code with main.py; same law
  (deterministic, exact arithmetic, exit 0).
tags: []
sources: []
created: 2026-07-24T01:50:00Z
updated: 2026-07-24T01:50:00Z
---

# wall/sign_datum/L147_sign_consumption_witnesses/evidence/verify

[[wall/sign_datum/L147_sign_consumption_witnesses/evidence/_index|..]]

[[wall/sign_datum/L147_sign_consumption_witnesses/evidence/verify/main.py|main.py]]: Three
adopted campaign legs, exact integer arithmetic only, sharing no
code with ../main.py: a rotation sweep rebuilding cycle inventories
from orbit scans (not pinned lists) and certifying the side law
x0(2^E - q^r) = c*rho with rho > 0 and E >= r at every rotation of
every found cycle; a by-tops window sweep pushing the plus-side
window past the main suite's boxes; and an own-design
root-extraction invariance leg with rho as a word-only, sigma_0-free
oracle, so (2^E v_0, rho) is constant on every root-extraction
class. The quick gate trims sweep bounds.

***

`main.py` preserves the verification campaign's surviving attack
legs runnable, adopted under the anatomy's second-route provision:
the rotation sweep re-derives the cycle side law from orbit scans
rather than this page's pinned displays, the by-tops sweep pushes
the plus-side window past the main suite's boxes, and the
root-extraction invariance leg re-derives the window through
L146's statement (rho as a word-only, sigma_0-free oracle) instead
of the main suite's direct comparison. Run it exactly like a main
evidence leg: `--quick` (~0.05 s) or full (~3 s); exit 0 = green.
It is a frozen verification record: the per-commit battery runs
the claim's primary `main.py` only, and this leg re-runs at the
ceremonies that touch this claim.
