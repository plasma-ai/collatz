---
name: research/g0_cycles/nonaffine_words/antiperiod_admission/evidence
desc: "Portable exact replay for antiperiod cancellation, quotient admission, native basin returns and the many-loop limitation."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T19:34:04Z
---

# research/g0_cycles/nonaffine_words/antiperiod_admission/evidence

[[research/g0_cycles/nonaffine_words/antiperiod_admission/_index|..]]

[[research/g0_cycles/nonaffine_words/antiperiod_admission/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/antiperiod_admission/evidence/main.py
```

The full default run uses exact Python integers and Fractions, the shared
Checker, and explicit failure exceptions that remain active under -O.
It writes disposable summaries only to ignored `output/`. It needs the
repository Python environment and no PDF, network access or private paths.

## Checked clauses and inputs

- The explicit (6,11) full-E collision, complete conductor, terminal
  decoder failure and every edge of its folded transient.
- Every anchor of twelve named source/control cycles, at all eight
  signed states and the six distinct exponent pairs with 64 odd carries
  each. Counts are pinned per source, and the exact large-prime useful
  return is checked. Traces cap at 20000 steps or height 2^512; caps are
  unclassified. These are finite domains, not coverage theorems.
- All state rows and the fixed single-loop parameter tests, full
  conductors, original primitive markers, all equal-half cuts, exact
  normalization and 121 coalescence.
- Whole-word reanchoring at every phase and eight states of four
  explicit sources. All accepted targets must be source rotations.
- The four-term quotient identity on the listed triples, complete
  conductor equality, exact integer constants for the infinite
  exponential-versus-power proof, and the literal many-loop controls.
  The largest control has primitive period 31202 and a normalized
  minimum above 29408162; its two seed merges and failed half decoders
  are checked without a discovery search.

The only data file is `assets/native29_sources.json`, containing the
two exact period-41 words retained in the signed-carry evidence's
`carry_sources.json`. Their literal phases and conductors are recomputed.
All other words and loop lists are given explicitly by the scripts and
the mathematical pages. No saved success output is used as an input.

The entry point performs a linear prefix-function primitive-period
check and a sliding half-clock scan on the large word; it does not
enumerate rotations of that word. Orbit histories are bounded by the
stated finite caps. A typical full run takes several seconds.

## Logical connection and limits

[[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_index|The family theorem]]
contains the general affine, primitive-cut and unbounded-scale proofs.
[[theory/g0_cycles/L11669_conditional_single_loop_exclusion/_index|The conditional exclusion]]
contains the infinite induction and explicitly imports the logarithmic
estimate and retained ordinary period floor. The executable neither
proves Rhin's theorem nor replays that separate finite ordinary floor.
[[theory/g0_cycles/L11670_single_phase_conductor_invariant/_index|The conductor invariant]]
is proved for unbounded coefficients by a gcd argument, not by the
finite bank. All three claims are author-recorded only.

The [[research/g0_cycles/nonaffine_words/antiperiod_admission/_index|source-coverage sketch]]
retains both ordinary gaps. No successful native return, cap, source
rotation or rational high-minimum example resolves either gap.
