---
name: theory/models_computation/fixed_source_rigidity/L11306_two_shift_window_transversality/_proof
title: "L11306: two shifted column memberships force a zero state vector \u2014 proof"
desc: "Disjoint full-rank digit-column blocks exclude two simultaneous state memberships, giving a two-window integer-price closure."
tags: []
sources: []
created: 2026-10-29T19:00:00Z
updated: 2026-10-29T19:00:00Z
---

# L11306: two shifted column memberships force a zero state vector — proof

***

Iteration of the state recurrence gives

    Y_(m+j)=(p/q)^j Y_m+H_(m,R,j)nu,
    nu_i=(c/q)(p/q)^(j-1-i).

The first membership and k<=j put Y_(m+j) in the first j columns of
H_(m,R,j+k). The second membership puts it in the last k columns.
Full column rank makes these two subspaces intersect only in zero.

For the integer corollary, a price below q^k forces each row value to
vanish by window divisibility. A Q-spanning set then gives the required
column membership. Taking R=N-1 and j+k=N supplies full column rank
from the nonzero determinant. The second k-contact window ends at
m+j+N-1+k=m+2N-1. Its state vector cannot be zero on a positive path.

If Gamma bounds both spanning heights, a sufficient positive-path price is

    Gamma (y_m+1)(p/q)^(j+N-1)<q^k.

A common odd denominator must multiply both prices if rational states
are used. Nonzero determinants without a small binary valuation may
therefore use this two-shift criterion, but they still need the two
priced spanning sets. The condition is not supplied by rank alone.
