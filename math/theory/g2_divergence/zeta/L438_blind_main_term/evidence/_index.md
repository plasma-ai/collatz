---
name: theory/g2_divergence/zeta/L438_blind_main_term/evidence
desc: |
  Machine evidence for L438: the exhaustive blind-count check both
  signs to depth, the halo-law and isometry bridges letter by
  letter, the exact composite law, and a corrupted-C
  falsifiability probe.
tags: []
sources: []
created: 2026-07-23T22:45:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/zeta/L438_blind_main_term/evidence

[[theory/g2_divergence/zeta/L438_blind_main_term/_index|..]]

[[theory/g2_divergence/zeta/L438_blind_main_term/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/zeta/L438_blind_main_term/evidence/verify/_index|verify/]]: Second-route check for L438 from the fresh-context adversarial
round: the y-quantifier closed at machine depth -- the count
depends on y only through y mod 2^A, and an exhaustive sweep of
ALL residues y mod 2^A (A <= 11, both signs, every j <= A, raw
valuation counting with no halo law) finds count = 2^(A-j)
everywhere, with the j = A + 1 boundary varying in y exactly as
the sharp fence predicts. Exit 0 = all attacks survived.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.1 s, full ~0.4 s) verifies the claim's count profile
exhaustively and, independently, the two lemmas that prove it --
the halo law and the itinerary isometry -- letter by letter against
actual shortcut orbits, so the count leg and the bridge legs are
separate computational routes to the same statement.
