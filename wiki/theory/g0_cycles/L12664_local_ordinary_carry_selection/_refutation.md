---
name: theory/g0_cycles/L12664_local_ordinary_carry_selection/_refutation
desc: "One ordinary orbit can pay a balanced same-depth relation whose only nonzero stripped carry is five. Argument and exact scope."
tags: []
sources: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# theory/g0_cycles/L12664_local_ordinary_carry_selection/_refutation

***

Start the ordinary Syracuse orbit at 1789722051, with its initial
phase indexed zero. These four rows lie on that one orbit:

| Phase | x | u | a | b | Following u |
|---:|---:|---:|---:|---:|---:|
| 59 | 19547 | 9773 | 1 | 2 | 3665 |
| 43 | 15227 | 7613 | 1 | 2 | 2855 |
| 41 | 6767 | 3383 | 1 | 1 | 5075 |
| 20 | 11087 | 5543 | 1 | 1 | 8315 |

The preceding states are respectively 13031,10151,4511,7391, with
exponent one into the selected cuts. The following pieces are
19547,29321,21991 and 15227,22841,17131 (exponents 1,2), and
6767,10151 and 11087,16631 (exponent 1). Each endpoint is again a one cut.
Thus both depths and all divisions are paid by the one ordinary integer.

With signs +,-,+,-, 9773+3383=7613+5543=13156. Each following-depth
class has zero signed count. Its weighted following quotient sums are

    w_1=5075-8315=-3240,  w_2=3665-2855=810.

Hence 4w_1+16w_2=0 and the carries constructed by
[[theory/g0_cycles/L12663_depth_balanced_integer_carries/_index|L12663]]
are h_1=-810,h_2=0. Since 810=2*3^4*5, the only nonzero stripped carry
is 5. Its next ordinary exponent is four and its image is 1, so it does
not give an exponent-two near-return wholly above one either.

The evidence replays every row from the one integer start. There are 94
odd transitions to 1; the exponents at 23,25,30,50,51 are 3,3,4,3,4.
This proves the local refutation, and explicitly prevents treating it as
a closed binary countercycle. The full source seam is the missing input
for an ordinary selection theorem.
