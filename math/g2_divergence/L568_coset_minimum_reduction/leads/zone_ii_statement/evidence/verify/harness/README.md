---
name: g2_divergence/L568_coset_minimum_reduction/leads/zone_ii_statement/evidence/verify/harness/README
title: Zone-II independent verifier harness
desc: Runnable verifier-side harness for the Zone-II statement pinned at 8c826aa4, adopted whole from the verify steward; exact rerun command, arithmetic discipline, disjoint-route rationale, and per-module falsifiers.
tags: []
sources: []
created: 2026-07-31T01:05:04Z
updated: 2026-07-31T01:05:04Z
---

# Zone-II independent verifier harness

This is the runnable verifier-side harness for the artifact pinned at
`8c826aa4b8410e5b7d226684be1f33d2228056a4`. It was written from the frozen
card's definitions, not copied from the author's probe code.

## Exact rerun

From the repository root:

```sh
python3 math/g2_divergence/L568_coset_minimum_reduction/leads/zone_ii_statement/evidence/verify/harness/bounded_run.py \
  --seconds 1800
```

Read both the printed final line and the process status. The expected final line
is:

```text
ZONE-II VERIFIER HARNESS: PASS (15 corroborations, 1 reproduced refutation)
```

The reproduced refutation is expected: it is the frozen author's false
exit-gating claim, not a failure of this harness. Any assertion mismatch,
exception, unexpected result count, or 1,800-second timeout makes this harness
exit nonzero.

The code uses only the Python standard library. A scratch virtual environment
may be used, but no third-party package is required. The Pocklington fixture was
generated during exploration; `common.py` independently verifies every
factorization, recursive prime certificate, modular congruence, and gcd witness,
so its truth does not depend on the generator.

## Arithmetic discipline

Every load-bearing decision uses Python integers:

- strict thresholds are tested as `x * 2**v < D`;
- ceilings use integer division;
- logarithmic ceilings use `bit_length`;
- orders are checked by exact modular powers against a complete prime
  factorization;
- conductor factors use recursively verified complete-factorization
  Pocklington certificates;
- distances are exact cyclic integer distances;
- no float, numerical tolerance, randomized search, or uncertified bracket
  decides any result.

## Structurally disjoint reproduction

The author used:

1. forward direct coset enumeration;
2. complete baby-step/giant-step discrete logarithms with power certificates;
3. global value-space anchor-tube membership for the deep S2 certificates.

The mandatory disjoint leg is `c5_deep.py`. It uses Pohlig--Hellman
prime-power digit lifting, complete direct tables in each prime-order digit
group, and CRT recombination. It has no baby/giant split, does not enumerate a
full `<2>` coset, and assigns anchors to small-head cosets through independently
certified PH/CRT exponents rather than a global value-space tube. A found or
reconstructed logarithm must pass `pow(2,t,D)==target`; a nonmember can survive
only if every complete prime-order table and the final CRT certificate do.
This route checks all 3,150 stated deep `(class,v,W)` cells.

A second disjoint leg, `c2_s1.py`/`c6_census_pole.py`, generates the binary
long-division stream by the inverse recurrence

```text
b_(s+1) = (b_s + (b_s mod 2) D) / 2.
```

It never takes a dlog and never performs the author's forward doubling walk.
It reproduces the complete base census, offsets, zones, and pole.

## Modules and falsifiers

- `c1_coordinate.py`: spine, conductors, `Q_k`, radii, translate rule,
  factorizations, origins, and anchor counts. Mutating a radius, translate,
  factor, or origin fails.
- `c2_s1.py`: inverse-stream S1 census. Adding a fifteenth value or replacing
  witness 25 by Zone-I value 35 fails.
- `c3_gap.py`: gap lemma in all 136 enumerated `(k,j,v)` rows and the four
  exact k=4 gap-7 pins. Demanding gap 8 fails.
- `c4_s2.py`: all 3,984 k=3,4 S2 cells and the four k=5..8 certificates. The
  anchor input `x=1` fails the deep certificate.
- `c5_deep.py`: all stated deep k=5 cells, the S2-prime kill, and the elementary
  lemmas. Removing head 21 destroys the pinned repair violation.
- `c6_census_pole.py`: census completeness and `2^370 == 13 (mod 7153)`.
  Exponent 371 fails.
- `c7_sibling.py`: conjunction of every exact clause in the in-scope sibling
  paragraph.
- `author_gate_attack.py`: archives the frozen evidence from Git, changes
  `WITNESS[5]` to the anchor 1 and the claimed rung-5 period to 1, and proves
  that the author's aggregator still prints both probes PASS, prints ALL PROBES
  PASS, and exits 0 despite explicit false diagnostics.

`run_all.py` runs every module and checks the exact outcome inventory.

## Preserved logs

The executed runs' logs — the unmodified frozen author run, the first
dynamic exit-gating attack, the runnable double-mutation attack, the
standalone C4/C5 verifier legs, and the whole harness run produced by the
command above — were preserved under the verify node's `harness/logs/`
session home, not adopted here; the adopted report quotes their
verdict-bearing content.
