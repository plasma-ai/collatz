---
name: harness/README
title: Lot A second-cycle harness
desc: |
  Bounded rerun commands and disjointness notes for the exact Lot A scaling,
  missing-carrier, and evidence-coverage mutation legs.
tags: []
sources: []
created: 2026-07-31T16:35:40Z
updated: 2026-07-31T16:35:40Z
---

# Lot A second-cycle harness

Both legs are standard-library-only and use exact integer arithmetic.

From the repository root, after extracting the commissioned pin into
`.fractal/main.collatz.research.verify_cycle2/tmp/pin`:

```sh
.fractal/main.collatz.research.verify_cycle2/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_cycle2/memory/harness/lot_a_scaling \
  --steps 4096 --max-k 32

.fractal/main.collatz.research.verify_cycle2/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_cycle2/memory/harness/lot_a_docket_presence \
  --artifact-root .fractal/main.collatz.research.verify_cycle2/tmp/pin

.fractal/main.collatz.research.verify_cycle2/tmp/venv/bin/python \
  .fractal/main.collatz.research.verify_cycle2/memory/harness/lot_a_coverage_mutation \
  --artifact-root .fractal/main.collatz.research.verify_cycle2/tmp/pin \
  --scratch-dir .fractal/main.collatz.research.verify_cycle2/tmp \
  --ghost-steps 2000 --census-n 1000000
```

The scaling leg constructs one normalized recurrence and transports it across
all checked moduli; it does not select controls by the author's forward
`F^k` probe. The presence leg first authenticates the page and driver digests,
then scans the complete four-file Lot A tree. Its failing input is a repaired
artifact containing the docketed preamble.
The coverage leg changes the exact-five theorem sentence to false exact-six
prose in a temporary copy and demonstrates that the full author driver still
passes; it is an adversarial mutation audit, not the disjoint reproduction leg.
