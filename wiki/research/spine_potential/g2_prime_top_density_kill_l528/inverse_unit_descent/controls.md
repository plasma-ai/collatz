---
name: research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/controls
title: Signed, quinary and height controls for inverse descent
desc: |
  Exact inverse guards for 3x-1 and 5x+1, finite control scope,
  integer-ray summability and the limited role of a bounded-ancestor height window.
tags: []
sources: []
created: 2026-10-26T05:40:00Z
updated: 2026-10-26T05:40:00Z
---

# Signed, quinary and height controls for inverse descent

***

These controls delimit the open actual-endpoint supplier in the
[[research/spine_potential/g2_prime_top_density_kill_l528/inverse_unit_descent/_index|least-positive-seed sketch]].
All derivations and finite checks have author standing only.

## Signed divisibility and positivity

For T_c(x)=(3x+c)/2 on odd x, x/2 on even x, with c in {1,-1},
the odd inverse is (2y-c)/3 with guard 2y=c modulo 3. The inverse of
j odd steps followed by one even step is

```text
I_(j,c)(y) = 2^j ((2y+c)/3^j) - c,
3^j | 2y+c,                         j>=1.
```

The identity `T_c(x)+c=3(x+c)/2` proves the formula and the actual
odd-run parity sequence. For c=-1 and y>=1, the guarded quotient
is positive and odd, so the reconstructed start is positive with
v2(x-1)=j. The fixed point 1 has no finite signed depth and is
handled separately by the full one-step graph.

For 3x-1, the positive cycle `5,7,10,5` has no ancestor below 5.
The complete orbits of 1,2,3,4 enter the fixed point 1 and avoid
that cycle. A generic inverse-tree theorem giving a smaller ancestor
in every nonconvergent component is therefore false. The cycle is
bounded and does not refute a divergence-only supplier.

## The changed 5x+1 guard

For T_5(x)=(5x+1)/2 on odd x, the odd inverse is (2y-1)/5,
guarded by y=3 modulo 5. A j-odd-then-even inverse block is

```text
I_(j,5)(y) = (2^j ((6y+1)/5^j) - 1)/3,
5^j | 6y+1,                               j>=1.
```

Indeed `3T_5(x)+1=5(3x+1)/2` on odd x. Modulo three the guarded
quotient is 2^j, so its product with 2^j is 1 and the final division
by three is integral. Its numerator is positive, hence the start is
positive. The quotient is odd, giving v2(3x+1)=j and certifying the
actual parity word. Multiples of five have only doubling ancestors.

The evidence replays every valid block for the three maps 3x+1,
3x-1 and 5x+1 over 1<=y<=500 and 1<=j<=6, a total of 627 blocks.
It also computes the complete union of 5x+1 orbits from 1,...,6:

```text
1,2,3,4,5,6,8,13,26,33,52,83,104,208.
```

Seed 7 avoids this union for the checked 20000 steps. Its final
value has bit length 3107; its last value at most 208 within that
window is at step 7. Permanent escape, divergence and an infinite
H2 property are all unproved. The finite trace is not a counterexample
to a theorem with infinite divergent-H2 hypotheses.

The finite-prefix interface, predecessor decomposition and conditional
fair search transfer to this map. The proposed descent proof stops
there at the same actual-endpoint supplier: no inequality special to
coefficient three supplies an ancestor below the original seed.
An average from a random parity model does not supply that missing
pointwise conclusion for either coefficient.

## Fixed-window dwell and summability

An unbounded positive orbit is injective, since any repeated value
would give a bounded periodic tail. Thus each fixed interval [n,Cn]
contains only finitely many of its terms. In the least-seed setting
y_k>=n. For every real alpha>1, distinctness gives

```text
sum_(k>=0) (n/y_k)^alpha
  <= n^alpha sum_(j=n)^infinity j^(-alpha)
  <= 1 + n/(alpha-1) < infinity.
```

The last estimate bounds the decreasing series by its first term
plus the integral from n to infinity. In particular a supplier that
requires divergence of the squared generic-hazard sum has a premise
incompatible with every hypothetical divergent integer orbit, not
merely with exponentially growing ones. For alpha<=1 no needed
divergence or alignment estimate is established here.

The finite control n=183067 has 87 visits to [n,16n] before first
descent, with no earlier smaller-start arrival. This refutes no
unspecified universal dwell threshold; it shows why the count alone
is not an endpoint theorem. Residue-matched endpoint counts and a
branching-model drift likewise give no independence or phase-sensitive
lower bound along this one fixed orbit.

## The bounded-ancestor window

Let B_n be the bounded positive starts below n. It is finite, and
the union of their orbits has a finite maximum M_n (put M_n=0 if
B_n is empty). Every endpoint reached from B_n is at most M_n.
This is an elementary necessary condition, not a characterization
of membership in that union.

For n=27 all smaller starts are bounded and M_n=80. Its first
exceedance is y_6=107. Its first later reentry is y_56=61, which
is not in U_27. The first smaller-start arrival is y_59=23.
Thus even the first return below the complete smaller forest's
maximum does not supply a merger.

Nor does the finite-window lemma bar the inverse method on a
hypothetical divergent seed. Any successfully constructed smaller
merging start would itself be unbounded by tail transport, and so
would lie outside B_n, contradicting leastness. The lemma does not
exclude this construction; it leaves the same open supplier.

**Integrality.** Well-ordering the coalescence class, exact branch
guards, replay as positive integers, finiteness of [1,n), and the
injectivity/summability argument each use ordinary positive integers.
None of these conclusions follows by replacing n with a rational or
two-adic seed, or by selecting a family of residue classes.
