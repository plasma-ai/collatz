---
name: state
desc: Current delivered state of the Tschakaloff verification commission.
tags: [verification]
sources: []
created: 2026-07-30T14:17:22Z
updated: 2026-07-30T14:17:22Z
---

# state

The Tschakaloff AP-ramp seed candidate proof has a complete non-author
verification report at `.fractal/main.collatz.verify_tschakaloff/REPORT.md`.
The report's closing verdict records survival of the full attack docket, while
retaining candidate-only, tier-0, and novelty-unresolved fences.

The structurally disjoint keeper leg is
`.fractal/main.collatz.verify_tschakaloff/harness/verify_tschakaloff.py`;
its rerun and three deliberate failing inputs are documented in the adjacent
`harness/README.md`. `RECORD.md` points to all verdict-bearing surfaces.

The attached report audit is recorded in `audits.md`. It reran the keeper from
fresh scratch, reproduced the report's output byte for byte, and confirmed
that all three named false inputs trigger their advertised failures.

No mathematical artifact in `math/`, `wiki/`, or `helm/` is modified.
