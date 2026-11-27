---
name: theory/models_computation/source_elimination/L10284_one_odd_terminal_companion_gaps
title: Exact power-companion gaps after a one-odd terminal
desc: A full-reserve original family reaches an unpaid one-odd companion deadline; its minimal waiting and direct-payment power gaps differ by one and grow without bound.
tags: []
sources: []
id: L10284
statement: >-
  Let k>=5 be odd with 3 dividing k+1, i=1+v3(k+1), K=2^k,
  U=2^(k+1)-1, w=U/3^i, R=2^i w and q=R/2. For the positive
  shortcut 3x+1 map these are canonical original and half-companion ranks.
  From x=U-1 and z=U/3-1 the native words E O^k and EE O E^(k-2)
  end at 3^k-1 and the companion's first 1 after k+1 steps. All
  original forward-normalization and admissible direct odd-only prices
  up to that deadline are at least R; the two endpoint paths do not
  meet within that interval. If r_wait is the least integer r>=1 with
  2^(i+r)>3^i, then Q_r=2^(k-r) first satisfies Q_r<q at r=r_wait
  and first satisfies Q_r<R at r=r_wait-1. These are price tests,
  not merger assertions. The gaps are unbounded as i grows. For
  1<=r<k, the pair (3^k-1,3^(k-r)-1) has native two-letter transport
  EO on its first coordinate and EO for even r or EE for odd r on
  its second; writing s=r+(r mod 2), its output satisfies
  x'=3^s z'+(3^s-1)/4. No universal subsequent merger is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:59:08Z
updated: 2026-10-28T04:59:08Z
---

# Exact power-companion gaps after a one-odd terminal

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10284_one_odd_terminal_companion_gaps/_proof|_proof]]: Exact valuations and integer margins distinguish waiting switches from terminal payments at every reserve.

[[theory/models_computation/source_elimination/L10284_one_odd_terminal_companion_gaps/evidence/_index|evidence/]]: Exact replay of original terminal branches, complete valuations, strict price thresholds and control cycles.

***

For positive a define kappa(a)=2^v3(a)*a/3^v3(a), and define
rho(n)=kappa(oddpart(n)+1). An admissible direct odd-only price at n
is kappa(n+1) when it is even. Every price in the statement is compared
with the original R, without changing R at the inflated terminal rank K.

The [proof](_proof.md) separates the strict price needed for a new waiting
companion from the weaker price sufficient for a completed literal merger.
The distinction prevents an invalid clock reset in the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/terminal_transport|terminal transport construction]].
The [[theory/models_computation/source_elimination/L10283_pure_even_original_terminal_payment/_index|pure-even original case]]
has a terminal payment; it is a comparison, not a premise of this proof.

**Standing.** Author-recorded proof, tier 0. No all-smaller-source
exclusion, independent tier, keystone classification or global convergence
claim follows. A smaller price alone does not construct a merger.

## Controls and integrality

The full identity v3(U)=i fixes one ordinary original and its odd 3-free
unit. Both terminal words and every comparison retain this unit and R.
The equations use the literal +1 affine constant. The known 3x-1 and
5x+1 cycles are replayed in the evidence; no map-independent termination
principle is inferred from this price decoder.

## Evidence

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/source_elimination/L10284_one_odd_terminal_companion_gaps/evidence/main.py
```

The exact checks cover reserves 2 through 10, complete source valuations,
minimal waiting and payment gaps, native variable-gap transport, and both
control maps. The proof supplies the unbounded-reserve conclusion.

## Roadmap

The decoder and price thresholds are complete. The resulting native pairs
still need a merger or a covered decreasing switch for each prescribed
original; existential guarded families do not supply that selector.
