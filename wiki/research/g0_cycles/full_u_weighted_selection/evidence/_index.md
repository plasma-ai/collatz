---
name: research/g0_cycles/full_u_weighted_selection/evidence
desc: "Re-runnable author controls for all-root weighted bounds, the twisted seam, near-square transfers, complete signed corrections and wider target comparisons."
tags: []
sources: []
created: 2026-10-28T16:25:57Z
updated: 2026-10-29T05:35:49Z
---

# research/g0_cycles/full_u_weighted_selection/evidence

[[research/g0_cycles/full_u_weighted_selection/_index|..]]

[[research/g0_cycles/full_u_weighted_selection/evidence/circuit_controls/_index|circuit_controls/]]: Exact block-lattice, local CRT, finite-threshold and compressed large-minimum context certificates.

[[research/g0_cycles/full_u_weighted_selection/evidence/context_controls/_index|context_controls/]]: Exact 31202-letter full-U source at a positive near cell and its purely contextual and fully normalized all-root repairs.

[[research/g0_cycles/full_u_weighted_selection/evidence/main.py|main.py]]: ...

[[research/g0_cycles/full_u_weighted_selection/evidence/produce.py|produce.py]]: ...

[[research/g0_cycles/full_u_weighted_selection/evidence/resonant_controls/_index|resonant_controls/]]: Exact simultaneous-image, constant-block graph, resonant-order and clock-repair controls for the scoped selection arguments.

***

From the repository root run

```sh
uv run --no-sync python -O wiki/research/g0_cycles/full_u_weighted_selection/evidence/main.py
```

The default is the full exact check, expected to take a few minutes and
less than 2 GiB. It uses the standard library, gmpy2 and the repository Checker/parser,
writes no files, and has active failure checks under Python optimization.
The scope is finite author evidence, not an independent review or an
ordinary-unit supplier.

`assets/source_controls.json` contains 45 retained source evaluations,
including rotations and the named small, full-U and 82-letter stress controls.
The driver checks actual-forcing closure, the full-U scope where specified,
the twisted seam at every root, and every surviving root of each weighted
envelope. The retained two-sided-envelope implementation is in
`util/envelopes.py`. This reuses author inputs and formulas; it does not
regrade their standing. The forcing-125/251 empty-half-cell exclusions
remain with L2113, rather than being inferred from this source replay.

`assets/weighted_repairs.json` keeps four complete words and explicit
smooth-weighted and positive-sum certificates. Their stored numeric fields
are compared with recomputed fractions, not trusted as results. Weighted
exponents outside the stated finite certificates are not exhausted.

`assets/modular_collision.json` preserves a complete half-residue collision
word with full U and a strict physical cut. `assets/nonzero_height.json`
preserves a full-U word with no zero-height phase. Both are rechecked from
their defining closed sums, with their missing ordinary S retained in scope.

`assets/signed_corrections.json` retains the complete forcing-2617 source
and 46 boxed target paths. A fresh composition/shift enumeration is compared
with the full target set, and all signed correction equations are replayed.
`assets/shorter_cycles.json` contains two actual changed-forcing cycles and
their incompatible half clocks. The 109 adjacent-transfer check uses the
complete existing word at
`wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json`;
none of that claim's noncomputational result is a premise of this test.

The complete new 612-letter witnesses belong to the separate evidence owners
of L2722, L2723 and L2725. The small explicit seam witness belongs to L2724.
Those entry points check their respective claims; this driver does not
silently stand in for them.

`util/affine_forms.py` recomputes all minimum-root intervals for specified
fully normalized forms. `util/continuations.py` checks the displayed
all-root repairs of L2722, L2723 and L2725, and implements the complete
positive-triple decision with the proved smooth-modulus range. It checks
the small range counterexample and reconstructs L2726's positive repair
from its complete word. L2726's all-weight tails and its own all-root
repairs have their separate entry point; this driver does not duplicate it.

`util/strand_flips.py` checks the exact switched-strand numerator identity
and the fixed-root, at-most-two-interval tests on the three large words.
It uses their existing claim inputs and the occupied forcing-2617 control
already retained here. The occupied binary-profile result is compared
with a separate exhaustive enumeration, and all 46 signed seam shifts
are recomputed. None of these controls supplies ordinary S or a universal
legal periodic target.

`util/source_tests.py` checks the complete small source cell and half-cell
period classifications, a literal legal-chain counterexample, and the
exact aggregate valuation totals on the four existing 612-letter claim
inputs. Histogram counts use every positive-triple presentation, including
repeated indices; they do not assume independent residues.

`assets/odd_793.json` is the literal larger all-odd full-U word. A complete
binary residue test excludes every positive (2,1,1) triple, and direct
cyclic reconstruction checks its mixed form at all 59 surviving roots.
The absolute-mass sufficient bound is recomputed too.
`assets/quotient_repairs.json` holds two further complete words and their
selected physical coefficients, with every root checked. These are retained
examples, not a replay of a stochastic search or an exhaustive source census.
The positive-triple obstruction at half cell (82,130) and the infinite
one-exception family have separate evidence owners, L2728 and L2729.

The separate [context-control entry point](context_controls/_index.md)
checks the exact 31202-letter positive near-cell source, its complete U
path and two all-root S-difference certificates. This directory's main driver
runs it and propagates any failure; it can also be run on its own.
The two-block local-window controls and literal prefix constants belong to
[[theory/g0_cycles/L11056_local_context_minimum/evidence/_index|L11056's evidence]].
Both drivers distinguish finite rational inputs from ordinary admission.

## Optional discovery

`produce.py` performs exact U-path segment replacement, compatible fixed-edge
relocation and physical rotation. Its initial word may be a raw list or a
JSON object with a `word` member. It takes an explicit output path; use the
ignored `output/` directory or other working storage. For example, after
creating `output/`, run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/full_u_weighted_selection/evidence/produce.py wiki/theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/evidence/assets/word.json wiki/research/g0_cycles/full_u_weighted_selection/evidence/output/candidate.json --steps 100 --seconds 30 --L 6 --H 12 --U 4000 --expanded
```

The `--expanded` objective uses physical, P and S differences and positive
physical pairs. Float acceptance ranks proposals; exact arithmetic evaluates
them. Finite state limits, zero-U omission and stochastic proposal choice
give no coverage theorem. Output is written only upon strict improvement;
no output does not mean no source exists. The search is optional and its
runtime/memory depend on the chosen graph and segment length. Use a resource
ceiling for large settings. A retained candidate must pass a direct exact
checker before being used as evidence.
