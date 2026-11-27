---
name: theory/g0_cycles/L2362_all_repetition_pair_exchange
desc: "Every pair of actual repeated sum rows has an absolute-order exchange, with exact group clocks, for every repetition count."
tags: []
sources: []
id: L2362
statement: |
  Let a primitive positive ordinary constant-height 3x+f source have
  H>=1, positive odd f, half-word gamma^k with gamma primitive, k>=2,
  half-length t and half-total a, and odd total reversal parity.
  For any distinct physical rows separated by multiples of |gamma|,
  group the full half-word at their differing flags. The number of groups
  is nonzero and even. With Delta_j=X_j-Y_j, Sigma_j=X_j+Y_j,
  G=3^t/2^a, one has product Sigma_j=-G*product Delta_j.
  Thus every pair has at least two complete group absolute-order exchanges
  and a cut with opposite-sign W values. At the actual cuts
  nu2(Delta_j)=A_j+1 and V_(j+1)=eta_j*3^N_j*U_j, and the terminal mean
  has nu2(3V-f*(2^H-1))=alpha+A_next>=2H+2. For even k and actual d=den(W/(f*(2^H-1)))>3, regrouping
  into gamma^(k/2) twice preserves the exact-denominator, ternary and
  signed-root identities of L2354, hence Q(d): -1 in <4,9> modulo d.
  No exact original denominator or Q conclusion is asserted for general
  odd-row pair groups.
status: proved
tier: 0
depends_on: ["L2354"]
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:05:28Z
---

# theory/g0_cycles/L2362_all_repetition_pair_exchange

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2362_all_repetition_pair_exchange/_proof|_proof]]: Multiplication of the full cyclic pair relations proves exchange at actual group cuts.

[[theory/g0_cycles/L2362_all_repetition_pair_exchange/even_regrouping|even_regrouping]]: Grouping an existing even repetition into two equal blocks preserves the exact mean clocks.

***

**Significance.** The full pair product replaces a cut-alignment or row-count supplier. L2354 is consumed only for the exact-denominator and root extension after the separately justified even regrouping.

**Dependency roles.** [[theory/g0_cycles/L2354_exact_two_copy_mean_clocks/_index|L2354 supplies the exact denominator and root argument extended by even regrouping]].


**Standing.** Author-recorded, tier 0. No independent verification and no solution of E_min is asserted.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/evidence/_index|The evidence contract distinguishes exact source checks, finite certificates and the written uniform arguments]].

## Roadmap

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/_index|The complete-source argument retains the remaining arbitrary-prefix and full-conductor gaps]].
Primitive-sum actual-difference-conditioned cancellation remains separate.
