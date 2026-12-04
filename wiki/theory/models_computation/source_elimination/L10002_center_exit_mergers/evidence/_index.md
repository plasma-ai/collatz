---
name: theory/models_computation/source_elimination/L10002_center_exit_mergers/evidence
desc: "Exact replay of eight native original mergers and their infinite residue guards."
tags: []
sources: []
created: "2026-10-28T10:00:00Z"
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10002_center_exit_mergers/evidence

[[theory/models_computation/source_elimination/L10002_center_exit_mergers/_index|..]]

[[theory/models_computation/source_elimination/L10002_center_exit_mergers/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L10002_center_exit_mergers/evidence/main.py

The fixed inputs are the eight integer j values in `assets/originals.json`,
with their claimed clocks. The replay recomputes every native letter, exact
shadow valuation, first floor crossing and first positive constant. At each
claimed meeting it compares both affine coefficients and constants, then
searches every offset |d|<=t for any earlier formal meeting. The largest
terminal clock is 1135. It checks the original price, two members of each
residue guard, and failure of the half guard; the proof supplies the general
guard. Expected runtime is under one minute. The finite compiler excludes
formal equal-clock meetings only; it does not search arbitrary unequal-clock
numeric coincidences.

The default runs the full stated finite check. All mathematical comparisons
are exact integer or rational operations. The Checker records remain active
under `python -O`; failure exits nonzero. These are author checks, not an
independent examination or proof of any unbounded search assertion.
Dependencies are the Python standard library and the repository tools package.
No cached success output is used as evidence.
