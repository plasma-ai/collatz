---
name: models_computation/L493_m5_survival_lower_bound/evidence/verify
desc: |
  Second-route check for L493, preserved from the fresh-context
  adversarial verification round: an independent closure of the
  every-k quantifier that never uses the proof's own tail constant
  D -- exact f(k) to k = 3000 by its own g-recursion, then a
  reciprocal-weight potential with the exact 30-window contraction
  30^30 < 2^30 13^13 17^17 bounding all deeper decay by 2.1e-12.
  Exit 0 = f(k) >= c5 for every k, margin 2.834e-3 beyond k = 3000.
tags: []
sources: []
created: 2026-07-23T18:20:00Z
updated: 2026-07-23T19:01:15Z
---

# models_computation/L493_m5_survival_lower_bound/evidence/verify

[[models_computation/L493_m5_survival_lower_bound/evidence/_index|..]]

[[models_computation/L493_m5_survival_lower_bound/evidence/verify/iv_l433.py|iv_l433.py]]:
the frozen independent checker, written from the statement text alone
before any author surface was opened: it closes the every-k
quantifier without the proof's own tail constant D, computing exact
f(k) to k = 3000 via its own g-recursion (monotonicity plus direct
f(k) >= c5 on that range) and its own reciprocal-weight tail bound
from the exact 30-window contraction rho30 = 30^30 / (2^30 13^13
17^17) < 1. All arithmetic is exact bigint + Fraction; no floats in
any verdict.

[[models_computation/L493_m5_survival_lower_bound/evidence/verify/run.py|run.py]]:
the entry point: embeds the page's exact c5 rational (parsed once
from `evidence/main.py --quick` stdout, stable because the statement
pins the k0 = 600 base point) and calls the frozen checker with it.
Exit 0 = the every-k quantifier closes without the proof's own tail
constant D.

***

**Provenance.** `iv_l433.py` was written by the fresh-context
verifier of the survival family from the L493 statement text alone,
written
before any author surface -- _proof.md, evidence code, or outputs --
was opened, and is committed here verbatim. It is the only
second-route closure of the statement's "for every k >= 1"
quantifier in this tree: where the page's own evidence assembles the
proof's tail constant D, this checker builds an independent tail
bound from a census cap of 13 jumps per 30-window (certified by
2^30 < 5^13) and the potential Phi_j = sum_e g_j(e) (13/17)^e with
the exact window contraction rho30 = 30^30 / (2^30 13^13 17^17) < 1,
giving f(k) >= f(3000) - TAIL >= c5 + 2.834e-3 for every k > 3000
while exact arithmetic checks f(k) >= c5 directly at k <= 3000.

**Preserved labels.** The preserved checker's internal `L433` labels
are the ledger id this claim carried when the checker was written (now
`L493`); the checks themselves are never edited under the verify-leg
law of `wiki/anatomy.md`, so the labels and the checker filenames are
preserved rather than rewritten.

**Running it.** `python3 run.py` (~1 s; exact bigint + Fraction
arithmetic, no floats in any verdict; exit 0 = green). `run.py`
supplies the page's exact c5 rational -- parsed once from
`evidence/main.py --quick` stdout, stable because the statement pins
the k0 = 600 base point -- and calls the preserved checker; running
`iv_l433.py` bare recomputes the independent floor without the c5
comparison.
