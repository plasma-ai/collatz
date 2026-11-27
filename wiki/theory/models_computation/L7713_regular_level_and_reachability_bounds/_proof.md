---
name: theory/models_computation/L7713_regular_level_and_reachability_bounds/_proof
title: "Proof of automata bounds for odd-step levels and exact reachability"
desc: "Exact arguments and the scope of the finite certificates."
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:50:00Z
---

# Proof of automata bounds for odd-step levels and exact reachability

***

## Bounded odd-step levels


For r>=1 and any finite h>=r, every NFA recognizing a language A with

    L_r subset A subset L_h

has at least 2*3^(r-1) states in either direction. There is no restriction
on how large the finite slack h-r is.

The inverse prefix construction is as follows. For every unit
1<=y<3^r, choose r positive inverse odd macros, keeping all intermediate
values units when another inverse remains. It gives x_y, l_y with
0<x_y<2^l_y and a raw parity word with exactly r odd steps to y.
Only its lifted paths below are required to obey the halt guard. For w>=1,

    n=x_y+2^l_y w,
    T^l_y(n)=3^r w+y.

All these are actual positive integer paths; n>2^l_y prevents an early
halt. Two candidate inverse exponents differing by two cannot both make
the next head divisible by three, so the required unit choices exist.

Here is the stronger cross-word argument. For a fixed nonzero signed
integer d, raw T never maps d to zero. Its raw orbit has infinitely many
odd steps: an eventually all-even nonzero integer orbit is impossible.
Therefore, for every finite K, there is a finite clock l(d,K) at which
the raw signed orbit has K odd steps. If j is sufficiently large, the
ordinary positive integer 2^j+d has the same first l(d,K) parities and
stays above one throughout them. This is a finite-cylinder statement;
it makes no convergence assertion about d or 2^j+d.

Apply it simultaneously to the finitely many nonzero differences
d=y-y', with K=h-r+1. Choose j_y in the infinite exponent class
2^j_y=y mod 3^r, above all these finite bounds, and set
w_y=(2^j_y-y)/3^r. On diagonal concatenations the tail is 2^j_y, so
membership is in L_r. A cross concatenation has tail
2^j_y'+y-y', which has at least K further odd steps before any halt.
It is outside L_h. The exponent classes exist because 2 has order
2*3^(r-1) modulo 3^r: induction gives
v3(2^(2*3^t)-1)=t+1, starting from 4-1=3. The order therefore equals
the number of units. These are the required NFA fooling pairs. To see the
state bound directly, cut an accepting run after each prefix. If two
cuts used the same state, the crossed accepting run would be forbidden.
Reversing an NFA with multiple initial states preserves its state count.


## Exact reachability


The assertion that every R-fibre is finite cannot be a premise before
C. Nevertheless the intended nonautomaticity conclusion has a direct
repair using only known terminating inputs.

For k>=2 put

    j=3^(k-1),
    H=(2^j+1)/3^k,
    x_k=2^k H-1,  y_k=2^j.

The elementary valuation identity v3(2^(3^(k-1))+1)=k makes H a
positive odd integer. For 0<=i<=k,

    T^i(x_k)+1=3^i*2^(k-i)*H.

The first k sources are odd and exceed one. Thus x_k reaches y_k in
exactly k odd steps and then reaches one in j even steps. Its entire
reachability fibre is finite, with no assumption about any other input.
But

    |y_k|-|x_k| >= k*log2(3/2)-1,

which is unbounded. In any Q-state synchronous recognizer, an accepted
pair with target longer than source by more than Q pumps entirely after
the source track ends, producing infinitely many targets for that same
source. This contradicts the finite fibre of x_k for large k. Hence
exact R is not synchronous regular, unconditionally. Reversal handles
the other direction. This still does not exclude an automatic overorder.


## A finite two-track separator bound

Encode a pair by its minimal LSB-first convolution, using digit 2 for padding
and code 3*a+b for a column. The evidence contains 170 distinct prefixes
and one common suffix for each of their 14365 unordered pairs. On one
prefix the completion is a literal strict forward pair, and on the other
it is a reversed literal pair or a diagonal pair. Thus no two prefixes
can lead a deterministic separator to the same state. The evidence
checks canonical decoding and actual halted trajectories for every witness.
This is a DFA lower bound in this precise direction, not an NFA bound
or a nonseparability theorem. A smaller specified finite conflict graph
has maximum clique 52; that maximum is a diagnostic, not needed for 170.

The one-track proof does not lift to unbounded two-track conflicts. At
r=1 its four integers 21,5,9,11 all reach one; paired with target one,
the cross pairs are positive as well. General separators and automatic
well-founded overorders remain open. The bounded-level argument is not
a sign-specific termination argument; control cycles are compatible
with these restrictions. The reachability proof uses only one known
terminating positive integer at a time, not finiteness of all fibres.
