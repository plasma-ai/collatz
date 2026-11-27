---
name: theory/g0_cycles/L2180_all_phase_prefix_realization
desc: >-
  L2180: Every finite allowed exponent prefix occurs in ordinary numerators with the specified denominator and all-phase residue.
tags: []
sources: []
id: L2180
statement: >-
  Fix delta>=2, M=2^delta-1 and a positive integer d coprime to 6M. Every finite word of positive exponents e_i=1 modulo delta is realized by a rational 3x+1 trajectory n_i/d with n_i ordinary positive odd integers, n_i>d, gcd(n_i,d)=1 and n_i=-d modulo M at every phase. For a reduced positive rational periodic cycle with these all-phase residues, every exponent is 1 modulo delta. More generally, for any reduced positive odd rational unit cycle, G=gcd_i(n_i+d) is even, gcd(G,d)=1 and G divides 2(2^H-1), where H=gcd_i(e_i-1)>0. None of these assertions supplies periodic closure for the constructed prefixes or the bound G<=2d.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:12:40Z
---

# theory/g0_cycles/L2180_all_phase_prefix_realization

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2180_all_phase_prefix_realization/_proof|_proof]]: Complete author-recorded proof, with exact hypotheses, controls and limitations.

***

The [proof](_proof.md) gives the exact argument and its scope. This is an
author-recorded result, tier 0; it has no independent review or Lean warrant.
It supplies no whole-target solution of L526.

The [[research/g0_cycles/shared_integer_values/moment_closure/_index|moment-closure sketch]] states how this result changes
the attempted integer cycle replacement and what remains unproved.

**Evidence.** The proof is self-contained. The linked research page supplies
exact calibration controls and their rerunnable checks, without treating a
finite calibration as the proof of the quantified statement.

## Roadmap

The stated result is complete at author standing. The linked research sketch
retains the separate unit-specific recurrence or closed-return obligation.
