---
name: g2_divergence/c1/L152_straggler_nonemptiness/evidence
desc: |
  Machine evidence for L152: off-lattice factor certificates for
  every u0 = 5 decision threshold, exact pivot separation with
  tail-band disjointness, and per-depth end-to-end reconstruction of
  both witness pairs (fertile and sterile) from raw integers with
  full key and child-data recomputation. Exact arithmetic only.
tags: []
sources: []
created: 2026-07-23T20:57:34Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/c1/L152_straggler_nonemptiness/evidence

[[g2_divergence/c1/L152_straggler_nonemptiness/_index|..]]

[[g2_divergence/c1/L152_straggler_nonemptiness/evidence/main.py|main.py]]:
Exact-Fraction verification of the off-lattice factor certificates (every
decision threshold of u0 = 5 keeps a factor outside 3^a 2^s), the pivot
separation with minimum distance exactly 1/40 and the disjoint tail bands, and
the fertile and sterile constructions per depth, recomputed from the raw
integers with no threshold shortcuts. Under 1 s in both modes (`--quick` depths
b = 1..8; full b = 1..30, 487 checks).

[[g2_divergence/c1/L152_straggler_nonemptiness/evidence/verify/_index|verify/]]:
Second-route check for L152 from the fresh-context adversarial round: a
threshold multiplicity census over ALL (m, cut) instances m <= 601 without dedup
(13/10 arises only from sel(m=3), 6/5 only from sel(m=1), closing the
tautological-after-dedup distinctness finding), an independent deep-b
reconstruction at b = 100/200 in the opposite realization convention, and an
exhaustive same-stratum completeness probe (zero hidden cuts). Exit 0 = all
attacks survived.

***

One script, exact arithmetic only: main.py certifies the off-lattice
factor argument threshold by threshold, the pivot separation with
tail-band disjointness, and reconstructs both witness pairs (fertile
and sterile) end-to-end from raw integers at every checked depth.
Full mode sweeps b <= 30; --quick covers b <= 8.
