---
name: theory/g2_divergence/L4817_retained_bank_mass_supplier
title: "An open retained-bank supplier for one ordinary H2 source"
desc: "The finite retained-bank scale sum is a precise open arithmetic supplier; its bounded-source converse makes it equivalent to L528 relative to the retained Hardy consumer."
tags: []
sources: []
id: L4817
statement: |
  For every positive integer n whose shortcut 3x+1 history has
  cofinally many full pd times of depth at most some fixed V, there
  exist increasing unbounded integer cuts N_j>=1 and integers J_j>=0
  with N_j*4^(-J_j)<=1 such that the bank costs v_(j,r) constructed
  from this same history and these cuts in L4816 satisfy
  sup_j sum_(0<=r<J_j) v_(j,r)<infinity. The bound may depend on n,V.
  All original successor equations, source u^n, terminal monomials and
  full pd restrictions are retained for every cut.
status: open
depends_on: [L4816, L4405]
created: 2026-10-27T14:18:00Z
updated: 2026-10-27T14:29:14Z
---

# An open retained-bank supplier for one ordinary H2 source

[[theory/g2_divergence/_index|..]]

***

**Standing.** Open. No verification tier is claimed.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/_index|The retained phase-bank argument]] explains this result's role in the open logarithmic mass supplier.

## Roadmap

The displayed supplier is open; it is called PB on the research page.
By [[theory/g2_divergence/L4816_retained_phase_bank_budget/_index|L4816's finite budget]],
it implies bounded M_(N_j). The retained
[[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|L4405 consumer]]
then forces boundedness, using L4404. These consumers retain their
author standing and focused refutation-failed, ungraded examination.
Conversely L4816 proves the supplier on every bounded actual H2
history, even with the stronger envelope (2K+2p+2)2^(-r).
Thus, relative to that consumer, the statement is equivalent to L528
on the actual H2 class. It is not a strictly weaker keystone.

The pointwise exponential envelope is not required in the open
statement. Summing the exact bank window identity instead yields
the equivalent finite expression

```text
sup_m sum_(r<J_m) [v_(0,r)+
    sum_(1<=j<=m)(T_(j,r)-K_(j,r)-Gamma_(j,r))] < infinity.
```

Every inner sum is finite. The missing input is a bound on this
signed debt from one ordinary source, paying both endpoint terms,
all new scale rows and full-pd membership changes. The current
controls reject replacing Gamma by column sizes, a single collapsed
residual, or the sum of its separate parity energies. No tested
counterexample refutes the full bank supplier, and no ternary
arithmetic estimate establishes it. Its finite construction and
exact parity cross-block expansion are on the research page.
