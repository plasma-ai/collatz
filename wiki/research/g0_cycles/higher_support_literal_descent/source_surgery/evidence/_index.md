---
name: research/g0_cycles/higher_support_literal_descent/source_surgery/evidence
desc: "Exact replay of sixteen full native cells, affine certificates, exchange bounds, primitive paths and support controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:09:20Z
---

# research/g0_cycles/higher_support_literal_descent/source_surgery/evidence

[[research/g0_cycles/higher_support_literal_descent/source_surgery/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_surgery/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_surgery/evidence/main.py`.
The full check takes minutes, uses exact integers and Fraction arithmetic,
writes no files, and exits nonzero on any failed obligation. It uses the
shared Checker; no check disappears under Python optimization. It does not
compile Lean or read a scratch directory. These are author checks, not
independent verification.

The inputs in `assets/cells.json` specify sixteen source/native-grid cells
and the complete lower-target word lists. `paths.json` specifies the source
words, algorithm parameters and accepted path witnesses. The checker
recomputes both the complete finite carry matching and those source-driven
paths, rather than treating stored counts or returned words as success.
The half-word enumeration covers up to binary length 32 and the small
controls are also checked by positive exponent compositions.

`certificates.json` retains the full source/target phases, coefficient states
and four-source-phase relations. Every edge, exact parity, coefficient seam,
conductor and primitive rank is checked directly. `width_exceptions.json`
retains the three exceptional cells and their complete odd-cut numerator
lists; all 68833 positive cells below A=1024 are recomputed. The unbounded
part is the qualified written logarithmic argument, not a computation.
`complements.json` supplies the twelve literal complementary controls.
`adaptive.json` supplies the exact minimum-support target witnesses.

The entry point also verifies the all-prime ring counterexample, the
complete eight-target common-H exclusion, the all-exponent fifteen-state
graph, every binary exchange middle through length twelve for m=3 and 5,
and all 29 declared lower-target pairs at every cyclic cut for the native
support bound. The nine check groups report distinct mathematical
obligations, not a count of low-level assertions.

The helpers under `util/` contain only mathematical construction and replay
code. They import each other from this tree. The written universal proofs
and the full-L526 nonemptiness gap are linked from the owning research page;
finite exact success does not close that gap.
