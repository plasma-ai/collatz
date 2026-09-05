---
name: theory/spine_potential/L690_keyhole_ladder_rigidity/evidence
desc: |
  Dispatcher running the rigidity lead's exhaustive certificates: the
  single-rung fiber law and the ladder-rigidity interval over full residue
  rings, with the planted-mutation audit failing closed.
tags: []
sources: []
created: 2026-07-31T16:55:23Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L690_keyhole_ladder_rigidity/evidence

[[theory/spine_potential/L690_keyhole_ladder_rigidity/_index|..]]

[[theory/spine_potential/L690_keyhole_ladder_rigidity/evidence/main.py|main.py]]: ...

***

`main.py` is a stdlib-only dispatcher: it resolves the repository root by
walking up to `collatz/lemmas.md` and runs, in place with real exit codes, the
rigidity lead's `main.py` (the exhaustive certificate) and
`mutation_audit.py` (which must fail closed). The claim's machine checks
live with the lead; this row cites and executes them, never duplicates them.
