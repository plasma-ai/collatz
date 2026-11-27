---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/evidence
title: "Exact source-conditioned inverse evidence"
desc: "Complete known-cycle endpoint decision, retained contact words, actual-source refills and finite inverse certificates."
tags: []
sources: []
created: "2026-10-28T00:20:00Z"
updated: 2026-10-28T00:28:46Z
---

# Exact source-conditioned inverse evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/evidence/main.py|main.py]]: ...

***

Run the full entry point from the repository environment:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/evidence/main.py
```

The program uses integer and Fraction arithmetic throughout, has no reduced
mode, and normally takes two to four minutes with less than 4 GiB. It also
works under python -O: mathematical obligations use the shared Checker and
raise on failure. Disposable JSON output goes only to ignored output/.

## Inputs and obligations

`assets/contacts.json` specifies 175 selected (prefix length, cycle phase,
inverse length minus one, inverse weight) tuples. These are collision
witness inputs, not a claimed exhaustive catalogue. Every full word is
reconstructed and its endpoint checked. `assets/refill_words.json` retains
the complete three 346-bit collision words used by L8396; both independent
carry reconstruction and literal positive replay are required.

Declared sibling inputs are `../../ancestor_bridges/evidence/assets/fixtures.json`
(the unchanged original with p=1024), `shadow.json` (the exact reduced
2251-denominator endpoint), and `cycles.json` (the finite word recipes).
The code imports `../../witness_charges/evidence/util/arithmetic.py`, which
reads its declared `complete_excursions/evidence/assets/words.json` input.
Paths are resolved from the scripts; no private file or cached success is
required. The existing ancestor-bridge checker separately reconstructs the
retained shadow from its word recipe.

- `check_bridge.py`: every odd count at each of fifteen cycle phases;
  all 33780 cases fail. Small exact reconstruction and absent-carry controls
  test the decoder. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/contact_accounting|Denominator rigidity supplies the all-length reduction]].
- `contact_gain.py`, `automatic_recharge.py`: 175 literal contacts and
  exact ratios, complete profitable single-block searches, common-tail
  persistence, and fifteen original-carry refill fixtures.
- `acyclic_bound.py`, `noncycle_endpoint.py`: exact q=18001 comparison,
  signed and quinary controls, and the separately scoped 1683456-pair test
  over centers -1,...,-2048. The finite center test is not a classification.
- `press_inverse.py`, `press_optimize.py`: the fixed-original detour walk,
  the exact inverse optimum through 64 extra odd divisions, and 800 small
  comparisons against an uncompressed tree. The odd cap implies a finite
  even cap for every improving word; this is not a hidden length restriction.
- `press_shadow.py`: native signed-basin checks, thirty periodic prefixes,
  twelve departure words, and the paid short escape. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/shadow_quota|Binary clearing and the complete small ordinary orbits close the stated all-length decisions]].
- `press_quota.py`: sixteen ordinary sources with r,M=1,...,4 and every
  prefix cut, plus the simpler shallow 26-based benchmark. Their known
  halving tails certify full future depth. No divergent fixture is supplied.

All checks have author scope. The universal proofs and limitations are on
the owning mathematical pages, not inferred from success banners.
