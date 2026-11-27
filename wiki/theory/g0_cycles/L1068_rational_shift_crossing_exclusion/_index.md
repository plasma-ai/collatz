---
name: theory/g0_cycles/L1068_rational_shift_crossing_exclusion
desc: "An integral average exponent along a cyclic shift forces a nonzero sign crossing; discrepancy at most two excludes an integer cycle."
tags: []
sources: []
id: L1068
statement: |
  Let w=(e_0,...,e_(K-1)) have positive integer letters, A=sum(w),
  Delta=2^A-3^K, and rational rotation values x_k=rho_k/Delta.
  Suppose 1<=tau<K, K divides tau*A, and w is not invariant under
  cyclic shift by tau. Put c=tau*A/K, S_k=sum_(j=0)^(tau-1)e_(k+j),
  h_k=S_k-c, and R_k=x_k-2^h_k*x_(k+tau), with cyclic indices.
  Every R_k is nonzero, and some k has R_k>0>R_(k+1). At every
  such crossing, h_k>=1 and 0<3R_k<2^h_k-1. If max_k h_k<=2,
  one obtains 0<R_k<1 with odd numerator rho_k-2^h_k*rho_(k+tau)
  over the original Delta. Consequently w gives no integer cycle,
  of either sign. The conclusion is uniform in K and word order.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T21:48:31Z
updated: 2026-10-24T21:48:31Z
---

# theory/g0_cycles/L1068_rational_shift_crossing_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1068_rational_shift_crossing_exclusion/_proof|_proof]]: Nonvanishing, multiplicative balance around shift orbits, and a small odd residual at a transported crossing.

[[theory/g0_cycles/L1068_rational_shift_crossing_exclusion/evidence/_index|evidence/]]: Complete finite word-and-shift diagnostics, exact crossing residuals, and integer sign and multiplier controls.

***

The [proof](_proof.md) uses a product of positive comparison scales
equal to one around each orbit of the shift. The shift need not be an
involution: three-way and higher splits work over the rationals.

For $K=2t$, $A=2a$, and $\tau=t$, the hypothesis becomes
$\max_k S_k\le a+2$. This contains
[[theory/g0_cycles/L1066_alternating_binary_prefix_crossing/_index|L1066's
binary-prefix family]], without requiring its base or decoration.
The odd-length word $(1,2,3)$ also satisfies the theorem, with
$\tau=1$, $h=(-1,0,1)$, and crossing residual $3/37$.

**Standing.** Author-recorded proof, tier 0. Coprime totals admit no
proper shift with integral average. Large discrepancy remains outside
the sufficient size condition. No uniform coverage of all words follows.

**Evidence.** From the repository root, run
`uv run --no-sync python wiki/theory/g0_cycles/L1068_rational_shift_crossing_exclusion/evidence/main.py`.
The finite diagnostics check every eligible non-invariant shift for
words of lengths two through eight over $\{1,2,3\}$, the displayed
examples, and the integer controls. The proof supplies uniformity.

## Roadmap

The stated exclusion has no remaining proof obligation. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/_index|cycle
reconstruction argument]] still needs a rule for coprime totals and
for crossings at larger discrepancy.
