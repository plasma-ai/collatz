---
name: theory/g0_cycles/L11493_native_terminal_output_exclusion/_proof
title: "Exclusion of terminal outputs in the numerator-content chart class \u2014 argument"
desc: "Author-recorded argument, precise premises, and exact computational reduction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Exclusion of terminal outputs in the numerator-content chart class — argument

***

## Native invariant

Use the self-contained
[[research/g0_cycles/native_boundary_occupation/definitions|chart and run definitions]].
A terminal state is `(i,a,z,b)` with `z in {1,2}` and
`rho=(z+b)/(x_i+a)` of positive integer content. Its input core belongs to `S`.
Set

    theta(z,b)=w(z+b)-[z=2],
    ell=E(i)-w(x_i+a)+theta(z,b).

The finite theta values are `{-1,0,1,2,3,5}`, with spread 6. If a transport
uses `n,k` source length and odd count and `m,h` terminal length and odd
count, its affine identity gives

    rho'/rho=2^(n-m)*3^(h-k).

On the actual terminal path, `2h-m=[z'=2]-[z=2]`. Taking `w` of the slope
identity proves that `ell` is unchanged by the transport.
Along a native run, `w(x+a)` changes by `2p-1`, as does `E`, while the core
stays fixed. Therefore at a state on run `R` ending at `(e,a_e)` with
`x_e+a_e=s*3^g`,

    ell=ell_0(R)+theta(z,b),  ell_0(R)=E(e)-2g.

## No run can change above the basin

Assume all source rows exceed 304641.
[[theory/g0_cycles/L11491_terminal_anchor_uniqueness/_index|L11491 supplies
unique input anchors]] at every boundary row. A zero-clock point switch
therefore cannot change the run. Consider a transport from lifted time
`i` to `j>=i`. If `j` is at or before the starting run's end, its propagated
anchor is available there, so uniqueness forces the destination onto the
same run. Otherwise the destination's run ends strictly later than the
starting one. In the latter case invariance of `ell` implies
`|ell_0(R')-ell_0(R)|<=6`, contradicting
[[theory/g0_cycles/L11492_native_run_end_separation/_index|L11492's run-end
separation on that actual source segment]]. This covers zero source clocks,
long transports, and multiple windings without an intermediate-chart premise.

Every edge consequently remains on one lifted run. A closed schedule with
positive source clock returns after `r>=1` whole source windings, shifting
its starting run end by `rN`. That is a different lifted end, a contradiction.

## The required finite basin

The exact helper `t1_constants.py` checks every integer from 2 through
304641 by descent below its start, or by reaching an already resolved row;
1 is the base case. The induction proves that each reaches 1. This is a
small direct computation, not an imported large verification threshold.
A nonterminal cycle therefore has all its rows above 304641, so the preceding
argument applies. The helper also checks the palette closure and terminal
core calculations. The published input enters only through L11491.

For `3x-1`, the positive cycle `(5,7,10)` admits a terminal chart schedule;
its finite-basin assertion is false. For `5x+1`, the terminal word, multiplier
valuations, and positive product estimates differ. Neither control satisfies
the premises used here; both are reconstructed in the shared evidence.


## Verification record

Author-recorded. The accompanying exact evidence checks the stated finite
obligations; the mathematical reduction and any published input have not
received independent review here.
