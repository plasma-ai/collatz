---
name: g2_divergence/b1/L104_sharpened_power_floor/evidence/verify
desc: |
  Second-route check for L104 from the fresh-context adversarial
  round: a tri-page digit-exact c_* provenance pin (L104 statement,
  L104 _proof.md, L52 statement parsed and compared -- closing the
  primary's interval-grade-only handling), the crossover t*
  recomputed by a different algorithm (direct integer 63rd root vs
  binary search), and a deep-bite leg at the sparse bridge root
  m' = 2986 pushed to t = 2^22, the first non-vacuous exercise of
  the floor's growth. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/b1/L104_sharpened_power_floor/evidence/verify

[[g2_divergence/b1/L104_sharpened_power_floor/evidence/_index|..]]

[[g2_divergence/b1/L104_sharpened_power_floor/evidence/verify/main.py|main.py]]:
five-leg attack harness in exact integer arithmetic: pins c_*
digit-exact across the L104 statement, its `_proof.md`, and the L52
statement; recomputes the crossover t* by direct integer 63rd root
(Newton) instead of the primary's binary search, with strict fail at
t* - 1 and the exponent identity checked in exact fractions; and
exercises the floor where it first bites via box-closure predecessor
counts at the sparse bridge root m' = 2986 pushed to t = 2^22. Sterile
ray-only controls at t = 2^40 and 2^80 plus a 201-root arrival battery
to 2^14 complete the census; exit 0 iff all legs pass.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b1 ladder-tail band during L104's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim (path anchor re-based to this location and the
proof-page filename updated to the corpus's `_proof.md` name, the
only edits). It reads the filed statement/_proof.md pages of L104 and L52 for
the provenance pin and re-implements everything else from scratch.

**What it closes.** Two campaign findings: the primary evidence's
c_* transcription had no exact-provenance pin against the statement
and L52's constant (a 1-ulp corruption stayed green — its constant
checks are interval-grade), and its end-to-end floor leg sits below
the floor's bite threshold everywhere (with c_* ~ 3.74e-3 the floor
first demands P >= 2 only at t ~ 5.7e5, beyond every battery point).
Leg A pins the constant digit-exact across all three pages; leg C
exercises the floor where it genuinely bites.

**Runtime.** ~5 s; no quick/full split (the `--quick` flag is
accepted and ignored).
