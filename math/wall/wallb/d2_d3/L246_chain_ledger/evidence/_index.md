---
name: wall/wallb/d2_d3/L246_chain_ledger/evidence
desc: |
  Fresh machine leg for the chain ledger law: exact telescoping +
  shallow cancellation on rebuilt hop chains across beta samples
  and gamma tables, the general law bound, the corollary-(i)
  ceilings, and forward cross-validation. Quick ~0.1 s (19
  checks, r <= 5, 200-bit forward start); full ~1.1 s (32 checks,
  r <= 16, 20011-bit forward start). Exit 0 = green.
created: 2026-07-24T02:37:50Z
updated: 2026-07-26T15:41:46Z
---

# wall/wallb/d2_d3/L246_chain_ledger/evidence

[[wall/wallb/d2_d3/L246_chain_ledger/_index|..]]

[[wall/wallb/d2_d3/L246_chain_ledger/evidence/main.py|main.py]]: Exact
hop-chain verification: the L3 enclosure, shallow-boundary pinning, the
telescoping identity, shallow cancellation, and the ledger law on
backward-built forward-verified chains, the corollary (i) ceiling descent
to r = 16, and forward cross-validation.

[[wall/wallb/d2_d3/L246_chain_ledger/evidence/verify/_index|verify/]]:
Candidate independent verification code: forward-affine chain-ledger
reproduction and finite-exhibit horizon control. Deterministic,
exact arithmetic, exit 0 = all named checks pass. The source report was
graded void on a reporting-ceremony omission, so this code carries no tier
or refutation warrant unless a contract-complete pass later adopts it.
Distinct wallb_verify2 keeper legs are now adopted below;
adoption is custody only and asserts neither tier nor refutation.

***

The single `main.py` vendors a trimmed fresh re-derivation of the
door-2 exact core (map, valuations, streaming hop, backward stage
constructor) per the evidence self-containment ruling. The kill
display emits the budget in the law's orientation (gamma_start -
gamma_end); the prior generation's display carried the opposite
sign (dated defect note on the claim page, repaired here). The
mechanical-gate cross-check against the canonical fixed-template
checker is replaced by the in-file evaluator self-test (the
streaming hop is verified against per-step read recomputation on
every chain element); the substitution is stated here per the
evidence-custody ruling.
