---
name: theory/g2_divergence/c1/L12_preimage_characterization/_proof
desc: |
  Proof of L12 (preimage characterization): parity case split for
  the exact preimage sets, the branching classification mod 6, and
  the odd-preimage residue transition mod 18, with the cousin-map
  mirror derived alongside.
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/c1/L12_preimage_characterization/_proof

***

Throughout, C is the charter map on Z_{>=1}: C(n) = n/2 for even n, 3n+1
for odd n.

**Claim (preimage sets).** For every m in Z_{>=1},

C^{-1}(m) = {2m} if m != 4 (mod 6), and C^{-1}(m) = {2m, (m-1)/3} if
m == 4 (mod 6),

and in the second case (m-1)/3 is an odd positive integer distinct from 2m.

**Proof.** Let n in Z_{>=1} with C(n) = m.

*Even preimages.* If n is even, C(n) = n/2 = m forces n = 2m. Conversely
2m is even, positive, and C(2m) = m. So 2m is always a preimage, and it is
the unique even one.

*Odd preimages.* If n is odd, C(n) = 3n + 1 = m forces n = (m-1)/3. For
this n to be an admissible preimage it must be a positive integer and odd
(an even value of (m-1)/3 cannot be an odd preimage, and it is already
covered as no preimage at all: the even preimage is 2m alone). Write
n = 2t + 1 with t >= 0. Then m = 3(2t+1) + 1 = 6t + 4, so m == 4 (mod 6)
and m >= 4. Conversely, if m == 4 (mod 6), write m = 6t + 4 with t >= 0 an
integer (every positive m == 4 (mod 6) is >= 4); then
(m-1)/3 = (6t+3)/3 = 2t + 1, an odd integer >= 1, and
C(2t+1) = 3(2t+1) + 1 = 6t + 4 = m. So an odd preimage exists iff
m == 4 (mod 6), and it is (m-1)/3.

*Distinctness and exactness.* 2m is even and (m-1)/3 is odd, so the two
preimages are distinct; within each parity class the preimage is pinned by
its explicit formula, so there are no others. QED.

**Corollary A (branching classification mod 6).** Every m == 4 (mod 6) has
exactly two preimages; every other m exactly one. Hence in the backward
C-tree, branching occurs exactly at nodes == 4 (mod 6). Such nodes are even
and == 1 (mod 3); in particular odd nodes and multiples of 3 never branch.

*Proof.* Immediate from the claim; 4 mod 6 is exactly the conjunction of
0 mod 2 and 1 mod 3. QED.

**Corollary B (odd-preimage residue transition; self-similarity seed).**
Let m == 4 (mod 6) and n = (m-1)/3 its odd preimage. Then n mod 6 is
determined by m mod 18: m == 4 (mod 18) gives n == 1 (mod 6);
m == 10 (mod 18) gives n == 3 (mod 6) (n a multiple of 3);
m == 16 (mod 18) gives n == 5 (mod 6).

*Proof.* m == 4 (mod 6) means m mod 18 is one of 4, 10, 16. Write
m = 18s + r. For r = 4: n = (18s+3)/3 = 6s + 1. For r = 10:
n = (18s+9)/3 = 6s + 3. For r = 16: n = (18s+15)/3 = 6s + 5. QED.

**Remark (exactness of the level bookkeeping).** One backward odd step
consumes exactly one 3-adic level: n = (m-1)/3 maps m mod 3^{j+1} affinely
onto n mod 3^j, so n mod 3^j is determined by m mod 3^{j+1} and by nothing
coarser in general; an even backward step 2m mod 3^j is determined by
m mod 3^j alone. This bookkeeping is made global and exact in
[[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]] (the rotation of odd
children and the 3-adic tower it generates).

**Cousin mirror (sign-blindness, derived alongside).** For the cousin map
Cm(n) = n/2 for even n, 3n-1 for odd n, the identical derivation gives:
the even preimage is always 2m; an odd preimage n = (m+1)/3 exists iff
m == 2 (mod 6) (write n = 2t + 1: m = 3(2t+1) - 1 = 6t + 2), and then
branching occurs exactly at nodes == 2 (mod 6) (even and == 2 (mod 3)),
with the mirrored transition: m == 2, 8, 14 (mod 18) give
n == 1, 3, 5 (mod 6) respectively (n = 6s + 1, 6s + 3, 6s + 5 from
m = 18s + 2, 18s + 8, 18s + 14). The predecessor structure is therefore
sign-blind at this local level: the +1 asymmetry of the charter map can
enter backward-tree arguments only through global root-reachability, never
through the local branching law.
