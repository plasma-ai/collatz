---
name: theory/models_computation/annular_gluing/L9304_mixed_motif_payment/_proof
title: "Proof of the stopped mixed-motif bank"
desc: "Original-weighted carry packing bounds the mass; a source clock bounds time and height, including the first exit liability."
tags: []
sources: []
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T12:00:00Z
---

# Proof of the stopped mixed-motif bank

***

## Coupled carry without resets

Native motif transport is

\[
f:\ 8n'=9n+5,\qquad g:\ 64n'=81n+73.
\]

For every nonempty prefix of either motif its local ratio x is less than 1
and its normalized carry E satisfies E<=5(1-x). The possible ratios
E/(1-x) are 1 for prefixes consisting only of valuation 1, 19/11 for
112, 5 for 12, and 73/17 for 1122. Composition obeys

\[
E_{\rm new}=E_{\rm old}+x_{\rm old}E_{\rm local}
 \le5(1-x_{\rm new}).
\]

Consequently every accepted prefix on the actual original p has
S+x=p+E+x<=p+5-4x<p+5. No mass is renewed at a change of motif.

## Source clock and the first incompatible edge

Set Y=n+5 and r=9/8. Complete motifs act by f:Y'=rY and
g:Y'=r^2Y-12/64. Thus after completed weight h, Y<=r^h(p+5).
The premise bounds every such h by h<L=bitlength(p+5). An infinite
accepted path would have unbounded completed weight, so the first
incompatible edge exists.

Between complete motifs, at most three accepted edges remain. Their maximum
shifted growth factor is 9/4. The next, arbitrary native edge has factor
at most 3/2, since n'+5<=(3/2)(n+5) for every positive odd n.
Throughout the stopped path there is a completed weight h<L with

\[
t\le2h+4,\qquad n_t+5\le(27/8)r^h(p+5).
\]

Because log2(r)<1/4 and log2(27/8)<2, this gives

\[
t+8j(n_t)<8L+4h+20<12L+20<12L+24.
\]

The accepted-prefix mass cap also pays the exit. Across that edge
S_next=S+x/3<p+5. Since n_next>=1, x_next<=S_next and hence
S_next+x_next<2(p+5). This bound includes the terminal value 1 if it
occurs at the exit.

## Integral reserve and liability realization

With K=2(p+5)+12L+24 and H_t=K-t-8j(n_t), the last two bounds show
H_t>=S_t+x_t throughout the stopped path. H_t is an integer and its
one-step decrement is exactly 1+8*Delta j. The integral lift of
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283]]
therefore supplies positive odd compatible centers and matched liabilities.
All source masses refer to p; an exchange has equal gross-mass and
liability increments and adds no net income.

This conclusion covers only the priced path. Any chart or maximal climb
used in the finite-chart consumer must end within it. Neither an unfinished
climb beyond the exit nor another purchase of K at a new original is justified.

## Integrality and controls

Carry packing is a real affine inequality. Finiteness here additionally
uses the positive-integer source-clock premise. The positive rational
5267/585 has native word f^4 but shifted value less than 16, so real
carry control alone does not establish that premise. The 3n-1 and 5n+1
cycles have different motif equations, and their repeated unit costs
cannot be paid by the displayed finite reserve. No skip-free statement
for the multiplier-five map is used.
