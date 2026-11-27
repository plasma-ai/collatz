---
name: research/g0_cycles/paired_input_cylinders/window_lifts/evidence
desc: "Exact graph and conductor tests, confined-choice checks, literal controls, and reconstruction of the retained cyclic integer-window witness."
tags: []
sources: []
created: 2026-10-30T12:55:00Z
updated: 2026-10-30T13:05:27Z
---

# research/g0_cycles/paired_input_cylinders/window_lifts/evidence

[[research/g0_cycles/paired_input_cylinders/window_lifts/_index|..]]

[[research/g0_cycles/paired_input_cylinders/window_lifts/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/paired_input_cylinders/window_lifts/evidence/main.py
```

Both default and `--quick` run the same full declared domain. Python
integer and rational arithmetic check all retained obligations; the
entry point uses `tools.Checker`, and failed guards raise under
optimized execution. The implementation needs the repository environment,
its standard library, and the parent calibration helper. Runtime is
normally tens of seconds and memory below one GiB. It writes only to
ignored `output/`.

The calculation covers:

- The full-conductor lift and gcd identities for every word through
  seven blocks at depths 1,2,3: 9837 cases, including repeated contexts
  and negative conductors.
- Every candidate graph edge through depth six, with 531441 vertices
  and 1594323 candidate edges at the last depth. Only the base loop
  survives cycle pruning. The positive longest paths are
  0,2,2,4,5,6. This is the finite first test of open L13063.
- The exact forcing-range, shorter-window projection and fixed-context
  expansion controls stated in L13063's argument.
- Every word through eight blocks for the rotation identities, 9840
  cases, and 2000 seeded two-arc comparisons. The guarded rational
  word is rebuilt, with its reduced denominator and rotation differences.
- All 512 confined-choice words at thirteen macro steps, three choices
  each at 32,64,128,512,1024 steps, and the integer power comparisons
  used in the count lower bound.
- The 193361-letter witness in `assets/window_word.txt`: cyclic factor
  uniqueness, exact contraction, certified drift strip, all chosen
  CRT roots, both literal windows, distinctness, the sub-$B^{15}$ height,
  and all overlap quotients. The word is the exact mathematical input;
  no checksum or cached success is substituted for its properties.
- All-phase cylinder minima through N28 and direct actual-input minima
  through N12, recomputed with the parent helper. The eight native
  controls recompute their own recurrences: 3x-1 through 5 and 17,
  5x+1 through 13 and 17, the positive base and negative ordinary
  cycles through -1,-5,-17. Only the positive base is cyclically paired.
- The complete block-word sample of masses 12 through 46. Exact power
  comparisons give totals 0,6,36 below the three stated input thresholds.

The retained symbolic witness was selected by a greedy search and is
checked independently of that search. Its integers are regenerated from
its contexts, so no large output array is an input. The evidence is
shared by L13062, L13063 and the supporting research pages. No independent
verification, universal nilpotence, or whole-branch exclusion is claimed.
