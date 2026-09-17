---
name: theory/g2_divergence/realization/L131_joint_involution_statement/evidence/verify
desc: |
  Second-route check for L131 from the fresh-context adversarial
  round: a formalism-free fourth route -- direct orbit iteration
  over all 2^l classes, both signs -- reproducing the full l <= 22,
  j <= 8 deviation table by brute force (the 12 pinned cells all
  +1), the count identity and prefix, the set-level involution at
  every level, and the m = 5 predictions pushed to l = 12 with the
  general-m support law. Exit 0 = all legs pass.
tags: []
sources: []
created: 2026-07-24T03:18:43Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/realization/L131_joint_involution_statement/evidence/verify

[[theory/g2_divergence/realization/L131_joint_involution_statement/evidence/_index|..]]

[[theory/g2_divergence/realization/L131_joint_involution_statement/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier of the
realization band during L131's adversarial verification round, delivered as a
complete self-contained script and committed here verbatim. It is fully
independent of the primary
[[theory/g2_divergence/realization/L131_joint_involution_statement/evidence/_index|evidence]]
harness: where all three filed formalisms share congruence bookkeeping, this
route iterates actual orbits (numpy vectorized over all 2^l residue classes) and
reads the table off the orbit data.

**What it closes.** The one route none of the filed formalisms
take. The primary never iterates orbits above l = 12; this harness
derives the full l <= 22, j <= 8 deviation table by brute-force
orbit iteration both signs and matches it cell-for-cell against the
claim (12 pinned cells all Delta = +1, count identity and prefix
2, 4, 7, 12, 21, 38, set-level involution at every l), then pushes
the m = 5 leg beyond the primary's range to l = 12: the j = 1
flip, the j = 2 silence, and the general-m support law
l >= ord_{2^j}(m) all hold.

**Running it.** `main.py` imports `numpy`, which is not in the repository's
dependency groups; supply it on the command line. From the repository root:

```sh
uv run --no-sync --with numpy python collatz/theory/g2_divergence/realization/L131_joint_involution_statement/evidence/verify/main.py
```

A few seconds; flags ignored -- quick and full are identical; exit 0 = green.
