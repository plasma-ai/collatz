---
name: theory/spine_potential/L606_halving_realizer_correctness/derivation/evidence
desc: |
  Four independent implementations behind the halving realizer:
  main.py rebuilds both transition tables from the arithmetic law,
  byte-compares the filed presentation, and checks predicates P0-P7;
  the util legs audit the strict 9-state sequential machine against
  the tables as printed in derivation.md, replay schedule-driven
  composite tape dynamics on words alone, and re-verify the raw
  relation from the printed definitions with splits enumerated at
  every position. Exact arithmetic throughout.
tags: []
sources: []
created: 2026-07-31T16:54:29Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L606_halving_realizer_correctness/derivation/evidence

[[theory/spine_potential/L606_halving_realizer_correctness/derivation/_index|..]]

[[theory/spine_potential/L606_halving_realizer_correctness/derivation/evidence/main.py|main.py]]: ...

***

The four legs share no code: `main.py` and the three checkers under
`util/` (`strict_sequential_audit.py`, `tape_dynamics.py`,
`resolve_recheck.py`) each rebuild the doubling and halving machines
from the stated arithmetic law or the printed definitions in
`derivation.md` and must exit 0 with every armed mutation control
fired. Exhaustive small ranges, banded mantissas, structured integers
to 1024 bits, and shortcut-orbit positions supply the samples; every
verdict-determining comparison is an exact integer or `Fraction`
identity.
