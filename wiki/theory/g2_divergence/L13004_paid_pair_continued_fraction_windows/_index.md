---
name: theory/g2_divergence/L13004_paid_pair_continued_fraction_windows
title: "Paid pairs force continued-fraction quotients and finite empty windows"
desc: "An exact native-power quotient scan excludes all complete paid pairs on two finite scale intervals; its implication is necessary, not an acquisition converse."
tags: []
sources: []
id: L13004
statement: |
  For distinct positive rationals y,y', let y'/y=R/S be reduced,
  H=max(R,S), CS=non6(RS(R-S)) and rho=CS/H. If rho<1/2,
  there are a,b>=1 and {p,p'}={2,3}, with p^a,p'^b<=H, such that
  the regular continued fraction of max(p^a/p'^b,p'^b/p^a) has a
  non-leading partial quotient c>1/rho-2. For X>=1, suppose both
  reduced denominators are <=X^(3/2), both values are in(0,2X],
  max(y,y')>=X/2 and Jstar=max(y,y')rho<=X^(15/16).
  No such pair exists for X in[2^429,2^445) or[2^450,2^601).
  If one positive original on an ordinary shortcut-three orbit pays
  its upper value and denominator bodies at t<t', with L=t'-t,
  r=log_2(3/2), alpha=1-3r/2, and X=X_t, then
  L<=[4log_2(X+1)+1]/alpha and
  log_2(X_t'+1)<=[1+4r/alpha]log_2(X+1)+r/alpha.
status: proved
tier: 0
depends_on: [L12988]
created: 2026-10-30T12:18:36Z
updated: 2026-10-30T12:26:40Z
---

# Paid pairs force continued-fraction quotients and finite empty windows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13004_paid_pair_continued_fraction_windows/_proof|_proof]]: Complete author-recorded proof of L13004, with the finite and source-conditioned scopes separated.

[[theory/g2_divergence/L13004_paid_pair_continued_fraction_windows/evidence/_index|evidence/]]: Regenerating exact checks for the declared scope of L13004.

***

**Standing.** Author-recorded, tier0. The general reduction and glide estimate
have complete elementary proofs. The two finite intervals also use the exact
regenerating computation in the evidence entry point. No independent audit,
effective global ceiling or exclusion of a divergent orbit is asserted.

**Dependency roles.** [[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988 identifies the complete original-row price and transported denominator]].

A large quotient alone does not supply a source divisor, an observed support
set, a legal local row or its next payment. The windows are not barriers to
all schedules: endpoint payments may jump across them.

## How to verify

Read the [proof](_proof.md), then from the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L13004_paid_pair_continued_fraction_windows/evidence/main.py`.
This regenerates every maximum with GMP integers and compares the101-bit case
against a separate Python enumeration. It takes about a minute with a C
compiler, pkg-config and GMP development files. The optional `--quick` covers
only the101-bit comparison and explicitly does not certify the large windows.

## Roadmap

The finite theorem is complete at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/continued_fraction_windows|The source-conditioned extension problem and conditional consumer]]
remain distinct from this necessary bound.
