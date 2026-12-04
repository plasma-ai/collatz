---
name: theory/g2_divergence/gf/L180_pinning_package/evidence
desc: |
  Machine evidence for L180: unit recurrence per prime (Lemma R),
  the canonical stream's exact support and closed forms, special
  primes, the gap law on every consecutive odd-step pair (incl.
  T-norm climbs), the Prop-W lock/recur dichotomy, faithfulness
  algebra as truncated formal identities, the family C construction,
  and mutation controls. Exact arithmetic; exit 0 = green.
tags: []
sources: []
created: 2026-07-23T22:37:08Z
updated: 2026-12-04T02:12:50Z
---

# theory/g2_divergence/gf/L180_pinning_package/evidence

[[theory/g2_divergence/gf/L180_pinning_package/_index|..]]

[[theory/g2_divergence/gf/L180_pinning_package/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/gf/L180_pinning_package/evidence/verify/_index|verify/]]: Second-route check for L180 from the fresh-context adversarial
round: a gap-law stress at scale -- 202,439 consecutive odd-step
pairs across 60 (a, k, sigma) systems at EVERY odd prime p <= 97
plus the special-prime branch, zero violations -- and a Prop-W
all-windows stress: all 624 nonzero width-<=4 windows with
entries in {-2..2} on six verified-aperiodic orbits of systems
the primary never touches, every window stream recurrently
returning to v_2 = nu. Exit 0 = all attacks survived.

***

From the repository root, run `uv run --no-sync python wiki/theory/g2_divergence/gf/L180_pinning_package/evidence/main.py` (full, ~0.5 s) or
`uv run --no-sync python wiki/theory/g2_divergence/gf/L180_pinning_package/evidence/main.py --quick`
(~0.2 s); exit 0 = green. The docstring's "What this checks" list is
the check-by-check contract; every mechanism named in _proof.md is
exercised on all six covered systems.
