---
name: mint_stage
desc: |
  Tracked staging of iterations 21.1-21.3's mint-grade artifacts
  and their runnable checks, so the parent's mint decision can act on
  in-tree files (scratch is git-excluded and machine-local). Markdown
  bodies are verbatim copies of the scratch originals with a
  frontmatter wrapper added; the .py drivers are byte-identical copies
  (the one C driver ships fenced in scan_ext_c with its sha256 pinned,
  the wiki page-name rule barring raw .c files).
created: 2026-07-29T23:51:10Z
updated: 2026-07-30T04:42:39Z
---

# mint_stage

[[_index|..]]

[[mint_stage/MARGIN_CERTIFICATION|MARGIN_CERTIFICATION]]: ATTACK 21.1: the finite margin certification table over the seven committed chains plus a fresh 2^80 ladder (104,094 epochs, all certified). Body verbatim from tmp/attack/; frontmatter added at staging.

[[mint_stage/MARGIN_EVENT_SEARCH|MARGIN_EVENT_SEARCH]]: ATTACK 21.1: the margin-event search record — exhaustive sweeps and the two raw-unit exhibits (heads 137 and 11072). Body verbatim from tmp/attack/; frontmatter added at staging.

[[mint_stage/MARGIN_LEMMAS|MARGIN_LEMMAS]]: ATTACK 21.1: the exact drift ledger (B1a fixed-q, B1b dynamic) and the margin certificate (Lemma B2) with proofs; the six-entry mod-9 steering table. Body verbatim from tmp/attack/; frontmatter added at staging.

[[mint_stage/MARGIN_RATIO_LAW|MARGIN_RATIO_LAW]]: CONVERGE 21.1: the window/state ratio law (N1) and the BRICK 1 reduction with the gap-word exact kernel (N3). Body verbatim from tmp/converge/; frontmatter added at staging.

[[mint_stage/drift_carry_identity_and_p1|drift_carry_identity_and_p1]]: CONVERGE 21.3 mint-grade candidate: the drift/carry defect identity (I), lemma P1 + C1 (P+ closed on the e >= 1 side), the epoch corridor (K), and addenda (L) offset-is-log-ratio (a division of the door's published identity), (V) valuation-1 rigidity, (B) the valuation budget. Body verbatim from tmp/converge/promote/. NOTE (REVIEW 21.3): the (L)/(V)/(B) sqrt-composition is a REFUTED route form (audits 21.3); file (L), (V), (B) as stated, never the composition.

[[mint_stage/drift_threshold_lemma|drift_threshold_lemma]]: CONVERGE 21.2 mint-grade candidate: the drift-threshold lemma (T1-T6) — the normalized companion drift eta_j is word-determined, every margin event needs |eta_j| > 1, the word envelope zeta_j, gap-0 words event-free by theorem, the Case A/B split of the door obligation. Statement, proof, verification record, pricing. Body verbatim from tmp/converge/promote/; frontmatter added at staging.

[[mint_stage/gate_theorem|gate_theorem]]: RESOLVE 21.3 mint-grade candidate: the gate theorem (G1-G4) — exact deviation identity below any margin event; below the margin's own 2-adic gate the deviation IS the margin's signed Syracuse orbit; every m < 0 event fires strictly post-gate, within d steps (the boundary layer). Body verbatim from tmp/resolve/promote/ (title heading replaced by page name); frontmatter added at staging. Audited SURVIVED by 21.3 REVIEW.

[[mint_stage/margin_window_bound|margin_window_bound]]: RESOLVE 21.1 mint-grade candidate: Theorem R1 (unconditional window envelope), Corollary R1-width (BRICK 1 discharged), Proposition R2 (exact event-center identity), R3 (universal gap-word cap refuted). Statements, proofs, verification record. Body verbatim from tmp/resolve/promote/; frontmatter added at staging.

[[mint_stage/scan_ext_c|scan_ext_c]]: CONVERGE 21.3 driver: the exhaustive C head scanner (unit heads to 2^30 plus / 2^28 twin; offset floors, class census, in-window zeros). Verbatim C source in the fenced block below — the wiki's page-name rule bars raw .c files, so the source ships fenced; extract to scan_ext.c and compile with cc -O3. sha256 of the extracted file must equal d2cdc7d8d4078bb06fb33cff88fc579c0a9ab08231a9f3d0c705e63e69c7cf3d (the byte-identical converge original).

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

The 21.3 mint candidates: the gate theorem (`gate_theorem.md`, runnable
check `governance_check.py` — governance, pre-gate emptiness for m < 0,
the boundary layer, all-assert) and the drift/carry identity + P1
package (`drift_carry_identity_and_p1.md`, runnable checks
`p1_lemma.py`, `independent_l1.py`, `twin_family.py`,
`corridor_hunt.py`, `offset_is_logratio.py`, `val1_rigidity.py`, and
the fenced C scanner `scan_ext_c.md`). The gate theorem composes on the
spine/window lemma's objects and the carry identity alone (CONVERGE's
defect identity removed the drift-threshold dependency from the two
surviving reductions). All tier 0, chain-verified only (audited
SURVIVED at 21.3 in `../audits.md`, central claim = the gate theorem);
same adoption path as above.
