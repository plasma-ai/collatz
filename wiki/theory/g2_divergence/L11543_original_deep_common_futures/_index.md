---
name: theory/g2_divergence/L11543_original_deep_common_futures
title: Originally paid deep common futures on four families of heads
desc: A fixed original source joins the whole 9/8 graph after specified heads;
  its exact depth pays initial delays through 61, 76, 92 and 108.
tags: []
sources: []
id: L11543
statement: >-
  Let T be the positive shortcut map, z=x+1, I=110, J=101, and g=9/8.
  Suppose one positive ordinary n has an entire I/J future and starts
  I^k J I^r J^4 I J^3 for r=5,6, or
  I^k J I^r J^s I^3 J^4 I J^3 for r=7,8 and s>=2, with k>=1.
  Put Z=n+1, V=(5/6)g^k(Z+4)-1, Q=(27V+32)/64 and m=Q-1.
  Then m is one positive ordinary original with d(m)=3r-3,
  D(m)=9r-9 and a literal common future with H(Z)=(5Z+12)/2.
  Its source/H clocks at the join are (3r+20,3k+3r+26) for r=5,6
  and (3r+3s+29,3k+3r+3s+35) for r=7,8, measured from Q and H(Z).
  Hence m belongs to DIV intersect H2. Its original J9 price is strictly
  below J9(n) exactly for k<=61,76,92,108 respectively; at each larger
  k this formula is unpaid for every such input. A complete J9 minimum
  in DIV intersect H2 cannot have one of these paid heads and the entire
  I/J future. No acquisition of these heads or infinite positive
  realization of the input language is asserted.
status: proved
tier: 0
depends_on:
- L4936
- L4523
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T07:12:31Z
---

# Originally paid deep common futures on four families of heads

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11543_original_deep_common_futures/_proof|_proof]]: Original payment, guarded common-future identities and complete future depth.

***

The [proof](_proof.md) is author-recorded, tier 0. Here
\(d(x)=v_2(x+1)\), \(J_9(x)=(x+1)^9/2^{8d(x)}\), and
\(D(x)=\sup_{t\ge0}(3d(T^t x)-2t)\). H2 means cofinally bounded
complete D, and DIV means a positive orbit tending to infinity.

The source is declared and priced at the original input, once. Its
algebraic ancestors V and V/4 need not be paid. No later positive lift,
rational reference, or endpoint replaces this original.

[[theory/g2_divergence/L4936_first_run_paid_sources/_index|L4936 supplies the whole H graph and original entrance formula]].
[[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|L4523 supplies the complete proper minimum consumer]].
The [[research/g2_original_source_carry/original_atlas/_index|continuation sketch]]
keeps the missing unrestricted acquisition and joint full-depth supply explicit.

## Verification

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/original_atlas/evidence/main.py
```

The [[research/g2_original_source_carry/original_atlas/evidence/_index|shared exact evidence]]
checks whole prices, both coordinates, original clocks, native guards,
all-length loop identities, complete finite D and native controls. Finite
witnesses support the displayed identities; the proof supplies the all-length
reduction. No independent review is claimed.

## Roadmap

The stated restricted result is closed at author standing. Acquiring a useful
head from an arbitrary hypothetical complete minimum remains open.
