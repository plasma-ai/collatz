---
name: theory/g2_divergence/L4859_half_source_paid_anchors
title: Paid rational anchors on actual half-source departures
desc: Complete first departures of the fixed half-source and two original-price theorems for positive rational anchors.
tags: []
sources: []
id: L4859
statement: |
  Let T be the positive shortcut 3x+1 map and n>=3 be odd,
  h=(n-1)/2, n+1=2^r u with u odd. At clocks r+1,r the pair is
  X=3z+1, z=(3^(r-1)u-1)/2. Odd z gives an immediate merger.
  Otherwise put q=floor(v2(z)/2). After q actual 10/00 loops the
  two exits are X'=3^q Y'+(1-3^q)/2 if v2(z)=2q, and
  X'=3^(q+2)Y'+(7-3^(q+2))/2 if v2(z)=2q+1.
  For these escape centers c=(3^a-kappa)/(2*3^a), with
  (a,kappa)=(q,1) or (q+2,7), the rational shortcut orbit first reaches
  a positive integer M in finite time, after exactly a odd steps.
  If r>=2 and the actual pre-exit input after the q loops is at least n,
  then M<n. Independently of this floor, if n has initial word 1^r011
  with r>=2, put Y0=(3^r u+1)/8 and a=v2(Y0)+1. The same original
  pair reaches X=3^a(Y-c_a), c_a=(3^a+1)/(2*3^a), at clocks
  r+a+3,r+a+2. Its first ordinary positive rational-orbit value M_a
  also satisfies M_a<n, without any forward-floor hypothesis.
  For any of these centers, if ell is its first-integer time and
  the actual X has ell initial zeros, the same fixed h reaches
  Y'=X'+M after ell steps. No occurrence of those zeros is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:42:01Z
---

# Paid rational anchors on actual half-source departures

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4859_half_source_paid_anchors/_proof|_proof]]: Complete argument, hypotheses and limitations of the claim.

[[theory/g2_divergence/L4859_half_source_paid_anchors/evidence/_index|evidence/]]: Exact arithmetic checks and their finite mathematical scope.

***

**Standing.** Author-recorded, tier 0. The complete
[proof](_proof.md) establishes the stated conditional result or obstruction.
No independent examination, formal verification or whole-L528 proof is claimed.



## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|actual-return sketch]] explains the
role of this result and retains the source-wide occurrence and terminal gaps.
The stated result is complete at author standing; it does not supply a
return sequence on an arbitrary hypothetical divergent H2 original.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4859_half_source_paid_anchors/evidence/main.py
```

The [[theory/g2_divergence/L4859_half_source_paid_anchors/evidence/_index|evidence scope]] separates
exact finite checks from the universal deductions in the written proof.
