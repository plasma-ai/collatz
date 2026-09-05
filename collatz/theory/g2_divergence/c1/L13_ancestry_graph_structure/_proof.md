---
name: theory/g2_divergence/c1/L13_ancestry_graph_structure/_proof
desc: |
  Proof of L13 (ancestry graph structure): uniqueness of the {1,4,2}
  cycle in Anc(1), the tree decomposition with unique attachment at
  4 (entry 8), the exact ray equality above multiples of 3 with its
  counting identity, and 3 in Anc(1) by direct orbit.
tags: []
sources: []
created: 2026-07-23T20:20:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/c1/L13_ancestry_graph_structure/_proof

***

Throughout, C is the charter map on Z_{>=1} (C(n) = n/2 for even n, 3n+1
for odd n) and Anc(1) = { n in Z_{>=1} : C^k(n) = 1 for some k >= 0 }.
Every preimage computation below is
[[theory/g2_divergence/c1/L12_preimage_characterization/_index|L12]]: preimages of m
are {2m}, plus (m-1)/3 exactly when m == 4 (mod 6).

**(a) The unique C-periodic orbit meeting Anc(1) is 1 -> 4 -> 2 -> 1, of
exact period 3.**

*Proof.* C(1) = 4, C(4) = 2, C(2) = 1, so 1 is periodic of period dividing
3; the period is exactly 3 since C(1) = 4 != 1 and C^2(1) = 2 != 1. Now
let P be any periodic orbit meeting Anc(1), say x in P n Anc(1). The
forward orbit of x is all of P and is periodic; since C^k(x) = 1 for some
k, the point 1 lies on P. A point lies on only one periodic orbit (forward
orbits are deterministic), so P is the orbit of 1, i.e. the cycle
(1 4 2). QED (a).

**(b) C maps Anc(1) onto Anc(1); the graph of C on Anc(1) is the 3-cycle
{1, 2, 4} with disjoint trees attached; the unique attachment point is 4,
with non-cycle preimage 8; Anc(1) = {1, 2, 4} u Tree(8).**

*Proof.* Invariance: if n in Anc(1) and n != 1 then C^k(n) = 1 with
k >= 1, so C^{k-1}(C(n)) = 1 and C(n) in Anc(1); for n = 1,
C(1) = 4 in Anc(1). Surjectivity: for n in Anc(1), 2n is a preimage of n
(L12) and 2n in Anc(1) (its orbit is n's orbit prefixed by one halving).

Structure: every node has out-degree 1, and by (a) the unique cycle inside
Anc(1) is {1, 2, 4}. A caution before decomposing: the folklore "a
functional graph is cycles plus trees hanging off them" is false for
general infinite functional graphs (a Z-chain has neither). Here the
decomposition is supplied by the definition of Anc(1): every n in Anc(1)
reaches 1 -- hence the cycle -- in finitely many steps, so every non-cycle
node has a finite path to the cycle, and the connected components off the
cycle are trees attached at cycle nodes.

Attachment points, by L12: pred(1) = {2} (1 == 1 (mod 6), so no odd
preimage; the formal odd candidate (1-1)/3 = 0 is not positive anyway);
pred(2) = {4} (2 == 2 (mod 6): no odd preimage); pred(4) = {8, 1}
(4 == 4 (mod 6), odd preimage (4-1)/3 = 1, which is the cycle node). The
only preimage of a cycle node outside the cycle is 8, at the node 4. Hence
the trees enter the cycle only through 4, via 8:
Anc(1) = {1, 2, 4} u Tree(8), where Tree(8) = { n : the C-orbit of n
passes through 8 }. QED (b).

**(c) (Ray equality above 3-multiples.) If 3 | m, every C-ancestor of m is
2^k m for some k >= 0, and #{ n <= x : n a C-ancestor of m } =
floor(log_2(x/m)) + 1 exactly, for every x >= m.**

*Proof.* By L12, a node x has an odd preimage only when x == 4 (mod 6),
which forces x == 1 (mod 3). If 3 | m then 3 | 2^k m for all k >= 0, so
2^k m == 0 (mod 3), never 1 (mod 3): no node of the ray { 2^k m } has an
odd preimage, and its unique preimage is the next ray element 2^{k+1} m.
By induction on backward depth, every ancestor of m lies on the ray;
conversely every ray element is an ancestor (k halvings). The count of ray
elements <= x is #{ k >= 0 : 2^k m <= x } = floor(log_2(x/m)) + 1 for
x >= m (the admissible k are 0, 1, ..., floor(log_2(x/m))). QED (c).

**(d) 3 in Anc(1).**

*Proof.* Direct computation: 3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1
(C(3) = 10, C(10) = 5, C(5) = 16, C(16) = 8, then halvings). QED (d).

**Cousin mirror (sign-blindness, derived alongside).** For
Cm(n) = n/2 for even n, 3n-1 for odd n: odd preimages require
m == 2 (mod 6) (L12's cousin mirror), hence m == 2 (mod 3); a 3-multiple's
ray stays 0 mod 3, so the ray equality (c) and its count hold **verbatim**
above multiples of 3. Clauses (a)/(b)/(d) do not mirror: Cm has at least
three periodic orbits in Z_{>=1} -- through 1 (1 -> 2 -> 1), through 5
(5 -> 14 -> 7 -> 20 -> 10 -> 5), and through 17 (odd values
17, 25, 37, 55, 41, 61, 91) -- so the Cm-analogue of Anc(1) provably
misses the basins of the other cycles. The +1 sign enters this claim only
through (a) + (d) (which cycle exists, what reaches it), never through the
ray structure (c).
