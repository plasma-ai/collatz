---
name: theory/g0_cycles/L11670_single_phase_conductor_invariant
desc: "An integral single-phase signed dyadic seed and its literal orbit retain every prime power of a primitive native forcing."
tags: []
sources: []
id: L11670
statement: |
  Let d be a positive odd integer prime to 3, let X be an integer with gcd(X,d)=1, let a,b be nonnegative integers, and let c be an integer. If Y=(2^a X-cd)/2^b is a positive odd integer, then gcd(Y,d)=1. Every later accelerated 3x+d iterate has the same gcd with d. If this orbit reaches a cycle with positive exponent word W, then q(W)=d. Thus no such single-phase signed dyadic seed can cancel any prime power of the native conductor; the result has no bound on a,b,c or transient length.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T19:34:04Z
---

# theory/g0_cycles/L11670_single_phase_conductor_invariant

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11670_single_phase_conductor_invariant/_proof|_proof]]: The exact gcd proof for signed single-phase seeds and reached native cycles.

***

**Statement.** The integral signed seed and every later literal iterate
retain gcd 1 with the primitive native forcing; any reached cycle has
exactly that conductor. The [proof](_proof.md) is prime-power exact.

**Standing.** Author-recorded elementary proof, tier 0. No independent or
Lean warrant is claimed. At d=1 this says only that the seed is integral;
it does not force return, nontriviality or a rank decrease.

**Evidence.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/antiperiod_admission/evidence/main.py`.
The [[research/g0_cycles/nonaffine_words/antiperiod_admission/basin_limits|finite basin controls]]
test the invariant and preserve successful native returns without inferring
ordinary coverage.

## Roadmap

The stated invariant is proved. The
[[research/g0_cycles/nonaffine_words/antiperiod_admission/_index|ordinary supplier]]
still needs a literal useful target or a source exclusion. Multi-phase
cancellation is outside this single-phase statement.
