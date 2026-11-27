---
name: theory/g2_divergence/L4860_half_source_return_mergers
title: Actual half-source returns and original mergers
desc: Guarded return words extend a paid original merger through arbitrarily many variable-length expanding loops.
tags: []
sources: []
id: L4860
statement: |
  For the positive shortcut map T, define E=000111110, E'=101101100,
  C=110, C'=101, F=0101000, F'=0000011, U_q=EC^qF and
  V_q=E'(C')^qF', q>=0. For any positive odd original n with
  h=(n-1)/2 and r>=2, put P_r=1^r011000, Q_r=1^(r-1)001101.
  If the actual initial word of n is P_r U_(q1)...U_(qk)001, for
  any finite list of nonnegative q_j including the empty list, the
  same h has output word Q_r V_(q1)...V_(qk)100, and the two
  orbits merge at those endpoints. Thus 0<h<n is a common-future
  original. For r>=10 and all q_j>=29, every displayed original
  input prefix has homogeneous multiplier at least one, so its
  actual value stays at least n throughout that prefix. The empty
  list has this property already for r>=9.
  If instead the actual tail after P_r is an infinite concatenation
  of U_q, the same h has the corresponding V_q tail, has full depth
  envelope at most nine after Q_r, and diverges if and only if n
  diverges. No infinite ordinary realization or unrestricted
  acquisition of this literal language is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:42:01Z
---

# Actual half-source returns and original mergers

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4860_half_source_return_mergers/_proof|_proof]]: Complete argument, hypotheses and limitations of the claim.

[[theory/g2_divergence/L4860_half_source_return_mergers/evidence/_index|evidence/]]: Exact arithmetic checks and their finite mathematical scope.

***

**Standing.** Author-recorded, tier 0. The complete
[proof](_proof.md) establishes the stated conditional result or obstruction.
No independent examination, formal verification or whole-L528 proof is claimed.

**Comparison.** [[theory/g2_divergence/L4553_finite_affine_h2_transport/_index|L4553]]
supplies a broader finite-affine transport theorem, but the proof here
uses only explicit run lengths and guarded word identities. The source
price is the original h=(n-1)/2, not a smaller later endpoint.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|actual-return sketch]] explains the
role of this result and retains the source-wide occurrence and terminal gaps.
The stated result is complete at author standing; it does not supply a
return sequence on an arbitrary hypothetical divergent H2 original.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4860_half_source_return_mergers/evidence/main.py
```

The [[theory/g2_divergence/L4860_half_source_return_mergers/evidence/_index|evidence scope]] separates
exact finite checks from the universal deductions in the written proof.
