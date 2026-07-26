---
name: g2_divergence/b1/L173_canonical_pessimal_fence/evidence/verify
desc: |
  Second-route check for L173, preserved from the fresh-context
  adversarial verification round: independent 2^-120 dyadic
  enclosures of all four mass endpoints, the declared statement
  repair certified at its SHARP form (the old truncated display was
  genuinely unsafe by +2.35e-9; the repaired bound is safe), a
  q = 2048 midpoint probe, and a 500-placement random extension of
  the termwise floor domination. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-24T02:19:14Z
---

# g2_divergence/b1/L173_canonical_pessimal_fence/evidence/verify

[[g2_divergence/b1/L173_canonical_pessimal_fence/evidence/_index|..]]

[[g2_divergence/b1/L173_canonical_pessimal_fence/evidence/verify/main.py|main.py]]: Re-certifies
every displayed inequality by its own 2^-120 dyadic enclosure
machinery (integer q-th roots, exact Fractions, no code or constants
from the primary evidence), including the declared repair at its
sharp two-sided form 0.99924335 < M(51/128) < 0.99924336. It adds a
bracket-interior bisection of the floor crossing to width 2^-20 and
a 500-placement random extension of the termwise floor domination
beyond the evidence's 3^8 box.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b1 ladder-tail band during L173's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim. Its enclosure machinery (2^-120 dyadic, integer q-th
roots) is built from scratch and shares nothing with the primary
harness.

**What it closes.** The decisive item is the declared statement
repair: the two-sided sharp certification proves the row's old
display M(51/128) <= 0.99924335 was a truncation, not a safe bound
(the mass exceeds it by +2.35e-9), and that the filed < 0.99924336
is safe — the repair was necessary and is correct. The midpoint
probe and the random placement battery extend the primary evidence's
box in the two directions it does not cover.

**Runtime.** ~15 s; no quick/full split (the `--quick` flag is
accepted and ignored).
