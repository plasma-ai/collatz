---
name: mint_stage
desc: |
  Tracked staging of iterations 21.1 and 21.2's mint-grade artifacts
  and their runnable checks, so the parent's mint decision can act on
  in-tree files (scratch is git-excluded and machine-local). Markdown
  bodies are verbatim copies of the scratch originals with a
  frontmatter wrapper added; the .py drivers are byte-identical copies.
created: 2026-07-29T23:51:10Z
updated: 2026-07-30T02:02:54Z
---

# mint_stage

[[_index|..]]

[[mint_stage/MARGIN_CERTIFICATION|MARGIN_CERTIFICATION]]: ATTACK 21.1: the finite margin certification table over the seven committed chains plus a fresh 2^80 ladder (104,094 epochs, all certified). Body verbatim from tmp/attack/; frontmatter added at staging.

[[mint_stage/MARGIN_EVENT_SEARCH|MARGIN_EVENT_SEARCH]]: ATTACK 21.1: the margin-event search record — exhaustive sweeps and the two raw-unit exhibits (heads 137 and 11072). Body verbatim from tmp/attack/; frontmatter added at staging.

[[mint_stage/MARGIN_LEMMAS|MARGIN_LEMMAS]]: ATTACK 21.1: the exact drift ledger (B1a fixed-q, B1b dynamic) and the margin certificate (Lemma B2) with proofs; the six-entry mod-9 steering table. Body verbatim from tmp/attack/; frontmatter added at staging.

[[mint_stage/MARGIN_RATIO_LAW|MARGIN_RATIO_LAW]]: CONVERGE 21.1: the window/state ratio law (N1) and the BRICK 1 reduction with the gap-word exact kernel (N3). Body verbatim from tmp/converge/; frontmatter added at staging.

[[mint_stage/drift_threshold_lemma|drift_threshold_lemma]]: CONVERGE 21.2 mint-grade candidate: the drift-threshold lemma (T1-T6) — the normalized companion drift eta_j is word-determined, every margin event needs |eta_j| > 1, the word envelope zeta_j, gap-0 words event-free by theorem, the Case A/B split of the door obligation. Statement, proof, verification record, pricing. Body verbatim from tmp/converge/promote/; frontmatter added at staging.

[[mint_stage/margin_window_bound|margin_window_bound]]: RESOLVE 21.1 mint-grade candidate: Theorem R1 (unconditional window envelope), Corollary R1-width (BRICK 1 discharged), Proposition R2 (exact event-center identity), R3 (universal gap-word cap refuted). Statements, proofs, verification record. Body verbatim from tmp/resolve/promote/; frontmatter added at staging.

[[mint_stage/spine_window_lemma|spine_window_lemma]]: RESOLVE 21.2 mint-grade candidate: the event spine (deterministic descent per (t, m)), the exact window law (in-window iff j + S_j <= beta_j + 2l - 2), the l=1 kill for m = -1, and the explicit in-window family (3^(t+3)+5)/16 with the closed firing lemma. Statement, proof sketch, verification record, pricing. Body verbatim from tmp/resolve/promote/; frontmatter added at staging.

***

The 21.1 mint candidate of record: the R1/R1-width/R2/R3 package
(`margin_window_bound.md`), standing on the drift ledger and margin
certificate (`MARGIN_LEMMAS.md`) and the ratio law
(`MARGIN_RATIO_LAW.md`), with exhibit provenance
(`MARGIN_EVENT_SEARCH.md`, `MARGIN_CERTIFICATION.md`). Runnable checks:
`resolve_checks.py` (R-package; run from a dir beside an `attack_venv`,
or any python with the repo importable), `margin_certify.py`
(certification), `margin_event_search.py` (sweeps). All tier 0,
chain-verified only (audited SURVIVED at 21.1 in `../audits.md`); the
mint decision and any id belong to the parent.

The 21.2 mint candidates: the drift-threshold lemma
(`drift_threshold_lemma.md`, runnable check `drift_threshold_main.py`
— self-contained, exits 0 after printing coverage) and the
spine/window/family lemma (`spine_window_lemma.md`, runnable checks
`spine_inventory.py` — the box sweep, structure, family, window law —
and `family_firing.py` — the closed firing lemma's structural asserts;
audit-scale arguments in the lemma draft). The spine lemma composes on
the drift-threshold lemma; both compose on the 21.1 R-package. All
tier 0, chain-verified only (audited SURVIVED at 21.2 in
`../audits.md`, central claim = the in-window family lemma); the mint
decision and any ids belong to the parent, whose ruling of record is
that both 21.1 candidates stay staged here and adopt through its
PREPARE merge — the 21.2 candidates ride the same path.
