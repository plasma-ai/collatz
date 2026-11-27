---
name: research/cofactor_approximation/donor_extensions/evidence
title: "Evidence for donor extensions and ordinary entrances"
desc: "Fourteen deterministic suites check exact residuals, literal certificates, cofactor identities, ordinary entrance prices and complete finite occurrence failures."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:51Z
---

# Evidence for donor extensions and ordinary entrances

[[research/cofactor_approximation/donor_extensions/_index|..]]

[[research/cofactor_approximation/donor_extensions/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/donor_extensions/evidence/main.py
```

The full run is deterministic, uses exact integer, Fraction and GMP arithmetic
with installed `gmpy2`, and calls the retained exact residual decoder in
`wiki/research/cofactor_approximation/evidence/util/decoders.py`. Every check
remains active under `python -O`; the entry point propagates that mode to each
leg. Runtime is about one minute, with memory below one GiB. There is
no quick mode. Each failure exits nonzero. Temporary tables and logs are
written only under ignored `output/` and are freshly regenerated in dependency
order; cached output is never a substitute for a completed leg.

Coverage is finite and explicit:

- Exhaustive residual decisions through excess 32, compared to all thirteen
  retained productive rows; exact offset-head decisions for the ten stated
  denominator exponents and offsets from minus four through four.
- Every even \(h\le400\) through binary window \(4h+128\), including
  exact recomputation of the original-eight, expanded-thirteen and translated
  capture counts and the four jet-window counts.
- All fifteen translated ordinary prefixes at even \(h\le10\), units
  one, three and five; 475 actual successor-boundary checks; 80 cofactor-jet
  valuations at even \(h\le20\), orders one through eight, modulo
  \(2^{512}\); the native positive control cycles.
- The phase-correct conjugacy, relative updates and convergent nonabsorbing
  pairs; full independent letter-by-letter replay of both long pure capture
  certificates; actual formal captures at every even \(6\le h\le64\)
  within the specified caps, with full integer comparison when \(h\le18\).
- All 49 stated actual ordinary entrances, 420 Fraction comparisons, the
  sharper-height counterexample, and nine odd-unit price checks.
- Complete cheap-depth bands for \(h=2,4,6,8\) and the selected depths
  through \(h=14\); every shallow exact-price candidate through
  \(\lceil r/4\rceil\) at even \(h\le12\). Completed-clock criteria
  are applied only after target and donor trajectories actually terminate.
- The block algorithm on 2080 small pairs and the 49 actual entries,
  adjacent-depth identities, and the correction inequality at every prefix
  through first descent for even \(h\le14\).
- Full reconstruction of the retained \(h=10,D=77\) rational certificate,
  including its ordinary entry, exact price and equal affine constants.

The exact assets are `pure_donors.json` (all thirteen finite residual rows),
`pure_certificates.json` (full target and companion words at \(h=36,40\)),
and `rational_certificate.json` (full \(h=10,D=77\) words and ordinary
entry). They were produced by exact arithmetic searches; the entry point
recomputes their mathematical obligations, without relying on stored success
labels or hashes. The programs can be read independently of the discovery
searches. All required mathematical inputs are retained beside the checker.

These checks support the finite assertions in
[[research/cofactor_approximation/donor_extensions/_index|the donor-extension
account]]. The infinite arguments of L9244 through L9250 are author-recorded
on their claim pages. This driver neither independently verifies those proofs
nor establishes uniform eta approximation, universal donor occurrence,
normalized terminal comparison, actual successor descent, or convergence.
