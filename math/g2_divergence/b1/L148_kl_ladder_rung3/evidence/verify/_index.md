---
name: g2_divergence/b1/L148_kl_ladder_rung3/evidence/verify
desc: |
  Second-route check for L148, preserved from the fresh-context
  adversarial verification round: two-sided rational weight
  enclosures at width 2^-48 over term tables re-derived from real
  ray integers, certificate margins bounded on both sides, and
  sup-weight frontier certification (150/256 fails all 18 classes,
  933/1600 fails 8 of 18). Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T01:45:00Z
updated: 2026-07-24T01:45:00Z
---

# g2_divergence/b1/L148_kl_ladder_rung3/evidence/verify

[[g2_divergence/b1/L148_kl_ladder_rung3/evidence/_index|..]]

[[g2_divergence/b1/L148_kl_ladder_rung3/evidence/verify/main.py|main.py]]:
independent enclosure audit on a disjoint route: term tables are
re-derived from real ray integers (not residue algebra) and every
weight lambda^{-t(s)} is enclosed two-sidedly in exact rationals, so
feasibility at 149/256 is re-proved with inf weights and the frontier
(150/256 in every class, 933/1600 in at least one) is certified
infeasible with sup weights -- a direction the one-sided author
harness cannot certify. Also re-verifies the Step F / Step B integer
certifications from the pinned c_3 and runs adverse-side mutation
controls; ~10 s in either mode (`--quick` only lowers the ray
representatives per class; the enclosure proofs dominate).

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b1 ladder band during L148's adversarial verification round,
delivered with both modes already green, and is committed verbatim
with no modification (the script carries its author's own argparse
`--quick`, which only lowers the ray representatives per class from
5 to 2). It is fully independent of the primary
[[g2_divergence/b1/L148_kl_ladder_rung3/evidence/_index|evidence]]
harness: the (s, r9) term tables are re-derived from ACTUAL ray
integers rather than residue algebra, the integer-root routine is
local (Newton from a bit-length seed, integer-verified), and every
weight is enclosed two-sidedly.

**What it closes.** The primary harness works with one-sided sound
weights; this route builds rigorous two-sided enclosures
lo(s) <= lambda^{-t(s)} <= hi(s) (exact Fractions, width exactly
2^-48, each enclosure integer-proved) and certifies both
directions: feasibility at 149/256 re-proved with inf weights and
confirmed at sup weights (adverse-side control, margin gap
< 1e-13), and the frontier certified genuinely infeasible with SUP
weights -- the direction the primary evidence cannot do -- 150/256
fails every one of the 18 classes and 933/1600 fails 8 of 18, so no
sound weight family can rescue those exponents. Step F and Step B
integer certifications are re-verified from the pinned c_3 with
tightness bracketing (c_3 + 2^-64 breaks Step F), plus mutation
teeth (the c_25 bump flips exactly its class check; cmin coupling
stays bounded).

**Running it.** `python3 main.py` (~10 s; `--quick` also ~10 s --
it lowers only the ray representative count and the enclosure
proofs dominate; exit 0 = green).
