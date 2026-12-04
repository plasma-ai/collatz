---
name: research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence
desc: "Re-runnable exact native checks, full inverse-component inputs and canonical-clock counterexamples."
tags: []
sources: []
created: "2026-10-29T05:20:00Z"
updated: 2026-10-29T05:40:41Z
---

# research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/_index|..]]

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence/main.py|main.py]]: ...

[[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence/produce.py|produce.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence/main.py
```

The complete deterministic check normally finishes in under a minute on
one CPU, below 1 GiB. It uses the repository Python environment and
only local standard-library arithmetic plus the shared Checker.
There is no reduced mode. Failed checks exit nonzero, also under
optimized Python. No network, scratch path or private state is read.

## Exact coverage

- `util/signed_price.py` replays 6,831 fixed-seed positive canonical
  paths, including 1,419 with positive excess, for B=3..30 and
  c=-40..100 where 3^B-c>0 and c is not one of the four exceptions.
  Each path is normalized and replayed in full. Four ordinary critical
  cycle entrances refute dropping the exception set. The logarithmic
  inequality used in the moving-cut proof is checked with integers.
- `util/odd_reserve.py` completes the small control orbits, checks
  twelve literal odd-reserve stems, the rational window table, and
  lower bounds at 707 exit-20 and 612 exit-14 canonical endpoints.
  Nine small negative searches are distinct from those positive replays.
- `util/normalization.py` constructs ten ternary lifts inside the fixed
  paid binary guard and replays their true canonical clocks. It also
  replays the long donor at j=0 and its failed j=187 comparison, the
  adjacent donor at j=68, and the fixed d13 merger at clock 121.
  `util/native.py` checks 5,376 native transport identities and the
  positive cycles of the two control maps.
- `util/normalization_cover.py` checks the ordinary original 31, donor
  27 and target 167, and exhausts all ten cheaper canonical head orbits
  to refute compulsory normalization. `ordinary_repair` in
  `util/component.py` recovers donor price 28 with the full-word rules.
- `util/component.py` verifies every native node, every omitted edge,
  unit-one tail closure, full price, and uniform guard in all six
  required component inputs. No odd-count or node safeguard certifies
  a closed component. The complete set of canonical endpoints is
  recomputed, including original-price equalities and the one payer.
- `util/ternary_discount.py` replays 300 ordinary native entrances and
  their complete canonical clocks, checks both control failures and
  derives the exact constant and linear residues giving j=25 mod 27.
  It evaluates 32 ordinary parameters as additional finite checks.

## Required mathematical inputs and discovery

`assets/boundary_32.json`, `boundary_64.json`, `boundary_128.json`
and `boundary_256.json` describe the full inverse trees from the
critical shifted root H0. `original_0_27.json` and
`original_25_6.json` describe the two actual original-cut trees.
They contain the exact affine nodes, native words and cut edges,
not cached success output. Every input is read relative to `main.py`.

An optional producer proposes a component at another ordinary parameter:

```sh
uv run --no-sync python wiki/research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/full_carry/evidence/produce.py --j 25 --peak 32 --original-cut 6
```

Omitting `--original-cut` starts at H0. The producer returns failure
if its resource safeguards leave an incomplete tree; a closed proposal
is checked before writing to ignored `output/proposed_component.json`.
Discovery output does not become evidence until its exact scope and
required inputs are retained and reviewed.

The universal signed-price, native identity and valuation arguments
are in the separate proofs of
[[theory/models_computation/source_elimination/L10023_signed_entrance_price/_index|L10023]],
[[theory/models_computation/source_elimination/L10024_odd_reserve_departure_window/_index|L10024]],
[[theory/models_computation/source_elimination/L10025_unbounded_canonical_clock/_index|L10025]], and
[[theory/models_computation/source_elimination/L10026_early_ternary_donation/_index|L10026]]. The finite checks
also support [[theory/models_computation/source_elimination/L10027_normalized_ancestor_cover/_index|L10027's refutation]]
and [[theory/models_computation/source_elimination/L10028_bounded_inverse_price_components/_index|L10028's explicitly bounded components]].
No finite test proves universal positive-integer payment or a positive
infinite survivor. All standing is author-recorded only.
