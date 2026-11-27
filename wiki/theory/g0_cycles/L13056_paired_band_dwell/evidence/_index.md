---
name: theory/g0_cycles/L13056_paired_band_dwell/evidence
desc: "Exact all-input band covers, sharp-cylinder replay, growing critical-band windows, and native controls."
tags: []
sources: []
created: 2026-10-30T05:20:00Z
updated: 2026-10-30T05:22:55Z
---

# theory/g0_cycles/L13056_paired_band_dwell/evidence

[[theory/g0_cycles/L13056_paired_band_dwell/_index|..]]

[[theory/g0_cycles/L13056_paired_band_dwell/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L13056_paired_band_dwell/evidence/main.py
```

Both the default and `--quick` run the same full check, in seconds using
exact Python integers and `Fraction`. The band cover uses all four initial
phases and all positive odd inputs greater than one. Its interval
operations range over unbounded integer classes and discard a class only
when its exact interval intersection is empty. It closes at depths
7, 10 and 41 for the ratios $2$, $9/4$ and $5/2$.

The code reconstructs the sharp forty-row cylinder, replays three of its
integer lifts, and retains the base as a nonclosing negative control when
input one is allowed. It constructs minimum-rooted $8/3$ windows at
lengths 1, 4, 16, 40, 41, 96, 256 and 1024, replaying every actual
valuation and state. Eight signed, multiplier-five and base controls use
their native recurrences. An independent description of the grammar is
compared with the automaton on all 2046 binary words through length ten.
A second author implementation recomputes the $5/2$ cover using rational
affine lines, the run predicate directly, and native residue lifting
instead of modular inversion. It agrees at every depth and on the
complete sharp cylinder. This is an author arithmetic cross-check, not
fresh-context independent review.

Every failed check raises or returns a nonzero exit, including under
`python -O`. Regenerated output goes under ignored `output/`; the checker
reads no cached census or private artifact. The finite cover reaches its
all-input conclusion through the induction in the owning proof. The
arbitrary-length construction is proved there, rather than inferred from
the finite replay. These are author checks, not independent verification.
