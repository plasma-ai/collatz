---
name: theory/g0_cycles/L1071_constant_magnitude_half_sum_fold
desc: "A constant absolute half discrepancy permits a literal half-length cycle fold when the averaging denominator is coprime to the smaller conductor."
tags: []
sources: []
id: L1071
statement: |
  Let w=(e_0,...,e_(2t-1)) have positive integer letters, sum 2a,
  Delta=2^(2a)-3^(2t)>0, and rotation values x_k=rho_k/Delta.
  Put h_k=sum_(j=0)^(t-1)e_(k+j)-a, D=2^a-3^t. Suppose
  |h_k|=H>=1 for every k. Then v_k=(e_k+e_(k+t))/2, 0<=k<t,
  are positive integers of total a, and
  z_k=(x_k+2^h_k*x_(k+t))/(1+2^h_k) is their literal rational
  cycle, with z_(k+t)=z_k and 2^v_k*z_(k+1)=3*z_k+1.
  If every x_k is an integer and gcd(2^H+1,D)=1, every z_k is
  a positive odd integer. If some z_k=1 then every x_k=1.
  Thus any nontrivial integer cycle satisfying these hypotheses gives
  a nontrivial integer cycle with primitive odd period at most t.
  In particular it cannot be a nontrivial cycle of least odd period.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T22:17:44Z
updated: 2026-10-24T22:42:19Z
---

# theory/g0_cycles/L1071_constant_magnitude_half_sum_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/_proof|_proof]]: Literal barycentric folding, the denominator intersection, and the exact boundary at changing half discrepancies.

[[theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/evidence/_index|evidence/]]: Exact literal half folds, their parameter coverage, changing-height and normalization countertests, and signed integer controls.

***

The [proof](_proof.md) normalizes the twisted half sum by its forcing
coefficient. Full integrality of the original orbit and the coprime
denominator condition make the resulting literal cycle integral.
The target belongs to the original positive Collatz class, and both
its displayed odd length and exponent total are halved. Positivity
excludes a nontrivial lift from the target value 1.
For a repeated source presentation, the proof shows that its
repetition count must be odd and the target's primitive odd period
is at most half the source's primitive odd period. Thus the strict
decrease is not inferred from displayed lengths alone.

For $H=1$ or $H=3$, the denominator $2^H+1$ is a power of three,
so the coprimality condition is automatic. A nontrivial cycle of
globally least odd period therefore cannot have either constant
absolute discrepancy. This does not exclude every cycle in every
constant-discrepancy class without the stated gcd condition, and it
does not supply such a profile for an arbitrary hypothetical cycle.

**Standing.** Author-recorded proof, tier 0. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/_index|reconstruction
argument]] retains the exact failure of this normalization at changing
heights. No uniform descent or proof of L526 is claimed.

**Evidence.** Run
`uv run --no-sync python wiki/theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/evidence/main.py`.
It checks all 27,990 parameter words in its declared finite family,
the literal target and denominator bounds, the two unit witnesses,
the height-three carry obstruction, the normalization-repair failure,
and the integer sign and multiplier controls. The proof supplies
the universal conclusion.

## Roadmap

The scoped fold has no remaining proof obligation. To extend the
operation to changing heights requires a correction that preserves
the constant forcing and an actual positive odd target word. Coprime
totals, which admit no integral half split, remain a separate gap.
