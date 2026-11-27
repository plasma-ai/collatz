---
name: theory/g1_tower/L3904_equal_odd_bank_prefix_transport/_proof
desc: Proof of the exact statement and its scope for ordinary positive sources.
tags: []
sources: []
created: 2026-10-27T20:16:18Z
updated: 2026-10-27T20:16:18Z
---

# theory/g1_tower/L3904_equal_odd_bank_prefix_transport/_proof

***

Use T(x)=(3x+1)/2 at odd x and x/2 at even x, with Y=x+1.
Its shifted branches are F_1(Y)=3Y/2 and F_0(Y)=(Y+1)/2;
F_w composes these branches in chronological word order.

For the same odd count s the affine identity is

```text
F_a^(-1)F_w(Y)=2^j Y+b,
b=(2^j C_w-C_a)/3^s.
```

Legality at one literal original realizer makes b dyadic. Conversely,
a dyadic b makes the final value dyadic at every such realizer, while
the inverse word from an integral endpoint lies in Z[1/3]. Hence it
is integral, and the intermediate-integrality argument in
[[theory/g1_tower/L3903_word_conditioned_conductor_measure/_proof|the elementary conductor calculation]]
supplies all parities and positivity. This last fact also follows
directly by intersecting Z[1/2] and Z[1/3] at each intermediate state.
When j>=0 the displayed formula has only a possible ternary denominator,
so dyadic b is an integer.

If an original even is prepended, substitute (Y+1)/2 in the old bank:

```text
(j,b) -> (j-1,b+2^(j-1)).                         (PE)
```

For an original odd, the old bank becomes 3*2^(j-1)*Y+b.
After a0 inverse evens and one inverse odd its value is

```text
2^(j+a0)*Y + [2^(a0+1)b-2*(2^a0-1)]/3.           (PO)
```

The final guard holds exactly when this new offset is dyadic. A binary
denominator can be paid by the original binary cylinder and must not
be discarded. A ternary denominator cannot be paid by it. Reduction
modulo three gives the three integral cases in the statement. Increasing
an allowed a0 by two changes b' to 4b'-2 and raises the cost by two.

Every first-(s+1)-odd cut has a unique first-s-odd subcut. Its remaining
inverse letters are a0 evens and one odd. This proves completeness of
PO, including its guards, without imposing a height cutoff. PE does
not change the odd stopping count. Iterating from right to left proves
completeness for a whole earlier prefix. Each unprocessed original even
can reduce j by one; an original odd only increases it. This proves the
intermediate cost cap.

For a positive integral offset put c=b-1. PO becomes

```text
c'=[2^(a0+1)*c-1]/3.
```

It is an ordinary odd-predecessor equation with every padding step
charged to j. Thus offsets are constrained predecessor trajectories,
not freely selectable ternary residues. A concrete branch (6,2) dies
under prefix 1110: PE gives (5,34), and 34=1 mod 3 permits no next PO.
The replacement (7,4) survives through
(6,68),(7,90),(7,60),(7,40), with odd paddings 1,0,0.

In the native signed chart Y=x-1, PE subtracts 2^(j-1) and PO has
the plus sign before 2*(2^a0-1). For 5x+1 use Z=3x+1, retain
Z=1 mod 3, and replace the PO denominator by five. These variants
preserve their cycles; the positive 3x+1 state formulas alone do not
give a supplier for any of the maps.
