---
name: theory/g2_divergence/L4869_negative_lag_original_reset
title: "A paid original reset after a negative odd-count lag"
desc: "An initial 9Y-1 guard and an actual output clearing word give a zero-lag reset whose signed offset is smaller than the original; the clearing word is not forced."
tags: []
sources: []
id: L4869
statement: |
  Let T be shortcut 3x+1 and let n be a positive odd ordinary integer with
  actual prefix 1^r011, r>=2. Put h=(n-1)/2 and n+1=2^r u with u odd.
  At clocks r+3,r+2 write X=T^(r+3)(n), Y=T^(r+2)(h), so X=9Y-1.
  Suppose d=3q+2, q>=2, is an initial odd-run length of Y, and write
  Y=2^d v-1. After d steps the formal odd-count lag is 1-q and
  X_d=3^(1-q)Y_d+beta_q, beta_q=3^(1-q)-7.
  The odd-denominator rational orbit of beta_q reaches its first integer
  M after exactly q-1 odd steps, in a finite word of length ell.
  One has abs(M)<n. If the actual Y_d has at least ell initial zeros,
  then T^(r+3+d+ell)(n)=T^(r+2+d+ell)(h)+M and the original odd-count
  lag is zero there. A negative M is a signed offset, not a positive
  companion. The required zeros are not automatic: for every odd q>=3,
  n=2^(3q+7)-5 has the displayed trigger, input runs at most two and
  all input values through the trigger at least n, but Y_d has exactly
  one initial zero while ell>=q-1>1.
status: proved
tier: 0
depends_on: [L4859]
created: 2026-10-27T19:15:00Z
updated: 2026-10-27T19:17:30Z
---

# A paid original reset after a negative odd-count lag

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4869_negative_lag_original_reset/_proof|_proof]]: Complete original payment, conditional clearing and an exact missing-zero family.

[[theory/g2_divergence/L4869_negative_lag_original_reset/evidence/_index|evidence/]]: Deterministic finite domains, exact controls and limits of the mathematical checks.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes the stated result at its explicit hypotheses. No independent examination or L528 proof is claimed.

**Dependency roles.** [[theory/g2_divergence/L4859_half_source_paid_anchors/_index|L4859 supplies the complete initial guard and its original-clock formulas]], re-derived in the proof. No Subspace Theorem input is used.

## Roadmap

The stated result is complete at author standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|source-preserving sketch]] keeps actual occurrence, complete timing and the escaping-lag branches separate. No strictly weaker keystone is claimed.

## How to verify

Read the exact statement and [proof](_proof.md). From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4869_negative_lag_original_reset/evidence/main.py
```

The [[theory/g2_divergence/L4869_negative_lag_original_reset/evidence/_index|evidence scope]] states the exact finite domain and its limits.
