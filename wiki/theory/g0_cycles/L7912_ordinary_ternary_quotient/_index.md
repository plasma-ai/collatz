---
name: theory/g0_cycles/L7912_ordinary_ternary_quotient
desc: "The joint ordinary source gives a positive periodic ternary quotient, with exact D closure but generally variable forcing."
tags: []
sources: []
id: L7912
statement: |
  Let one positive ordinary primitive forcing-d cycle for multiplier 3
  have odd-value period 2t and exponent total 2a, where d is positive
  odd and coprime to 3. In its coupled coordinates P,Q,S=P+Q,U=P-Q,
  H=abs(h), and positive exponents alpha of total a, put
  B_i=S_i/3 if H_(i-1) is odd, and B_i=abs(U_i)/3 otherwise.
  Then B is an ordinary integer t-periodic row with 0<B_i<S_i.
  Its forcing f_i=2^alpha_i*B_(i+1)-3B_i satisfies
  (2^a-3^t)B_0=sum_i 3^(t-1-i)2^(sum_(j<i)alpha_j)f_i.
  This asserts variable forcing, not literal forcing d*low(B_i).
status: proved
tier: 0
depends_on: [L2100]
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:16:11Z
---

# theory/g0_cycles/L7912_ordinary_ternary_quotient

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7912_ordinary_ternary_quotient/_proof|_proof]]: The preceding height parity chooses a numerator divisible by three, and symmetry gives an ordinary positive periodic row.

***

The [proof](_proof.md) uses both rows of one ordinary source.
[[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100 supplies the coupled recurrences and their exchanged seam]].

**Standing.** Author-recorded proof, tier 0. The construction changes
antiperiodicity into periodicity while preserving ordinary positive
values. Its forcing need not be positive or a power of two times d.
It does not prove the ordinary unit rectification supplier.

**How to verify.** Read the proof and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|ternary quotient evidence]].
It checks all source and target columns through the finite upper boundary.

## Roadmap

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/ternary_corrections|ternary correction account]]
constructs full ordinary repairs on inhabited changed-forcing cells
and refutes preserving every already literal seed edge. The missing
unit-source existence theorem is still the full-D selection step.
