---
name: g2_divergence/zeta/L438_blind_main_term/evidence/verify
desc: |
  Second-route check for L438 from the fresh-context adversarial
  round: the y-quantifier closed at machine depth -- the count
  depends on y only through y mod 2^A, and an exhaustive sweep of
  ALL residues y mod 2^A (A <= 11, both signs, every j <= A, raw
  valuation counting with no halo law) finds count = 2^(A-j)
  everywhere, with the j = A + 1 boundary varying in y exactly as
  the sharp fence predicts. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:50:00Z
updated: 2026-07-24T04:40:22Z
---

# g2_divergence/zeta/L438_blind_main_term/evidence/verify

[[g2_divergence/zeta/L438_blind_main_term/evidence/_index|..]]

[[g2_divergence/zeta/L438_blind_main_term/evidence/verify/main.py|main.py]]: Closes
the y-quantifier at machine depth by raw valuation counting, with
no halo law and no prefix argument: since the count depends on y
only through y mod 2^A, an exhaustive sweep of all residues
y mod 2^A for A <= 11, both signs, every j <= A verifies
count = 2^(A-j) for every 2-adic y at those depths, with a control
showing the count at j = A + 1 is genuinely y-dependent -- the
claim's j <= A boundary is sharp.

***

**Provenance.** `main.py` was written by the fresh-context verifier of the
zeta/gf tail band during this claim's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim (the verifier-worktree path shim dropped where
present, the only edit; no flags parsed -- `--quick` is accepted
and ignored).

**What it adds.** the primary evidence samples a 28-value y-panel; this leg
upgrades the panel to full quantifier closure over Z/2^A for every
swept A, by raw valuation counting independent of the halo law.

**Runtime.** ~2 s.
