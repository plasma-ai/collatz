---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/assets
desc: "Complete padding words for the anchor counterexample and an order-two matched calibration."
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/assets

***

The two strings in [fixtures.json](fixtures.json) are read as sequences of
single decimal padding entries.

- **anchor_counterexample:** the full 179-entry word obtained by varying
  padding order with fixed count and sum. It refutes the anchor-only
  rational supplier and admits an internal physical certificate.
- **higher_order_calibration:** the full 1147-entry word found by sampling
  padding orders at fixed count and sum, then selecting the exact order-two
  valuation branch. It is a successful first test of the physical supplier.

These are exact input witnesses, not cached success records. No discovery
search is needed: the entry point recomputes the map, full physical orbit,
matching, valuations, minima and required segment comparisons directly
from each string.
