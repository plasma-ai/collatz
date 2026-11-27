---
name: research/g0_cycles/nonaffine_words/source_selection/evidence
desc: "Exact replay of window constants, complete successor scans, native counterexamples, forcing records and controls."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T10:51:18Z
---

# research/g0_cycles/nonaffine_words/source_selection/evidence

[[research/g0_cycles/nonaffine_words/source_selection/_index|..]]

[[research/g0_cycles/nonaffine_words/source_selection/evidence/main.py|main.py]]: ...

***

From the repository root run:

`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_selection/evidence/main.py`

The default is the full finite check. It takes several minutes on one
thread and can be run under a 4 GiB memory ceiling. Dependencies are the repository Python
environment and a C++17 compiler named `c++` with 128-bit extensions.
The entry point compiles three candidate programs into ignored `output/`.
All final arithmetic is exact integer arithmetic; the finite arc bound
uses certified rational logarithm enclosures. Every failed obligation
exits nonzero, including under Python optimization. No private paths,
cached successes, external solver or network input is required.

Seven literal words are held in `assets/`. Four were sampled within
specified rational clock strips and one of those was subsequently edited.
The other three are count-preserving adjacent edits of the existing
small-weight word. Their exact swap lists and strict witness phase data
are in `assets/certificates.json`; discovery logs are not premises.
The existing pair-floor and small-weight inputs remain in the sibling
`phase_certificates/evidence/assets/`. The prescribed paired word is
reconstructed from the sibling `phase_admission/evidence/util/core.py`.

The checked finite obligations are:

- Literal counts, primitivity, no-half property, native forcing, minimum
  floors, and displayed swap relations.
- Each successor candidate reduction against full brute force on twelve
  small words with variable clocks, followed by complete clock-one
  searches on two long words and all-clock searches on three.
- Weighted witnesses, the local unit witness, the exact pair witness,
  low-pool failures, adaptive cell repairs and actual occupied counts.
- Complete global Schur counts on six long inputs, preserving phase
  multiplicities and paying the original real-height threshold.
- The original period-31202 repeated-window exclusion, six length-20
  raw-strip counts, the 3072-step arc maximum 312, and the conditional
  tail's exact arithmetic constants.
- The actual projected integer graphs at p=1..9, and the explicit
  high integral record with mean forcing one and variable local forcing.
- The 3x-1 cycles through 5 and 17, the 5x+1 cycles through 13 and
  17, the ordinary fixed point, and the native G=5 example with its
  unchanged forcing 3517739852003.

The [[research/g0_cycles/nonaffine_words/source_selection/scans|complete candidate reduction]] is part of the mathematical argument. The claim proofs supply the
infinite deductions from the finite inputs. This replay neither proves
a universal source supplier nor verifies the logarithmic hypothesis of
L11689. All retained standing remains author level.
