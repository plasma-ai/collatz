---
name: g2_divergence/bx/L95_level2_phase_engine/evidence/verify
desc: |
  Second-route check for L95, preserved from the fresh-context
  adversarial verification round: rho* isolated independently by
  Fraction bisection on r^6 - r^2 - r - 1, an adaptive-adversary
  count recursion (the true MDP optimum, not the potential's static
  relaxation) to depth 64 in both gauges, and an end-to-end
  genuine-T backward tree of u0 = 8 to depth 40 with the count
  floor at every dyadic boundary.
  Exit 0 = all checks green.
tags: []
sources: []
created: 2026-07-24T01:45:00Z
updated: 2026-07-24T01:45:00Z
---

# g2_divergence/bx/L95_level2_phase_engine/evidence/verify

[[g2_divergence/bx/L95_level2_phase_engine/evidence/_index|..]]

[[g2_divergence/bx/L95_level2_phase_engine/evidence/verify/main.py|main.py]]:
Three legs, none reusing the evidence's code paths: rho* isolated
by 60 Fraction bisections of r^6 - r^2 - r - 1 on [1, 2] (the
certificate rate must sit strictly below its own ceiling); an
adaptive-adversary count recursion taking the true per-vertex MDP
optimum, checked in exact rationals for every unit start to depth
64 in both gauges; and an end-to-end genuine-T backward tree of
u0 = 8 to depth 40, verifying the package predictions and the count
floor at every dyadic boundary.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the BX band during L95's adversarial verification round and is
committed verbatim (the script accepts and ignores `--quick`; the
run is identical). It is fully independent of the primary
[[g2_divergence/bx/L95_level2_phase_engine/evidence/_index|evidence]]
harness -- none of its three legs reuses the evidence's code paths.

**What it closes.** A isolates rho* by 60 Fraction bisections on
f(r) = r^6 - r^2 - r - 1 from [1, 2], confirming both pinned
brackets, that the certificate rate 1249/1000 sits strictly below
rho*, and the 0.001 ceiling gap -- without the evidence's
certificate integers. B replaces the potential's static u-minimal
relaxation with the true MDP optimum: the adversary re-minimizes
the actual future count per vertex per depth, and
N_D(a) >= c0 (R/S)^D is checked in exact integers for every unit
start and every D <= 64 in both gauges. C builds the real backward
tree of u0 = 8 under shortcut T to depth 40, verifies the package
predictions (O-child existence iff label 2 mod 3, Lemma A's child
class at live parents, s~ doubling with C1 = 1) against actual
arithmetic, then checks the floor claim itself at every dyadic
boundary x = 2^D s~(8) as an exact Fraction comparison -- the
primary evidence never touches genuine T.

**Running it.** `python3 main.py` (~0.5 s; `--quick` is identical;
exit 0 = green).
