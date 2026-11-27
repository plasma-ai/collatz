---
name: theory/g2_divergence/L4954_rooted_shallow_pd_consumer/_proof
title: "Proof: a finite pd test and a source-rooted H2 counting criterion"
desc: |
  L4954: complete author-recorded argument with its scope and controls.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:40:00Z
---

# Proof: a finite pd test and a source-rooted H2 counting criterion

***

Use the conventions of [[theory/g2_divergence/L4954_rooted_shallow_pd_consumer/_index|the statement]].

Write z_s=T^s(x)+1. An odd shortcut step gives z_(s+1)=3z_s/2;
an even one gives z_(s+1)=(z_s+1)/2<=3z_s/2. Thus

```text
z_s <= (3/2)^s (x+1),
2^(3d_s-2s) <= (x+1)^3 (27/32)^s.
```

Since 27<32, the stated H(x) exists, and for all s>=H(x) the last
quantity is strictly below 2^(3d_0). Hence the remaining finite prefix
is the complete pd test. A uniform band cut can use
2^(3(b+2))*27^h<32^h for x in [2^b,2^(b+1)).

The finite sets retain the full pd guard and one of the fixed sources
1,...,N. Every literal source history has affine form
2^h*x=3^O*n+C, with all parity guards. Different visits and mergers are
deduplicated. Their selected count S=R(0) counts exactly the distinct
shallow-pd values in the prescribed prefixes and bands.

The elementary falling-factorial inequality gives (S)_3<=C3 and
S<=2+C3^(1/3). Thus the stated uniform bound makes the total number
of distinct shallow-pd values from those sources finite. A divergent H2
orbit has infinitely many such values, contradicting this bound by taking
B and H sufficiently large. No bound on the excursion size is used.

Conversely, if the selected counts for a fixed finite set of sources are
unbounded, one source has infinitely many distinct shallow-pd values.
Its orbit never repeats: a repeat in a deterministic map would leave only
finitely many distinct values. A nonrepeating positive integer orbit tends
to infinity, since every finite interval contains only finitely many of its
values. Its infinitely many selected values give cofinally many pd times
at that fixed depth bound. This proves the selected-count equivalence.

General H2 can occupy dyadic bands arbitrarily sparsely; o(B^3) alone is
not enough for this consumer. The moment bound must be uniform in both B
and H. A positive cycle contributes only finitely many distinct values, so
this argument preserves the 3x-1 and 5x+1 cycle controls. The finite pd
certificate uses 27<32; replacing three by five does not preserve that
inequality. No quinary exclusion is asserted. ∎
