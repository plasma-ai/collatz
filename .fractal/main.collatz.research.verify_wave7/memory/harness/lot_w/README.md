---
name: harness/lot_w/README
desc: Exact local-certificate and parity-cylinder verifier for WSTAR.
tags: [verification]
sources: []
created: 2026-07-31T23:59:00Z
updated: 2026-08-01T00:21:08Z
---

# harness/lot_w/README

Run from the repository root:

`PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.research.verify_wave7/memory/harness/lot_w/verify_wstar.py --passes 6 --cylinder-depth 9`

The expected-failing mutation is:

`PYTHONDONTWRITEBYTECODE=1 python3 .fractal/main.collatz.research.verify_wave7/memory/harness/lot_w/verify_wstar.py --passes 6 --cylinder-depth 9 --mutate-short-guard`

The driver uses Python integers only.  Unlike the frozen author's global
right-to-left suffix-maximum scan of a built prefix, it checks local next-guard
certificates and constructs the parity-vector inverse by enumerating residues.
