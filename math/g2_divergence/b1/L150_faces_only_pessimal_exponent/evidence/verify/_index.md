---
name: g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence/verify
desc: |
  Second-route check for L150 from the fresh-context adversarial
  round: all eleven mass facts re-certified with an independent
  bracket engine (float-proposed, exactly-verified dyadic brackets
  -- no decimal module), theta* independently tightened to width
  2^-13 strictly inside the claimed bracket, a geometric-sum stress
  test by exhaustive word enumeration at x = 2^30, and a
  realization/phase census deeper than the primary evidence. Exit 0
  = all legs pass.
tags: []
sources: []
created: 2026-07-24T03:18:43Z
updated: 2026-07-24T03:18:43Z
---

# g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence/verify

[[g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence/_index|..]]

[[g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence/verify/main.py|main.py]]:
Re-certifies all eleven mass facts with an independent bracket
engine (float-proposed, exactly-verified dyadic brackets from
pure-Fraction q-th-power bisection; no decimal module anywhere) and
pins theta* to width 2^-13 strictly inside the claimed bracket.
Adds a geometric-sum stress test by exhaustive enumeration of the
pessimal-consistent instance at x = 2^30 and a realization/phase
census at k <= 20, w <= 2e6, deeper than the primary evidence.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b1 pessimal-pair band during L150's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim. It shares no arithmetic architecture with the primary
[[g2_divergence/b1/L150_faces_only_pessimal_exponent/evidence/_index|evidence]]
harness: where the primary uses decimal seeds decided by exact
q-th powering, this route builds float-proposed, exactly-verified
dyadic brackets from scratch.

**What it closes.** Four independent legs: (1) all eleven mass facts
of the claim re-certified by the independent engine; (2) the
crossing theta* pinned to (3262/8192, 3263/8192), width 2^-13 --
8x the claimed precision, strictly inside the claimed bracket
(407/1024, 51/128); (3) a geometric-sum stress test -- exhaustive
enumeration of the pessimal-consistent instance at x = 2^30 counts
3,059 certified words against the certified bound 5.2e6, so the
Chernoff barrier holds with room on a real instance; (4) a
realization and phase census deeper than the primary (k <= 20 vs 9,
w <= 2e6 vs 1e6, including an off-parity-shift refutation scan)
confirming the realization lemma with zero violations.

**Running it.** `python3 main.py` (~4 s; flags ignored -- quick and
full are identical; exit 0 = green).
