---
name: g2_divergence/gf/L180_pinning_package/evidence/verify
desc: |
  Second-route check for L180 from the fresh-context adversarial
  round: a gap-law stress at scale -- 202,439 consecutive odd-step
  pairs across 60 (a, k, sigma) systems at EVERY odd prime p <= 97
  plus the special-prime branch, zero violations -- and a Prop-W
  all-windows stress: all 624 nonzero width-<=4 windows with
  entries in {-2..2} on six verified-aperiodic orbits of systems
  the primary never touches, every window stream recurrently
  returning to v_2 = nu. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:50:00Z
updated: 2026-07-24T04:40:22Z
---

# g2_divergence/gf/L180_pinning_package/evidence/verify

[[g2_divergence/gf/L180_pinning_package/evidence/_index|..]]

[[g2_divergence/gf/L180_pinning_package/evidence/verify/main.py|main.py]]:
three-leg census far beyond the primary's coverage: the gap law
checked on every consecutive odd-step pair across systems
a in {3,5,7,9,11} x k in {-5..5 odd} x sigma in {0,1} at EVERY odd
prime p <= 97 (the primary stops at p <= 13 on six systems); Prop W
stressed over all ~624 nonzero width-<=4 windows with entries in
{-2..2} on verified-aperiodic orbits of five exotic systems, each
window stream recurrently returning to v_2 = nu; and the
special-prime branch (p dividing 2a-1) checked for zero valuation at
every odd step. Exits nonzero with a witness on any failure.

***

**Provenance.** `main.py` was written by the fresh-context verifier of the
zeta/gf tail band during this claim's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim (the verifier-worktree path shim dropped where
present, the only edit; no flags parsed -- `--quick` is accepted
and ignored). The leg-2 seed list is the verifier's
programmatically-verified aperiodic set (two originally drafted
seeds turned out to cycle under 5x+1 and were replaced during its
run -- a scaffolding fix on the verifier's side, declared in the
verdict of record).

**What it adds.** the gap law exercised at every odd prime to 97 across
60 systems
(the primary's coverage is far narrower), and Prop W stressed over
the full small-window space on aperiodic orbits of five exotic
systems.

**Runtime.** ~7 s.
