---
name: harness/lot_e/README
desc: Closed-form seed-boundary and all-ones refuter for BUNDLE.
tags: [verification]
sources: []
created: 2026-07-31T23:59:00Z
updated: 2026-08-01T00:21:08Z
---

# harness/lot_e/README

Run from the repository root:

`PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.research.verify_wave7/memory/harness/lot_e/verify_bundle.py --depth 24`

Expected-failing input:

`PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.research.verify_wave7/memory/harness/lot_e/verify_bundle.py --depth 24 --accept-lock-as-positive`

The author routes enumerate seeds through the transition automaton or compute
pins by Euclidean division.  This leg uses the closed identities
`C_N(1^N)=3^N-2^N` and `A_N=3^N`, plus the one-step seed-2 boundary; it shares
neither enumeration primitive.
