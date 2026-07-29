---
name: wall/wallb/d2_d3/L248_growth_amortization/leads/chain_supply_entropy_budget/evidence
desc: |
  Probe for the chain-supply entropy budget: the exact bitlen law
  residuals along 12 consecutive horizon hops from a 401-bit shallow
  start, the flat-hop cost 1 - H2(1/L3), the critical shrink factor
  lambda* by bisection, the affordability function g, and the
  committed constructor's distance from the ceiling. A computation
  record for a heuristic lead — it prints its constants and exits 0;
  it gates no claim.
tags: []
sources: []
created: 2026-07-27T16:35:11Z
updated: 2026-07-27T16:35:11Z
---

# wall/wallb/d2_d3/L248_growth_amortization/leads/chain_supply_entropy_budget/evidence

[[wall/wallb/d2_d3/L248_growth_amortization/leads/chain_supply_entropy_budget/_index|..]]

[[wall/wallb/d2_d3/L248_growth_amortization/leads/chain_supply_entropy_budget/evidence/main.py|main.py]]:
The probe entry point: prints the exact law-(*) residuals, the entropy
constants (1 - H2(1/L3) = 0.050044, lambda* = 0.9653844), the schedule budget,
and the constructor comparison as JSON; exit 0.

***

Run `python main.py` from this directory (stdlib only; no imports
beyond math/json). The printed VERDICT states the heuristic rung in
full; nothing here is a proof.
