---
name: theory/g2_divergence/L4866_finite_clock_bank_renewal/evidence
title: "A complete renewal bound for a finite bank of relative clocks — evidence"
desc: "Re-runnable exact finite checks, with their mathematical scope and limitations."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:16:24Z
---

# A complete renewal bound for a finite bank of relative clocks — evidence

[[theory/g2_divergence/L4866_finite_clock_bank_renewal/_index|..]]

[[theory/g2_divergence/L4866_finite_clock_bank_renewal/evidence/main.py|main.py]]: ...

***

Run the card's command from the repository root. The exact rational
constant checks cover m=1,...,100; the universal inequalities are proved
analytically. Complete ordinary histories start at 27,31,97,1819,23547,
31435423 and their fixed half-sources, with offsets 0,1. Their observed
finite maxima check the implementation, not an infinite renewal supplier.

The local reset pairs x=2^(3q)-5,y=x+1, for q=4,8,16,32,64, have
return-free stretches of lengths 7,19,43,91,187 for B=1 and offsets
-2,...,2 in the documented finite windows. The general all-u argument in
the proof connects this local computation to the paid originals of L4862;
the local u=1 tests alone do not establish that connection.

The driver uses Python integers, fractions and `tools.Checker`, runs in
under a minute, and uses the same domain in quick mode. It has no external
inputs. No finite test establishes occurrence, a cofinal bound, or L528.
