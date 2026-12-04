---
name: theory/models_computation/annular_gluing/L12833_low_complexity_stopped_payment/_proof
title: "Stopped payment for low-complexity binary bodies"
desc: "Exact argument, dependency roles, controls and limits of the stated result."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Stopped payment for low-complexity binary bodies

***

## The pathwise clock premise

[[theory/models_computation/annular_gluing/L12832_native_repeat_clock/_index|L12832 supplies the finite binary clock]]: any finite
243/128 word with p_w(h)<=h+1 has y+1>2^L for L>=4. The hypothesis
is inherited by factors, since a factor's length-h factors form a subset
of those of an enclosing prefix.

[[theory/models_computation/annular_gluing/L9332_rate_relaxed_binary_payment/_index|L9332 supplies the stopped consumer and its rate-independent mass estimates]].
Its proof needs the clock only on the native prefixes beginning after the
first complete block. These have y=128k-delta with k<=m+3. If N complete
blocks occur, the remaining N-1 native steps therefore obey
2^(N-1)<y+1<=128(m+3)+1 whenever N-1>=4; otherwise N<=4. In either
case N<=Ncap. The same fixed-source inequality excludes an infinite body.
This applies L9332's argument pathwise, without asserting its global
clock premise for arbitrary words.

## One unchanged bank through the stopped extension

The first incompatible edge occurs by T<=5(Ncap+1), unless 1 is reached.
The complete-block carry is at most 287/243 and the block scale is128/243.
Partial blocks and the exit edge give S=xn<m+3 through the exit, hence
S+x<2(m+3). The odd-step height change is at most one, so the clock
t+8j(n_t) is at most45(Ncap+1)+8J there.

On falling edges W=x(n-1) is nonincreasing. At positive odd states n>=3,
x(n+1)<=2W_exit; at a terminal edge to1 it is at most8W_exit/3.
The following valuation-1 edge preserves x(n+1). Thus every mass on the
extension is below3(m+3). Three falling edges strictly halve n-1, so
integrality lowers j; a remainder adds at most two clock units, and one
rise adds at most nine. The total clock is at most45(Ncap+1)+8J+11.
The chosen K leaves a spare unit.

[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283 lifts this net reserve to compatible centers and liabilities]].
The equality H_t-H_(t+1)=1+8 Delta j pays the unit cost once. At a center
exchange, the change in liability equals the change in gross bank, so no
income is introduced. A finite prefix's complexity does not authorize a
reset after its next violation or exit. All claims here are author-recorded.
