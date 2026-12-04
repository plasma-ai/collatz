---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/evidence
title: "Exact evidence for ordinary-error carries"
desc: "Reconstructs source-only carry returns, supplied-pair optima, primitive singular support, control domains, and precisely bounded parity-code tests."
created: 2026-10-28T09:37:00Z
updated: 2026-10-28T09:50:53Z
---

# Exact evidence for ordinary-error carries

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/evidence/main.py|main.py]]: ...

***

From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/carry_collars/evidence/main.py

The default runs every retained check; `--details` prints reconstructed
certificate details. Arithmetic is integer or exact Fraction. Expected
runtime is seconds to a few minutes. The code uses the retained
finite-word and height helpers at
`wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/evidence/util/arithmetic.py`,
loaded by repository-relative position. Exact inputs are embedded in
`util/certificates.py` and `util/support.py`; no discovery logs or
private paths are read.

Coverage is the source-only first success at offset 10289, the entire
specified radius at offset 71 and the four native controls, the
terminal control, fixed offset-13 and offset-235 collar certificates,
the supplied-pair all-scale optima, the primitive singular word,
signed normalization, and additive period-change witnesses. The parity
code leg tests all 65536 rules of window four at speed one and all
65536 window-three pairs at speed two, on integer inputs -60 through
60, with the separate -3 through 3 prefilter count retained.

Every failed obligation exits nonzero even under Python -O. These are
author checks, not independent verification. Finite tests establish
only their stated domains; the all-scale carry and minimax conclusions
use L9590 and L9593's written proofs. No unit-source nonemptiness theorem
or all-window code classification is certified.
