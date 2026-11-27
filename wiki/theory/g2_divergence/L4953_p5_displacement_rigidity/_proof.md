---
name: theory/g2_divergence/L4953_p5_displacement_rigidity/_proof
title: "Proof: p5 fixed-point strips and synchronous displacement rigidity"
desc: |
  L4953: complete author-recorded argument with its scope and controls.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:40:00Z
---

# Proof: p5 fixed-point strips and synchronous displacement rigidity

***

Use the conventions of [[theory/g2_divergence/L4953_p5_displacement_rigidity/_index|the statement]].

For a single depth-d block, h_2=4 and h_3=8/11. Composition yields

```text
h_(V after W) =
 [M_V(M_W-1)h_W+(M_V-1)h_V]/(M_VM_W-1).
```

Both weights are positive and sum to the denominator. Induction proves the
strip. This uses the complete affine deposit E, with h=E/(3^O-2^J).

For matched multiplier M, preservation of t=a-p gives
t=M*t+(M-1)(h_U-h_V), hence t=h_V-h_U. The right side has absolute
value at most 36/11<4; the left side is a multiple of four. Thus t=0.

For the displacement assertion, the displacement is (M-1)(z+h).
At fixed J, two unequal odd counts have multipliers differing by a factor
of at least three, so their M-1 factors have ratio strictly greater than
three. But for starts in [X,2X), X=2^b>=4, the ratio of any two z+h
is at most (2X+3)/(X+8/11)<3. Such displacements cannot coincide.
For equal odd counts the multipliers coincide and the preceding argument
forces equal starts. This proves injectivity.

The displayed word (1,2,2,2) has the affine map
(2187z+4930)/2048 and takes 4090 to 4370. Its multiplier exceeds one
and h=4930/139>4. Both starts in x coordinates pass the complete finite
pd test of L4954: that test checks every time before its proved tail cut.
The retained executable evidence replays the literal word and the full tests
at both endpoints. Thus this is a counterexample to extending the stated
strip on the basis of shallow pd endpoints alone.

The rigidity hypothesis is substantial. In the retained band-46 collision,
a_2/a_1 and p_2/p_1 are both less than 9/8. A nonempty P5 path increases
its start by more than 9/8, so these pairs are not connected by such paths.
The collision equation does not automatically supply coherence. For 3x-1
the strip is [-4,-8/11] and the positive fixed anchor z=4 survives; for
5x+1 it is [8/109,4/17]. Rigidity by itself excludes neither system. ∎
