---
name: theory/g2_divergence/c1/L152_straggler_nonemptiness/evidence
desc: |
  Machine evidence for L152: off-lattice factor certificates for
  every u0 = 5 decision threshold, exact pivot separation with
  tail-band disjointness, and per-depth end-to-end reconstruction of
  both witness pairs (fertile and sterile) from raw integers with
  full key and child-data recomputation. Exact arithmetic only.
tags: []
sources: []
created: 2026-07-23T20:57:34Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/c1/L152_straggler_nonemptiness/evidence

[[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|..]]

[[theory/g2_divergence/c1/L152_straggler_nonemptiness/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/c1/L152_straggler_nonemptiness/evidence/verify/_index|verify/]]: Second-route check for L152 from the fresh-context adversarial
round: a threshold multiplicity census over ALL (m, cut)
instances m <= 601 without dedup (13/10 arises only from
sel(m=3), 6/5 only from sel(m=1), closing the
tautological-after-dedup distinctness finding), an independent
deep-b reconstruction at b = 100/200 in the opposite realization
convention, and an exhaustive same-stratum completeness probe
(zero hidden cuts). Exit 0 = all attacks survived.

***

One script, exact arithmetic only: main.py certifies the off-lattice
factor argument threshold by threshold, the pivot separation with
tail-band disjointness, and reconstructs both witness pairs (fertile
and sterile) end-to-end from raw integers at every checked depth.
Full mode sweeps b <= 30; --quick covers b <= 8.
