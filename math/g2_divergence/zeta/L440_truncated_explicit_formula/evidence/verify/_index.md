---
name: g2_divergence/zeta/L440_truncated_explicit_formula/evidence/verify
desc: |
  Second-route check for L440 from the fresh-context adversarial
  round: the per-y identity closed over ALL residues (A <= 6, three
  cap choices including the boundary cap = A, both signs),
  blind-range counts at small windows including the L = A edge, the
  deep range checked against an independent orbit-closure cycle
  finder consuming no census list, and an A > L corner survey
  outside the claimed hypothesis (set equality held at every
  surveyed corner). Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:50:00Z
updated: 2026-07-24T04:40:22Z
---

# g2_divergence/zeta/L440_truncated_explicit_formula/evidence/verify

[[g2_divergence/zeta/L440_truncated_explicit_formula/evidence/_index|..]]

[[g2_divergence/zeta/L440_truncated_explicit_formula/evidence/verify/main.py|main.py]]:
four-leg attack working from raw letters, independent of the halo
law: closes the per-y identity over EVERY residue y mod 2^cap for
A <= 6 at three cap choices (including the boundary cap = A), both
signs — closing the y in Z_2 quantifier at these depths where the
primary samples; counts blind-range survivors at small windows
including the L = A edge; checks the deep range against a direct
orbit-closure cycle finder that consumes no census list; and surveys
the A > L corner outside the claimed hypothesis. Prints a witness and
exits nonzero on any failure of the first three legs.

***

**Provenance.** `main.py` was written by the fresh-context verifier of the
zeta/gf tail band during this claim's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim (the verifier-worktree path shim dropped where
present, the only edit; no flags parsed -- `--quick` is accepted
and ignored).

**What it adds.** quantifier closure where the primary samples,
boundary edges the
primary never touches, an independent cycle route replacing the
census list, and the beyond-hypothesis corner survey generalizing
the page's (11, 7) observation in range.

**Runtime.** ~1 s.
