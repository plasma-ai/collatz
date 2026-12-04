---
name: theory/models_computation/pair_trace/L6073_stopped_source_atlas/evidence
desc: "Complete finite stopped-source atlases, full incoming guards, paired recurrence and rational-cycle counterfamilies."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:08:37Z
---

# theory/models_computation/pair_trace/L6073_stopped_source_atlas/evidence

[[theory/models_computation/pair_trace/L6073_stopped_source_atlas/_index|..]]

[[theory/models_computation/pair_trace/L6073_stopped_source_atlas/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6073_stopped_source_atlas/evidence/main.py
```

Full and quick modes coincide. The program uses exact integer and
rational arithmetic, the standard library, and the repository checker.
Expected resources are less than one minute and 1 GiB. Required block,
transient, cycle and incoming words are literal inputs in the code.
Every incoming guard and actual parity is replayed; no output file is
read as a success certificate.

For originals 39, 91, 4699 and 27, every lower odd source is followed
until its first exact coefficient contraction. The 10,000-step guard
raises an error on exhaustion; the actual maximum required is 81.
The driver checks the complete atlas sizes, maxima, conditional
deadlines, and the reported first gains. Source 27 additionally uses
the actual completion bound and exclusion of the possible source 29.

Paired transport is checked on both first-block cylinders and both
rational fixed-point controls. Their exact rational companion cycle
and normalized growth identity are verified. The separate positive
finite realizers use \(k=3,30,57,84\) repeated blocks for each type,
with full guards and bounded original completion excess. The
39-symbol/34-symbol witness and \(3x-1,5x+1\) shifted-ceiling failures
are also checked.

All checks survive `python -O`. Generated rational data goes under
ignored `output/` only. Finite source termination does not prove
termination for other sources. The infinite counterfamily argument is
in [companion_limits.md](../companion_limits.md); it varies the
positive source and does not refute a bound at one fixed physical height.
