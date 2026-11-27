---
name: research/models_computation/automatic_order_compatibility/centre_renewal/controls
title: "Literal control cycles and renewal interfaces"
desc: "Signed and quinary cycles expose unpaid renewal; literal merger calibrations are kept distinct from low-word returns."
tags: []
sources: []
created: "2026-10-28T04:00:00Z"
updated: "2026-10-28T04:00:00Z"
---

# Literal control cycles and renewal interfaces

***

The maps use $E(n)=n/2$ and $O(n)=(mn+e)/2$. Their literal
positive cycles above one are

```text
m=3, e=-1: 5,7,10,5
m=5, e= 1: 13,33,83,208,104,52,26,13
```

The signed word `110` has $a=9,d=8,c=-5$, centre five.
The quinary word `1110000` has $a=125,d=128,c=39$, centre thirteen.
Both supply an actual self-return, preventing an all-edge strict order.
The compressed label identity generalizes to $m^kn+p=2^bB$, with
odd update $p'=(p-e m^{k-1})/2$. The cycle labels start respectively
at $(k,p,b)=(2,-5,3)$ and $(3,39,7)$, and end at zero labels at
the original odd source. Free renewal of that initial label closes the
cycle. A nonnegative-carry restriction removes the signed example but
retains the quinary one.

The literal word `001111`, rebuilt in context $n=4A$, has top maps

\[
3x+1:\ (81A+65)/64,\qquad
3x-1:\ (81A-65)/64,\qquad
5x+1:\ (625A+203)/64.
\]

The following extra halving sends ternary top fifteen to ten, signed
top 113 to 71, and quinary top five to 26. The checkpoint inequalities
$81<128$, $6561<8192$ are actual ternary payment; the quinary
one-return multiplier is $625/128>1$. Positive offset alone is
therefore insufficient. This distinction supports the stated partial
comparison, not full coverage for the target map.

The exact literal merger families retained with L5266 have clocks
$(34,5)$ and $(21,21)$. Their coefficients and every native parity
remain checked for their full nonnegative parameter progressions. At
the base parameters their maximal low-return widths are respectively
$(1,1)$ and $(0,0)$. A merger is not automatically a return to its
own low word. The general affine centre identity and compressed path
transport apply separately to each branch; return-specific congruences
need the additional residue test. L5267's precision trap is replayed
at precisions one through four, at its original stated scope.

The shared evidence also replays all 306 paths of L7721's eighteen-word
clique through the corrected centre identity. Their 153 increasing
returns happen to be expanding and their 153 decreasing returns
contracting; that finite observation is not universal, as the
171-to-175 counterexample shows. L7722's higher-cycle obstruction
remains independent of pairwise tests.

Every valuation used for a finite-budget claim has a nonzero numerator
at the ordinary positive source. The negative-centre budgets of the
positive ternary expanding blocks cannot be infinite there. This proves
finiteness of a fixed block run, not finiteness of the number of times
different blocks can renew one another.
