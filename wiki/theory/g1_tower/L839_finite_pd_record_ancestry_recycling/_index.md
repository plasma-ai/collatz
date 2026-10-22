---
name: theory/g1_tower/L839_finite_pd_record_ancestry_recycling
desc: |
  Exact natural pd profiles recycle initial live-wire origins
  across increasing finite depth floors. One transplanted profile
  makes two consecutive advances through the same bounded ancestry
  set. A deletion separates live labels from functional dependence.
tags: []
sources: []
id: L839
statement: |
  For (a,N) equal to (3,7) or (10,10), let v be the word with
  consecutive one-run lengths d_i=5(a+i), 0<=i<N, separated by
  single zeros. Put L=|v|, O=sum_i d_i, M=L+3O, and let
  n=[-C(v)*(3^O)^(-1)]_(2^M), with the positive cylinder carry
  C_0=0 and C_(j+1)=3^(v_j)C_j+v_j*2^j.
  Use shortcut T and d(x)=v_2(x+1); a time p is pd when
  3d(T^(p+j)n)<=3d(T^p n)+2j for every j>=0.
  For (a,N)=(3,7), times p=105 and q=143 are pd with depths
  24 and 27; for (a,N)=(10,10), times p=493 and q=581 are
  pd with depths 54 and 57. In each case every pd time in
  (p,q] has depth at least d(T^q n).
  Label all one bits of the initial odd core (n+1)/2^(5a)
  by their positions and propagate labels and fresh carrier origins
  through every complete maximal-run grid using L838's live-wire
  union convention. Let S_i be the initial labels reaching product
  positions 1,...,d_(i+1) in reset i, and U_i=union_(j<=i) S_j.
  In the first case S_4=U_3=U_4 has 45 members and maximum 74.
  In the second S_7=U_6=U_7 has 151 members and maximum 304.
  Thus the reset traversed between each marked pair introduces
  no new initial live-wire origin into its forced block.
  In the first case the initial core has a one at position 94,
  absent from U_4, yet n and n-2^109 first differ in actual
  parity at time 109, strictly between p and q.
  There is also the following explicitly constructed third seed.
  Let y=T^16(n) for the first completion, and apply 539 backward
  blocks z -> (2^e z-1)/3, always taking the least e in [2,7]
  for which the result is integral and not divisible by three.
  The resulting seed b has 1608 bits, reaches y at time 1608,
  and has pd times 1613,1636,1664 with depths 15,18,21.
  Between each consecutive marked pair every pd depth is at least
  the right endpoint's depth. Define S_i using the actual forced
  product positions g_i,...,g_i+D_i-1, with labels on b's
  initial core and the same complete-grid convention. Then
  S_539=S_540=U_538=U_539=U_540 is a set of 687 initial
  origins, all at positions at most 1369. These are precisely
  the two resets crossed by the consecutive marked pairs.
  Every such reused label reaches the next core's unit bit and
  remains in the unit ancestry at every subsequent reset.
  In both cases time L is pd of depth zero. These are finite
  interval controls, not records of the minimum pd depth over
  the entire future and not asserted H1 witnesses. The third
  seed has its corresponding pd zero at time 1808.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L838, L829]
created: 2026-10-20T18:53:41Z
updated: 2026-10-20T18:53:41Z
---

# theory/g1_tower/L839_finite_pd_record_ancestry_recycling

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L839_finite_pd_record_ancestry_recycling/_proof|_proof]]: Exact suffix-score formulas identify the two pd-floor advances;
complete integer grids certify repeated initial origin sets,
and a bit deletion exposes the live-wire convention's limitation.

[[theory/g1_tower/L839_finite_pd_record_ancestry_recycling/evidence/_index|evidence/]]: Retained exact seeds, complete compressed carry grids, and replay
of two pd-floor advances with no fresh live origin, a semantic
deletion control, a terminal completion, and two consecutive
post-tape advances through the same earlier ancestry set.

***

**Dependency roles.**
[[theory/g1_tower/L838_ordered_reset_ancestry_preservation/_index|L838 specifies the complete grid, live-origin convention and permanent unit transport]];
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829 certifies all pd decisions through the prescribed word against the whole later orbit]].
Both are consumed at tier 0.

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/carry_ancestry/_index|carry-ancestry attempt tests freshness before using it as a finite budget]].
These controls disprove the finite-interval rule that an increase
of the minimum intervening pd depth must introduce a previously
untouched initial one-bit label. They do not test its full-H1
variant: a known later pd time has depth zero.

The third control has two consecutive advances through exactly
the same previously used set of origins. Its complete prelude
and profile grids are retained. Thus the recycling is repeated
on one actual integer orbit, not inferred by comparing different
integers or by forgetting the carrier boundaries.

The deletion control also explains why this is a failure of
one convention. A live-label set is not the complete set
of inputs whose alteration can change a parity guard.

## Proof

The
[[theory/g1_tower/L839_finite_pd_record_ancestry_recycling/_proof|proof gives the full-future pd calculation and the exact finite grid certificate]].
The retained assets contain the integer seeds, origin sets,
and complete flushed grids. There is no sampling or unproved
future cutoff in the stated controls.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L839_finite_pd_record_ancestry_recycling/evidence/main.py
```

The
[[theory/g1_tower/L839_finite_pd_record_ancestry_recycling/evidence/_index|evidence page describes the retained grids and the separate post-tape and terminal controls]].

## Scope and sign-site

Every row retains the literal positive carrier and all bits
of the actual integer core. Neither a fixed-width transducer
nor a real-height envelope is used. The later depth-zero pd
time is part of the witness, not an omitted exception.

## Current standing

Proved, tier 0: author-recorded by Plasma AI, with exact
finite computational certificates. No independent review
or formalization is asserted.

## Roadmap

The stated finite controls are established. A full-H1
freshness law would require a different argument using
the entire future; these controls neither prove nor refute it.
