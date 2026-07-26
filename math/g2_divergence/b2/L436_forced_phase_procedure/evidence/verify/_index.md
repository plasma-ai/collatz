---
name: g2_divergence/b2/L436_forced_phase_procedure/evidence/verify
desc: |
  Second-route check for L436, preserved from the fresh-context
  adversarial verification round: an independent forced-tree BFS
  (exact Fractions) re-deciding both certificates, positive controls
  the primary evidence lacks -- compliant constant menus (1,1),
  (5,5), (7,7) contradiction-free to depth 18 -- and a mixed (1,11)
  instance killed as predicted. Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T01:45:00Z
updated: 2026-07-24T01:45:00Z
---

# g2_divergence/b2/L436_forced_phase_procedure/evidence/verify

[[g2_divergence/b2/L436_forced_phase_procedure/evidence/_index|..]]

[[g2_divergence/b2/L436_forced_phase_procedure/evidence/verify/main.py|main.py]]:
independent forced-tree BFS in exact Fractions, no primary code
reused: re-decides both refutation certificates ((1,5) killed at
y = 7 with v3(25) = 0, (1,7) at y = 25 with v3(83) = 0), runs the
positive controls the primary lacks — compliant menus (1,1), (5,5),
(7,7) must stay contradiction-free to depth 18 — and kills a fresh
mixed instance (1,11) at the first b3-edge exactly as the mechanism
prose predicts. Exit 0 iff no violation is found.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b2/Tao band during L436's adversarial verification round and
is committed verbatim, with no modification at all: the full run
finishes in well under a second, and the script parses no flags, so
`--quick` is accepted as a no-op. It is fully independent of the
primary
[[g2_divergence/b2/L436_forced_phase_procedure/evidence/_index|evidence]]
harness: the forced-tree BFS, the cycle fold pinning q, and the
exact rational phase propagation are all re-implemented from
scratch.

**What it closes.** Leg A independently re-decides both refutation
certificates by BFS with exact Fractions: (1,5) killed at y = 7
with v3(25) = 0, (1,7) at y = 25 with v3(83) = 0, checking that the
certificate edge is present even if BFS order differs. Leg B runs
the POSITIVE CONTROLS the primary evidence lacks: compliant
constant-menu systems (1,1) (genuine T), (5,5), and (7,7) -- the
(7,7) case with fractional forced phases -- run through the same
procedure and must stay contradiction-free to depth 18; any
contradiction there would refute L436's soundness lemma. Leg C adds
an extra mixed instance (1,11), killed exactly as the mechanism
prose predicts (d = 0-subtree kill at the first b3-edge).

**Running it.** `python3 main.py` (~0.05 s; `--quick` accepted and
identical; exit 0 = green).
