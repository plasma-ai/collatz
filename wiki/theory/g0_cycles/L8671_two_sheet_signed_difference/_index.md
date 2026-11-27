---
name: theory/g0_cycles/L8671_two_sheet_signed_difference
desc: "L8671: A connected two-sheet common-forcing profile supplies an odd-reflection signed difference cycle, with a necessary exact ternary valuation."
id: L8671
statement: >-
  In the grouped construction of L8670 with m=3 and gcd(K,E)=2,
  assume a connected cycle of positive odd integers with common odd
  forcing part A. If A=1, the exponent word repeats a word of length
  K/2. Otherwise A=2^t+1 for a unique t>=1, and the two levels in
  each phase differ by t. Let X_j and Y_j be the actual lower-level
  and higher-level values and let sigma_j=+1 or -1 according as
  successor preserves or exchanges these labels. With the positive
  folded exponents b_j of L8670, z_j=2^t X_j-Y_j is a nonzero odd
  integer and 3z_j+c(2^t-1)=sigma_j 2^b_j z_(j+1),
  product_j sigma_j=-1, and sigma_j=-1 implies b_j>=t+1.
  For c=1 any such signed closed walk visits a negative odd z with
  -(2^t-1)/3<z<0 and has v_3(z_j)=v_3(2^t-1) at every vertex.
status: proved
tier: 0
depends_on: [L8670]
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# theory/g0_cycles/L8671_two_sheet_signed_difference

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8671_two_sheet_signed_difference/_proof|_proof]]: Two dyadic weights determine the level separation; successor exchange gives the signed row and connectedness forces odd exchange parity.

***

[[theory/g0_cycles/L8670_grouped_literal_descent/_index|L8670 supplies
the grouped weights and positive folded exponents]], even when the
averages are not integers. The [proof](_proof.md) keeps the complementary
difference of the same two integer values.

**Standing.** Author-recorded, tier 0. No uniform exclusion of the
signed graph is included. The offset-59 cycle through 133 is a native
integer check of the forcing term.

## How to verify

Read the paired-row subtraction and run the
[[research/g0_cycles/shared_integer_values/cyclic_algebra/evidence/_index|paired
identities and signed native control]].

## Roadmap

The reduction and necessary valuation are complete. The
[[theory/g0_cycles/L8674_saturated_anchor_return/_index|saturated return supplier]]
would give a uniform exclusion of the resulting target graph; it is open.
