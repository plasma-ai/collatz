---
name: theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/evidence
desc: "Exact logarithm intervals, coefficient reduction and the complete finite RF congruence box."
tags: []
sources: []
created: 2026-10-29T03:49:08Z
updated: 2026-10-29T03:49:08Z
---

# theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/evidence

[[theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/_index|..]]

[[theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/evidence/main.py

The default run is complete; no quick mode is offered. Expected runtime is
a few seconds. The shared Checker invokes `util/rf_certificate.py` under
optimized Python, whose explicit guards remain active. It rebuilds all
log intervals, verifies each continued-fraction step, checks the 316 distinct
ordered exponent pairs for n <= 2*10^20, and excludes every one of the
884000 tuples in the enlarged congruence box. It also verifies the coarse
numerical logarithm bounds used in the proof. There are no external inputs.

The output records the convergent and certified lower bound for each pair,
the complete box's maximum valuation 20, and maximum margin -189. It is
written to ignored `output/rf_certificate.json`; rerunning the program,
not reading that output, is the verification command.

These checks do not prove the source theorem, the symbolic reduction to
this finite computation, actual orbit realization or L526. The
[[theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/_proof|conditional proof]]
states the mathematical bridge and its author standing.
