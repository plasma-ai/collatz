---
name: audits
desc: The attached-audit ledger; one verdict entry per iteration.
tags: []
sources: []
created: 2026-07-30T17:13:33Z
updated: 2026-07-30T17:13:33Z
---

# audits

## Entry: claude-fable-5 (attached AUDIT)

- Timestamp: 2026-07-30T17:13:33Z
- Iteration: 54.1
- Central product: `memory/verification_report.md` — the three-lot
  verdict-bearing report (WELD refuted-as-stated, PERTIF
  refuted-as-stated, MINGAP refuted-as-stated), with the preserved
  harness under `memory/harness/`.
- **Verdict: SURVIVED** — not refuted by this pass; never "verified".
- Reason, concretely:
  - **Contract walk (per `wiki/nodes/verify.md`):** all 13 mandated
    second-level headings present in order; (a)–(e) present and labeled
    per lot; (b) walks all 16 checklist items per lot with
    not-applicable filed as verdicts; (c) carries re-derived weakest
    steps; (d) exhibits the strongest failed attack; (e) evaluates
    against the parent branch's committed `math/lemmas.md` at parent
    HEAD `84404add41d6e05ae261a65ae2db6d8741db8acd` (SHA-256 of saved
    bytes matches; I re-read the same rows live: L600/L601 tier 0,
    L19 tier 1, L315 tier 2, L527 open) with the mandated dual
    readings and batch ordering. Header block and Independence section
    complete; the independence facts match my own PREPARE command
    output. Claim-level verdict words spelled in full throughout.
  - **Fresh re-runs (my own scratch, `tmp/audit/`):** all four legs
    re-ran green with printed exhibits — lot A census 249,944/524,288
    on two structurally disjoint routes plus direct-T bijections
    through A=12 and the (8,5) third-case lift rule (membership
    `w_0=1` on 128/256 prefixes, no tail read); lot B 2,046+999 exact
    cases at 512 bits plus the `1110 → −19/11` consequence
    counterexample; lot C 92,340 Fence-1′ tuples, both witnesses with
    the named off-orbit failure, the independent 38,503-pair
    b(U_2)=270 certificate, the Fence 2 formula-error exhibit
    (g(n)=2n, n=2: difference 2, filed identity 1), and the bounded
    five-state screen (20,337,156 starts, zero unresolved). Every
    labeled mutation was rejected in my re-runs — no decoration leg
    found; every claimed attack is exhibited in output I produced.
  - **Pinned-byte confirmation of the decisive findings:** lot A's
    clause (e) asserts the two-horn taxonomy over ALL prefix-determined
    lift rules ("Any weld … either vacuous … or false … unless the
    lift rule is not prefix-determined") and the exhibited fixed CRT
    rule is a valid lift rule per the page's own definition sitting in
    neither horn; clause (g)'s printed proof contains the false
    dichotomy "If P_N → ∞ …; otherwise P_N is bounded". Lot B's
    consequence section states "a word's tape is such a rational
    exactly when the word is eventually periodic" — the converse half
    is named by the pinned `phi_conjugacy_dictionary` itself as the
    OPEN half of the Bernstein–Lagarias Periodicity Conjecture, which
    CONTAINS TIF*. Lot C's Fence 2 prints the false identity
    g(n)−n=(a−1)(n−1) and flatly asserts "m=396 undecidable" in the
    page's total-GCF model while the page's own route-decision section
    concedes the Kaščák record rides a partial-function convention,
    access-walled and unread. The report correctly does NOT count
    Fence 3's scoped coupled-6Q display as fallen.
- Minor notes (no correction required, no label overstates evidence):
  the plan named the report `memory/report.md` and a draft-radio file
  `tmp/verdict_radio_draft.md`; the delivered report is
  `memory/verification_report.md` and no draft-radio file exists —
  COMMIT composes the verdict radios from the report's Verdict summary
  and RECORD.md's verdict lines. One (b)-item wording variant
  ("refuted-as-filed", lot A item 12) — full words, unambiguous,
  claim-level verdicts unaffected. No tracked file outside the node's
  seed was touched; no tier language appears in the product.
- Audited-state fingerprint (computed last, after all writes):
  `e69de29bb2d1d6434b8b29ae775ad8c2e48c5391` (the empty-input hash —
  the tracked project diff is empty and no untracked project file
  exists outside the excluded memory wiki and node tree). Exact
  command run, from the worktree root, with `NODE_DIR` set to this
  node's seed directory:

  ```bash
  cd "$(git rev-parse --show-toplevel)" &&
  { git diff HEAD -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_weld_wave/.fractal/main.collatz.research.verify_weld_wave/memory" ":(exclude)${NODE_DIR%/*}";
    git ls-files --others --exclude-standard -z -- ":(exclude)/Users/aturner/plasma/collatz/.worktrees/main.collatz.research.verify_weld_wave/.fractal/main.collatz.research.verify_weld_wave/memory" ":(exclude)${NODE_DIR%/*}" \
      | while IFS= read -r -d '' f; do cat "$f"; done; } | git hash-object --stdin
  ```
