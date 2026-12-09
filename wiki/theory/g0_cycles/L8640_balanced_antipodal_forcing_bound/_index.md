---
name: theory/g0_cycles/L8640_balanced_antipodal_forcing_bound
desc: "Exact positive forcing bounds the balanced antipodal error; a paired rational witness refutes unconditional monotonicity."
id: "L8640"
statement: |
  Let x_i be a positive rational cycle of the native 3x+1 map,
  with exponents e_i and even total counts K=2k,A=2a.
  Put E=sum_i ln(1+1/(3x_i)), E_i=sum over the next k positions,
  f_i=sum of the next k exponents minus a, and
  ell_i=log2(2^f_i*x_(i+k)/x_i).
  Then ell_i=(E_i-E/2)/ln2 and
  abs(ell_i)<=E/(2ln2)<=sum_i(1/x_i)/(6ln2).
  If d=-f_i>0 and x_(i+k)=2^d*x_i-M with M>0, then
  M<=2^d*x_i*E/2. The sign of ell_(i+1)-ell_i is the sign of
  x_i-x_(i+k), not an unconditional negative sign at d>0.
  The primitive positive rational paired cycle with block labels
  0000000222 has K=26,A=46 and at position16 has f=-1,
  x_i=7221054118237/1937910809981
  >x_(i+k)=6550881846653/1937910809981, giving a strict increase.
  No ordinary nontrivial cycle or ordinary-scope counterexample is claimed.
status: "proved"
depends_on: []
tier: 0
created: 2026-10-29T13:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L8640_balanced_antipodal_forcing_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8640_balanced_antipodal_forcing_bound/_proof|_proof]]: Exact positive forcing bounds the balanced antipodal error; a paired rational witness refutes unconditional monotonicity.

[[theory/g0_cycles/L8640_balanced_antipodal_forcing_bound/evidence/_index|evidence/]]: Exact replay of the stated L8640 domain.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is in [_proof.md](_proof.md). No independent verification is claimed.

The bound follows directly from the native cycle equations. The [[research/g0_cycles/nonone_returns/crossing_seeds|unique-crossing reduction]] uses negative-carry absorption and does not require the refuted monotonic extension.

The [[research/g0_cycles/nonone_returns/fuel_packets/_index|fuel and complete-return argument]] states the route to the restricted ordinary-cycle exclusion and its remaining cumulative-price gap.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8640_balanced_antipodal_forcing_bound/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/fuel_packets/evidence/_index|shared evidence account]] gives exact domains, arithmetic and limitations. A successful finite replay confers no independent tier.

## Roadmap

The stated antipodal forcing bound and monotonicity counterexample are closed at author standing (tier 0; no independent review or Lean formalization). Closing the cumulative-price gap in [[research/g0_cycles/nonone_returns/fuel_packets/_index|the fuel-packets sketch]] remains open.
