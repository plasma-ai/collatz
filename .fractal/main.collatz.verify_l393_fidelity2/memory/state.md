---
name: state
desc: Current mathematical and artifact state of the L393(a)+(b) transcription audit.
tags: []
sources: []
created: 2026-07-31T11:21:31Z
updated: 2026-07-31T11:21:31Z
---

# state

The commissioned audit is complete.  `REPORT.md` gives overall verdict
`transcription-defect`: the Lean fragment itself passes the five mathematical,
kernel, and scope attacks, but the authenticated staging README records stale
SHA-256 values for Pin A `Definitions.lean` and `FakeDiv.lean`.

The verifier-authored carriers are
`scripts/l393_fidelity_reproduction.py`, `scripts/L393AxiomProbe.lean`, and
`scripts/l393_axiom_probe.py`.  The exact commands and fresh outputs are quoted
in `REPORT.md`; the pointer is `RECORD.md`.

The remaining action belongs to the staging-record owner: refresh the two
README hashes (or repin the matching fragment), regenerate `SHA256SUMS`, and
rerun the correspondence audit.  No corpus or kernel source is to be changed by
this verifier.
