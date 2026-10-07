---
name: theory/g0_cycles/L575_corner_deviation_gap_fence/evidence
desc: |
  Three-leg machine-evidence aggregate for L575: the fence laws,
  repaired cell translation, caps and vacuity verdicts; a separate
  integer re-derivation of the caps and regression witness; and the
  maintained first-deviation cap check. All three legs must pass.
  The aggregate rejects optimized Python and removes PYTHONOPTIMIZE
  from child environments so the first-deviation leg's assertions run.
tags: []
sources: []
created: 2026-07-29T13:37:02Z
updated: 2026-10-07T22:38:49Z
---

# theory/g0_cycles/L575_corner_deviation_gap_fence/evidence

[[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|..]]

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/first_deviation_cap/_index|first_deviation_cap/]]: Exact-integer certification of clause (ii)'s first-deviation cap:
the corner window [t_0+1, X*] is a strict sub-octave (2^73 < t_0 <
X* < 2^74), no window integer has v_2(n+1) = 73, s_1 = 72 pins
n = 3*2^72 - 1 uniquely, and the m = 1 gap inequality propagates
the cap to the unconditional s_2 <= 186 ceiling (self-anchored on
the filed 114-at-26 and superseded 190-at-74 rows).

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/_index|verify/]]: Independent verification instruments for L575: main.py contains the
adversarial harness, frozen-pin author rerun, and planted controls;
statement_strength_attack.py tests statement strength. report.md records
the joint four-claim assessment against its frozen revision. These
instruments assess that revision; corner_rescope/ holds the separate
independent assessment of the repaired subject.

***

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/main.py
```

Exit 0 means all three legs passed:

- `util/gap_bound.py` brute-forces the letter/run laws, sweeps the repaired
  cell translation, checks the predecessor witness outside its fence, and
  checks the caps s_2 <= 114 / 190 (190 is the superseded all-levels cap,
  still true; the cap of record, s_2 <= 186, is the first-deviation leg's),
  the s_1 >= 49 band, the h <= 138 comb cap, and the L573/L574 vacuity
  verdicts (15 checks).
- `util/independent_caps.py` re-derives every cap in pure integer arithmetic
  with no shared code and checks the witness that the superseded iterated
  bound is not an element upper bound (13 checks).
- `first_deviation_cap/main.py` checks the maintained corner-window
  first-deviation cap with bare `assert`. The aggregate refuses optimized
  Python and removes `PYTHONOPTIMIZE` from child environments to keep these
  assertions active; a standalone run also requires unoptimized Python.

`assets/frozen_subject/` retains the claim folder as it stood on
2026-07-30, at its paths of that day under `math/` (the pages with a `.txt`
suffix, so that they are not read as live wiki pages), taken from the history
on 2026-10-03 while it held those bytes; `verify/main.py`'s author-rerun leg
runs the frozen entry point from this copy.
