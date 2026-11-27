---
name: theory/g0_cycles/L2050_constant_height_one_reversal_exclusion/evidence
desc: "Executable exact author evidence for L2050."
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:24:46Z
---

# theory/g0_cycles/L2050_constant_height_one_reversal_exclusion/evidence

[[theory/g0_cycles/L2050_constant_height_one_reversal_exclusion/_index|..]]

[[theory/g0_cycles/L2050_constant_height_one_reversal_exclusion/evidence/main.py|main.py]]: ...

***

The proof-bearing finite checks cover every 1<=t<400 and t<=a<2t,
then all 126 and 5005 positive compositions in the two surviving cells.
The exact integer tail base is checked. Additional tests check 175 rational
paired returns, the literal forcing-59 and forcing-337 controls, the seven
mandatory signed/multiplier controls, and the local H=3 reversal
(213,35) to the relabeled pair (53,5). These samples test identities, not
an unbounded class by enumeration. Shared word routines live in L2051's
`evidence/util/words.py`; the scalar exclusion itself does not depend on
L2051. Runtime is seconds on an ordinary workstation; no external solver is used.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2050_constant_height_one_reversal_exclusion/evidence/main.py
```

The entry point uses the shared `tools.Checker`; every required arithmetic
guard remains active under `python -O`. It has no reduced mode. Exact integers
and `fractions.Fraction` decide all comparisons. Decimal output is explanatory.
The checks are author evidence, not independent verification of the proof.
