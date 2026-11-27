---
name: theory/g0_cycles/L2125_proper_sign_twin_minimum_descent/_refutation
desc: "Exhaustive proper-flip checks for a forcing-59 minimum and an ordinary proper-flip rotation control."
tags: []
sources: []
created: 2026-10-26T22:36:06Z
updated: 2026-10-26T22:36:06Z
---

# theory/g0_cycles/L2125_proper_sign_twin_minimum_descent/_refutation

***

For d=59 the primitive word

$$w=(2,1,2,1,3,1)$$

has the ordinary positive cycle

$$(355,281,451,353,559,217).$$

Here t=3,a=5, so $3^t<2^a<4^t$. Its normalized height is
nonconstant. There are two freely flippable sign components. The two
proper nonempty flips both give rotations of the other ordinary
forcing-59 cycle, represented by

$$w'=(1,2,2,2,2,1),\qquad \min x(w')=221.$$

Thus a proper ordinary twin exists but every proper ordinary twin
has minimum 221>217. The empty flip and the all-flip half rotation
have the original minimum. No choice of complement repairs the
strict descent claim.

Properness also fails to guarantee a changed cycle. Take

$$\alpha=(1,2,2,1,2,2),\quad H=(1,2,1,1,2,1),\quad s=(1,1,1,1,1,1).$$

The two sign components are {0,1,2} and {3,4,5}. Reconstruction gives

```text
w = (1,2,2,1,2,3,2,1,2,2,1,1)
w' = (2,1,1,1,2,2,1,2,3,2,1,2).
```

Flipping only the first component yields w', the rotation by 9 of w.
The word is primitive, t=6,a=10 and $3^t<2^a<4^t$. At forcing
d=8765 it gives an ordinary positive cycle. Hence this defect is
present even inside the subcritical strip range, rather than only
on a repeated word or a boundary cell.

**Verification.** Author-recorded, tier 0. The
[evidence](../../../research/g0_cycles/coupled_height_excursions/height_strip/evidence/_index.md)
reconstructs all legal signs, evaluates the rational fixed points
exactly, and checks ordinary positivity and primitive word periods.
Neither control has a unit-forcing ordinary source; that hypothesis
is not removed from the original selector.
