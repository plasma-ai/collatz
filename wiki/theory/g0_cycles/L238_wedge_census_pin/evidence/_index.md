---
name: theory/g0_cycles/L238_wedge_census_pin/evidence
desc: |
  Evidence for L238: both frozen census implementations re-run in
  full inside output/ -- route4_exact.py (implementation #1,
  D1/D2-repaired; regenerated census byte-identical to the pinned
  sha256 of the artifact of record) and census_third.py
  (implementation #3, independent code path; kill-test GREEN
  banner) -- plus wrapper pins of the per-m counts, the 20,665
  total, the seven exact m = 92 (K, A) pairs, and the U-band gap
  bar. ~7-8 min; exit 0 = green.
tags: []
sources: []
created: 2026-07-24T07:19:11Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L238_wedge_census_pin/evidence

[[theory/g0_cycles/L238_wedge_census_pin/_index|..]]

[[theory/g0_cycles/L238_wedge_census_pin/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L238_wedge_census_pin/evidence/main.py`; exit 0 = green. The wrapper re-runs both
frozen census implementations from `util/` on copies inside
`output/` (each leg writes its JSON next to itself): implementation
#1 must exit 0 with its regenerated `route4_census.json`
byte-identical (sha256) to the pinned artifact of record, after
which the verified regeneration stands in for the frozen upstream
artifact implementation #3 reads; implementation #3 must exit 0
with its kill-test GREEN banner. The wrapper then independently
pins the per-m counts, the 20,665 total, the seven exact m = 92
(K, A) pairs of the statement, and the U-band gap bar > 1e-3, and
deletes the staged run tree on success, leaving a run summary. The
`util/` scripts are maintained, never re-derived, per the corpus law;
provenance is the origin commit. Both legs run unseeded
self-tests, so stdout is not byte-reproducible; conclusions and
the census bytes are. The census digest in `main.py` stays: it is
the only identity of the ~7 MB artifact of record, which the
repository does not hold, and the claim is the pin of that object.
