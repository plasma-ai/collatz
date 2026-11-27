---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/numerical_completion
title: "Numerical-completion evidence"
desc: "Shared exact arithmetic for L12436-L12440 and reproducible finite tests of the remaining coupled-wait construction."
tags: []
sources: []
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:24:54Z
---

# Numerical-completion evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/numerical_completion/main.py|main.py]]: ...

***

This home supplies the common exact routines used by L12436-L12440.
Each claim has its own `evidence/main.py` for its statement and an
evidence index declaring its scope. `util/core.py` holds the fixed
packet constants and literal affine arithmetic; `util/mass.py` the
conditioned frontier with a rigorous tail bound; `util/separation.py`
the rational logarithm verifier; and `util/languages.py` the complete
native block closure and final-wait exponent lifts. Witnesses needed
by a claim live in that claim's `evidence/assets/` directory.

The local `main.py` checks the research diagnostics, separately from
those exact claim entry points. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/numerical_completion/main.py
```

It checks the actual R320/Q112 and R320/Q2 mergers with their
different clocks and nonzero physical defect parts; 200 deterministic
conditional-admission comparisons; the R=2^h within-reserve controls
for h=8,16,32,64,128; the native high merger for even h=8,16,32,64;
the R22/Q20 numerical merger; the exact zero-shadow donor R-14; and
the complete first smaller-input meeting for 27.

It certifies the full original-scale prefixes for the 133 canonical
Q=R-2d, 1<=d<=200, and the 960 scaled donors at r=1,...,24 with
sixty parity-compatible constant choices per scale. Its no-match
tail check is explicitly limited to 1600 equal tail clocks and the
negative-five types. The actual first-crossing diagnostics cover
canonical R<=4000 and R<=200000 at their declared scopes.

The two-wait diagnostic tests all first waits r=0,...,12 after
every native cycle prefix at j* and j*+2^256, every admitted first
O run, and then the complete unrestricted final wait. It checks
1310 and 3414 middle states. It does not assert completeness for
the first wait or for unrestricted multi-wait completion.

All arithmetic relevant to conclusions is exact. The shared
`tools.Checker` and Python standard library are the only dependencies;
checks remain active with `python -O`. Runtime is ordinarily under
a minute, with at most 4 GiB memory allowed. No cached output is
read, no generated output is required, and explicit guards fail the
run when a promised finite closure has not completed. A diagnostic
passing does not change the author standing of the linked arguments.
