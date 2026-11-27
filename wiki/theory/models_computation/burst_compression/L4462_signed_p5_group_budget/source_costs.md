---
name: theory/models_computation/burst_compression/L4462_signed_p5_group_budget/source_costs
title: "Fixed and moving initial source costs"
desc: "Fixed-prefix deletion is legitimate, but adaptive deletion retains an unbounded ordinary-source price."
tags: []
sources: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# Fixed and moving initial source costs

***

## Reset of the 3-adic source valuation


The two branches are 8u'=9u+1 and 16u'=27u-1. Whenever u and u' are
integers, both give u'=2 modulo 3. Actual P5 endpoints are positive odd
integers. Consequently core_(2,3)(u_i)=u_i for every i>=1. Moving a window
to a later burst does not produce a highly 3-smooth source: its whole odd
cofactor is charged.

For a prefix with N=sum k, L=sum(k+1), E its signed deposit, and
Q=2^L/3^N, the bank identity A+11B=1-Q gives

```text
3^N(u_0-1/11)/2^L < u_s < 3^N(u_0+1)/2^L.
```

The bounds use -1/11<E/3^N<1. They retain the same original source.

## A fixed initial deletion is legitimate

Let the first group be a fixed prefix (E_0,L_0,N_0), ending at u_s, and
let the remaining groups have deposits E_1,...,E_h and total length L'.
The old and shortened products satisfy exactly

```text
P_old=core(u_0)|E_0| product_(i>=1)|E_i| / 2^(L_0+L'),
P_tail=core(u_s) product_(i>=1)|E_i| / 2^L',
P_tail/P_old=2^L_0 core(u_s)/(core(u_0)|E_0|).
```

The actual heights in these signed coordinates are

```text
H_old=3^(N_0+N')u_0,     H_tail=3^N' u_s,
H_tail/H_old=u_s/(3^N_0 u_0).
```

For one fixed original and one fixed deleted prefix both ratios are fixed
positive constants. A power saving therefore survives after decreasing its
exponent if necessary. Tests on three fixed Z_a originals, first-block
lengths 1,2,3 and all available endpoints verified 186 instances.

This proves only fixed-prefix deletion. For an internal bounded block it
does not give a contiguous orbit after deletion, and replacing its moving
source by a constant would be unjustified. [[theory/models_computation/burst_compression/L4460_distinguished_subsum_budget/_index|The distinguished-subsum theorem]]
handles the exceptional-subspace question without needing such deletion.

## Uniform moving-prefix deletion is false

Define greedy words by starting with rho=0 and applying

```text
f_2(rho)=(9rho+1)/8 if rho<=-1/3,
f_3(rho)=(27rho-1)/16 otherwise.
```

They remain in [-1,1/11], so for their length-r prefix |E|<=2^L and
3^N/2^L>=(9/8)^r. Append one depth-two burst. Realize this finite whole word
by its least positive odd source in the exact residue class with odd final
u. This certifies all intermediate depths and complete even tails.

Deleting the first r bursts as one group changes the product by

```text
R=2^L u_r/(core(u_0)|E|)
  >=2^L u_r/(u_0|E|)
   =3^N/|E|+sign(E)/u_0
  >=(9/8)^r-1.
```

The equality core(u_r)=u_r uses the valuation reset above. Thus this ratio
is not bounded by a constant independent of the deleted prefix. Exact
positive examples at r=16,32,64,128 have their sources and rational ratios
recorded in the evidence assets. The originals vary. This refutes a uniform
deletion-cost lemma, not a statement confined to one unknown infinite orbit.
