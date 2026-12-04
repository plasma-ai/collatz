---
name: theory/models_computation/source_elimination/L10004_changing_center_transport/evidence
desc: "Original-preserving successor-center replay and bounded negative carry after finite crossing."
tags: []
sources: []
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10004_changing_center_transport/evidence

[[theory/models_computation/source_elimination/L10004_changing_center_transport/_index|..]]

[[theory/models_computation/source_elimination/L10004_changing_center_transport/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L10004_changing_center_transport/evidence/main.py

The eight input originals are read from the sibling L10002 evidence asset
`assets/originals.json`. No output from that claim is trusted. Each original
is replayed through 1800 native letters, including 80 actual successor
centers, with exact reduced heights and valuations against its unchanged A.
The negative-carry inequalities are also checked on all 1024 exponents
A=6,10,...,4098 through 2048 letters. The two control cycles are replayed
for 512 letters. Rational comparisons verify the Yu specialization and the
conditional window arithmetic. Integer bit-length bounds used in orbit
checks are deliberately looser than the analytic logarithmic theorem;
they are not numerical substitutes for its proof. Expected runtime is
under one minute.

The default runs the full stated finite check. All mathematical comparisons
are exact integer or rational operations. The Checker records remain active
under `python -O`; failure exits nonzero. These are author checks, not an
independent examination or proof of any unbounded search assertion.
Dependencies are the Python standard library and the repository tools package.
No cached success output is used as evidence.
