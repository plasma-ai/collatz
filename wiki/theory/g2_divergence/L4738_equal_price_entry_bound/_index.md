---
name: theory/g2_divergence/L4738_equal_price_entry_bound
title: A smaller equal-price merger needs at least 21 pre-entry odd steps
desc: Positive prefix prices and the equal-odd GE suffix factorization bound a smaller source difference by a forcing sum that is below four through entry length twenty.
tags: []
sources: []
id: L4738
statement: >-
  Let n and m<n be positive odd 3x+1 sources whose nonempty shortcut
  prefix prices through a common odd endpoint all exceed one, and
  whose complete prices at that endpoint are equal. Suppose n first
  follows k odd steps with total halving count A to a normalized head
  x=36v+31, and then J>=0 complete blocks from {1110110,1101110}
  to the common endpoint. For k>=1 put
  U_k=sum_(i=0..k-1) 2^floor(log_2(3^i))/3^(i+1).
  Then 4<=n-m<=U_k-1+(2/3)^k, and k>=21. There is no such pair
  for k=0. In particular an equal-price smaller source at a
  lexicographic potential minimum cannot be obtained with at most
  twenty pre-entry odd steps. The conclusion does not bound the
  odd-count mismatch of a strictly paid merger.
status: proved
tier: 0
depends_on: [L4721, L4730]
created: 2026-10-29T03:15:00Z
updated: 2026-10-29T03:16:31Z
---

# A smaller equal-price merger needs at least 21 pre-entry odd steps

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4738_equal_price_entry_bound/_proof|_proof]]: Removing the same number of final odd steps leaves a finite entry budget and bounds the source difference independently of the number of GE blocks.

***

**Standing.** Author-recorded proof, tier 0. No independent verification
or universal source-exclusion result is asserted.

The [_proof.md](_proof.md) retains the entire original entry and uses
[[theory/g2_divergence/L4730_ge_inverse_entry_factorization/_index|L4730's equal-odd suffix factorization]]
to remove the number J of common GE blocks from the bound. Equality
of complete prices forces equal odd counts by unique factorization;
strictly paid competitors need not satisfy that restriction.

**Dependency roles.** L4730 supplies the literal suffix factorization.
[[theory/g2_divergence/L4721_positive_potential_minimum/_index|L4721 supplies the positive-prefix condition]]
for the application to potential minimizers.

## How to verify

Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/equal_price/evidence/_index|exact forcing and entry checks]]:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/equal_price/evidence/main.py
```

## Roadmap

The bound is proved at author scope. The first unexcluded value 21
is not an existence statement. A minimum-conditioned tie or strictly
paid source remains open in the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/equal_price/_index|equal-price descent sketch]].
