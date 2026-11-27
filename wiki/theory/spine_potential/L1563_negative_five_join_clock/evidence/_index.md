---
name: theory/spine_potential/L1563_negative_five_join_clock/evidence
desc: Complete exact replay of the 17 and 63 negative-stem certificates, inverse-head boundary examples and hypothesis controls.
tags: []
sources: []
created: 2026-10-28T01:58:00Z
updated: 2026-10-28T02:15:45Z
---

# theory/spine_potential/L1563_negative_five_join_clock/evidence

[[theory/spine_potential/L1563_negative_five_join_clock/_index|..]]

[[theory/spine_potential/L1563_negative_five_join_clock/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/spine_potential/L1563_negative_five_join_clock/evidence/main.py`.
The default and `--quick` invocations check the same complete finite
certificate; it is small. `assets/shadow_paths.json` contains all 63
paths forced by the proved bound, including the 17 one-extra inputs.
The checker regenerates the input set, verifies every native transition
and terminal cycle, and computes the surviving stems. Missing inputs,
invalid transitions and unfinished paths fail the check.

Additional checks replay both paid inverse families, the three-extra-odd
repair, their exact odd counts and original heights, and counterexamples
to dropping the stated hypotheses. These examples calibrate the analytic classification; they
do not replace its universal proof. The code uses explicit checks and
has the same obligations under Python optimization.
