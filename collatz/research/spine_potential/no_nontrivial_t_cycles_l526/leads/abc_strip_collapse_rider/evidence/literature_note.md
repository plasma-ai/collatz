---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/abc_strip_collapse_rider/evidence/literature_note
title: Primary-source scope audit
desc: |
  Scope audit of the refereed abc-to-Collatz conditional against its
  primary TeX source: the theorem covers the all-but-one-odd
  finite-sequence stratum with a non-effective cutoff and does not
  state the all-cell strip inequality.
tags: []
sources: []
created: 2026-07-30T03:29:55Z
updated: 2026-07-30T03:32:21Z
---

# Primary-source scope audit

Current arXiv source `2306.15284v2` (revised 2025-10-21) was downloaded as data
and not compiled.  Its SHA-256 is recorded under `literature/SHA256.txt`.

The source phrases abc as finiteness of exceptional triples for each epsilon.
Its Theorem 2.1 obtains a constant \(K(\epsilon)>0\) for the restricted
all-but-one-odd finite-sequence family.  The proof constructs that constant
using a cutoff beyond the finite exceptional set and a minimum over the
remaining finite range.  No effective cutoff or numerical \(K(\epsilon)\) is
provided.  This independently confirms that ordinary abc does not make the
survey's \(K\)-kill range explicit.

The source does not state an all-cycle-cell inequality in the variables
\((A,K,\Delta,T)\).  Thus Rozier is a primary-source anchor for the conditional
genre and for the restricted near-circuit stratum, but not a published warrant
for the exact strip lemma derived in `proof_audit.md`.
