---
name: theory/g1_tower/L3913_growing_prefix_guarded_extension
desc: Arbitrarily long isolated-zero prefixes admit growing banks and guarded ordinary extensions with smaller original sources.
tags: []
sources: []
id: L3913
statement: |
  Use shifted shortcut branches F_1(Y)=3Y/2 and F_0(Y)=(Y+1)/2.
  Let p start with 1, end with 0, contain no 00, and contain at least
  two ones. There exist integers j>=1 and b>=2, depending only on p,
  such that for every E,F>=1 a finite word a_(E,F) has the same odd
  count as W=p 1^E0 1^F0, length |W|+j, and satisfies
  F_a(2^j Y+b)=F_W(Y) identically. Fix such j,b and any K>=1 with
  3^K>2^(j+K). For every F>=3 there are arbitrarily large E and
  positive integers u<n realizing respectively 1^K a_(E,F) and W
  with a common final value. Their full original price is
  2^(j+K)/3^K<1. At the start t=|p|+E+1 of the final depth-F
  run one already has n<2^t. The original n varies with the extension;
  no admission statement for a fixed infinite H1 source is asserted.
status: proved
tier: 0
depends_on: [L3904, L3910]
created: 2026-10-28T01:15:06Z
updated: 2026-10-28T01:15:06Z
---

# theory/g1_tower/L3913_growing_prefix_guarded_extension

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3913_growing_prefix_guarded_extension/_proof|_proof]]: A finite-state padding choice transports the bank; compatible exponent congruences give full ordinary extensions.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
entire finite construction, conductor, positivity and original price.
It has not been independently reviewed or formally verified.

**Dependency roles.**
[[theory/g1_tower/L3904_equal_odd_bank_prefix_transport/_index|L3904 supplies the exact PE/PO transport rules]], and
[[theory/g1_tower/L3910_negative_pair_bank_contraction/_index|L3910 supplies the negative two-run bank from which transport starts]].

The prefix can contain arbitrarily many deep ramp or shallow-burst
windows. The result repairs finite positive-bank retreat by explicitly
paying its offset, but the exponent congruences select the original
source. The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/_index|mixed completion sketch]] keeps the missing fixed-source implication.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/evidence/_index|shared evidence]] checks 142 small prefixes, ten growing
ramp/burst extensions and two complete large ordinary word pairs.

## Roadmap

The stated finite-extension theorem is closed at author standing.
Forcing its guard, or a mixed replacement, on the occupied cell of one
fixed H1 source remains open.
