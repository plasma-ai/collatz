---
name: theory/g2_divergence/kl/L100_kl_count_interlock/evidence/verify
desc: |
  Second-route check for L100, preserved from the fresh-context
  adversarial verification round: a root-universal floor sweep on
  S_W (every unit-label root u <= 400, every integer x in
  [u, 10^5]), Theorem' floor sweeps on the backward trees of genuine
  T and T_minus (every unit root u <= 200, all three T_minus
  attractors, forward-scan cross-check of the backward law), and
  exact-integer certificate probes at 10x the primary evidence's
  range. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T02:10:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/kl/L100_kl_count_interlock/evidence/verify

[[theory/g2_divergence/kl/L100_kl_count_interlock/evidence/_index|..]]

[[theory/g2_divergence/kl/L100_kl_count_interlock/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the KL-interlock band during L100's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim except for a quick gate added at filing: `--quick`
trims the sweep ranges (S_W roots to u <= 100, T/T_minus roots to
u <= 60, x to 10^4, certificate range to 10^4) while keeping every
check class; the printed headlines state the full-mode ranges. It is
fully independent of the primary
[[theory/g2_divergence/kl/L100_kl_count_interlock/evidence/_index|evidence]]
harness: backward trees are built by BFS from fresh implementations
of the three maps, and the floor is checked by direct count rather
than through the certificate forms the primary harness verifies.

**What it closes.** The primary harness's floor checks are
endpoint-only (one x per root, four roots), and Theorem' (genuine T,
T_minus) is certificate-checked but never floor-tested against
actual backward trees. This route closes both: attack A attacks the
schema's no-exceptional-roots clause by sweeping every unit-label
root u <= 400 of S_W at every integer x in [u, 10^5]; attack B
floor-tests genuine T and T_minus at every unit root u <= 200
including all three T_minus attractors, with a forward-scan
cross-check of the T_minus backward law; attack C re-proves the
subsumption identity exactly and pushes the G-track certificate to
m = 10^5, ten times the primary range, with a
bracket-implies-exact-form probe.

**Running it.** `python3 main.py` (~12 s; `--quick` ~0.5 s; exit 0 =
green).
