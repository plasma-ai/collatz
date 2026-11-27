---
name: theory/g0_cycles/L1067_height_two_unit_fold_supplier
desc: "A height-two unit crossing need not fold to a half-length word by any signed dyadic affine map of scale at most eight."
tags: []
sources: []
id: L1067
statement: |
  Let v be a positive exponent word of length t and total a with
  2^a>3^t. Let d_b(i) belong to {0,1,2}, for b=0,1 and
  0<=i<=t, with d_b(0)=d_b(t)=0. Suppose the literal word
  e_(bt+i)=v_i+d_b(i+1)-d_b(i)+(1-2b)*[i=t-1] has all
  letters positive. Let x_j be its rational odd-step cycle values.
  Suppose all x_j>1 and, for some i<t with d_0(i)=0 and
  d_1(i)=2, x_i-8*x_(t+i)=1. Then there exist j<2t,
  sigma in {-1,1}, k in {0,1,2,3}, b in Z, and a positive
  exponent word u of length t and total a, whose cycle start is
  sigma*2^k*x_j+b.
status: refuted
tier: 0
depends_on: []
created: 2026-10-24T20:23:41Z
updated: 2026-10-24T20:23:41Z
---

# theory/g0_cycles/L1067_height_two_unit_fold_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1067_height_two_unit_fold_supplier/_refutation|_refutation]]: Exact unit crossings, their cyclotomic-factor meaning, and a complete counterexample to bounded signed dyadic folding.

[[theory/g0_cycles/L1067_height_two_unit_fold_supplier/evidence/_index|evidence/]]: Exact unit witnesses, literal local folds, complete bounded-scale fold exclusion, and integer controls.

***

The [refutation](_refutation.md) gives an exact word with
$(t,a)=(23,37)$ and every cycle value greater than 5. Its sole
comparison crossing has $R=1$, so the small candidate $(R-1)/2$
vanishes. It also defeats every affine fold in the statement. Sharp
bounds on a shorter word's numerator reduce that second assertion to
3,086,958 exact candidates, all rejected by the deterministic odd-step
map. This is a complete finite verification of a counterexample, not a
cutoff on the translation $b$.

The proposed fold would have preserved the full conductor before
compression: repeat $u$ twice, then remove its literal repetition.
The failure therefore blocks a concrete repair of
[[theory/g0_cycles/L1066_alternating_binary_prefix_crossing/_index|L1066's
sign-crossing construction]] when prefix heights increase from one to two.
It does not refute arbitrary integer-only operations, larger or different
affine coefficients, targets with other totals, or L526.

**Standing.** Author-recorded exact refutation, tier 0. The companion
argument proves that the unit exception cancels precisely the plus
factor $2^a+3^t$ from the full cycle numerator. It does not exclude
divisibility by the remaining factor $2^a-3^t$.

**Evidence.** From the repository root, run
`uv run --no-sync python wiki/theory/g0_cycles/L1067_height_two_unit_fold_supplier/evidence/main.py`.
The entry point reconstructs the witnesses, verifies the full-conductor
identities, checks the complete affine-fold remainder and retains the
integer sign and multiplier controls.

## Roadmap

The stated supplier is false. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|uniform
cycle-exclusion sketch]] needs an operation that handles the remaining
minus factor and realizes a positive admissible word. Raising a finite
coefficient bound supplies no uniform selection or termination theorem.
