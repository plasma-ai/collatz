---
name: theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion/evidence
desc: "Dyadic integer Thue rows, paid shifts, native encodings and complete original-source checks."
tags: []
sources: []
created: 2026-10-29T04:16:06Z
updated: 2026-10-29T04:17:02Z
---

# theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion/evidence

[[theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion/_index|..]]

[[theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion/evidence/main.py|main.py]]: ...

***

The main program checks the dyadic inverse recursion through size 1024,
including direct determinant and matrix-vector checks through size 128.
It tests the three native equal-ratio families and the generic ratios 3/2
and 9/4, and verifies a native 20-step family satisfying Q squared greater
than P while Q cubed is less than P squared.

Six separate finite identity fixtures use a fixed 300-block positive source
for each of the pairs (1,10), (110,1110), and (1 repeated 18 times,10),
at shift 5 in one orientation and shift 17 in the other. The latter retain
an actual preceding 11010 prefix. For each fixture the same source is used
at row sizes 2,8,32,128. Every intermediate shortcut parity, backward
integrality relation, source pair, whole content and terminal recurrence is
checked. The virtual prefix need not be positive; the actual suffix is.
The finite sources in different fixtures are never treated as one infinite
source. The general proof is on the owner's proof page.

Controls include a contracting morphism, the 3x-1 cycle through five,
translated all-odd starts at horizons 12,22,55, the loss of Q squared over P
for a dense 5x+1 pair, and the same ordinary sources 27 and 31 at 22,55,100.

## Execution and limitations

Run `uv run --no-sync python wiki/theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion/evidence/main.py` from the repository root.
This is the full declared finite domain; there is no quick mode.
Python integers and Fraction, plus the project's python-flint dependency,
are used without floating-point decisions. Typical execution is under one
minute. The program uses `tools.Checker` for active checks, including under
`python -O`, and exits nonzero at the first failure. It reads no external
input. Diagnostic JSON is regenerated under `output/` and is not evidence
by itself. The finite checks do not confer independent review or establish
an untested asymptotic statement.
