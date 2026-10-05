---
name: theory/g2_divergence/c1/L55_ancestry_first_decomposition/_proof
desc: |
  Proof of L55 (ancestry first decomposition): (a) by odd-part
  reduction and the ray partition of Z+, (b) by the preimage
  criterion re-derived inline, (c) by exact ray counting at integer
  arguments, (d) by unit closure under C, (e) by assembling (a) and
  the one-step equivalence; the 3n-1 mirror by the same computations
  with the landing class 2 mod 3.
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/c1/L55_ancestry_first_decomposition/_proof

[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index|..]]

***

Notation as on the claim page: C(n) = n/2 for even n, 3n + 1 for odd n;
a = v_2(n); oddpart(n) = n / 2^{v_2(n)}; R(m) = {2^k m : k >= 0};
Units = {n : 3 does not divide n}. Two preimage facts are used and
re-derived inline to keep this page self-contained; as claims they are the
preimage characterization (L12) and the ancestry graph structure (L13) of
this area's backward-tree cluster.

**Preimage facts.** The C-preimages of x in Z+ are 2x (always: C(2x) = x),
plus an odd y with 3y + 1 = x exactly when y = (x - 1)/3 is an odd positive
integer. For odd y, 3y + 1 is even, so x must be even; y integral needs
x == 1 (mod 3); and conversely x = 6k + 4 gives y = 2k + 1, odd. So a node
has an odd C-preimage iff x == 4 (mod 6), and since 4 == 1 (mod 3), every
such node is a unit.

**(a) Odd-part determination and ray decomposition.** With a = v_2(n),
C^a(n) = oddpart(n) by a halvings: the orbit of n is the orbit of
oddpart(n) prefixed by halvings, so one reaches 1 iff the other does. The
rays R(m) over odd m partition Z+ by uniqueness of the odd part, and n
lies on R(oddpart(n)). If m is odd and in Anc(1), every 2^k m halves to m
and then reaches 1, so R(m) subset-of Anc(1); if m is odd and not in
Anc(1), no element of R(m) is in Anc(1) by the first sentence. Hence
Anc(1) is the disjoint union of the full rays over its odd members.
QED (a).

**(b) Branching localization.** By the preimage facts, a node with two
C-preimages (a backward-branching node) is == 4 (mod 6) == 1 (mod 3), a
unit. Above a node m with 3 | m: every node in the backward tree over m is
some 2^k m (induction: the preimages of 2^k m are 2^{k+1} m and possibly
an odd preimage, but 2^k m == 0 (mod 3) is never == 1 (mod 3), so the odd
preimage never exists). Hence the backward tree over m is exactly R(m).
QED (b).

**(c) Exact counting identity.** By (a), the 3-multiples in Anc(1) are
exactly the elements of the rays R(m) over m odd, 3 | m, m in Anc(1): the
odd part of a 3-multiple ancestor is such an m (3 is odd, so
3 | n = 2^k m forces 3 | m), and conversely every element of such a ray is
a 3-multiple ancestor. The rays are pairwise disjoint by (a). For m <= x,

    #(R(m) intersect [1, x]) = #{k >= 0 : 2^k m <= x}
                             = #{k >= 0 : 2^k <= floor(x/m)}
                             = floor(log_2(floor(x/m))) + 1,

since 2^k <= x/m iff 2^k <= floor(x/m) for the integer 2^k; for m > x the
intersection is empty. Summing over the disjoint rays gives the identity.
Both sides count the same finite set; the identity is exact at every
integer x, and the machine check computes it via bit lengths, exactly.
QED (c).

**(d) Exit lemma.** For 0 <= i <= a, C^i(n) = n / 2^i, and
3 | n / 2^i because 3 | oddpart(n) (3 is odd). Then
C^{a+1}(n) = 3 oddpart(n) + 1 == 1 (mod 3). Units are closed under C: an
even unit u has u/2 a unit (3 | u/2 would force 3 | u); an odd unit u has
C(u) = 3u + 1 == 1 (mod 3). Induction from step a + 1 gives that C^i(n)
is a unit for every i >= a + 1: the orbit leaves the class 0 (mod 3) at
exactly step a + 1 and never returns. QED (d).

**(e) Unit reduction and equivalence.** First, for odd m: m in Anc(1) iff
C(m) = 3m + 1 in Anc(1). (If C^k(m) = 1 with k = 0 then m = 1 and
C(1) = 4 reaches 1; if k >= 1 then C^{k-1}(C(m)) = 1. Conversely the
orbit of m passes through C(m).) Combined with (a): for 3 | n,
n in Anc(1) iff oddpart(n) in Anc(1) iff 3 oddpart(n) + 1 in Anc(1), and
the latter is == 1 (mod 3), a unit.

For the equivalence: if Units subset-of Anc(1) and 3 | n, then the unit
3 oddpart(n) + 1 is in Anc(1), so n in Anc(1) by the first paragraph;
with Z+ = Units union {3-multiples} this gives Anc(1) = Z+. The converse
is trivial. The residual description restates (a)'s partition restricted
to the complement: Z+ \ Anc(1) is the disjoint union of the full rays
R(m) over the odd m not in Anc(1), and the 3-multiple part of the
residual is determined by its unit part via the first paragraph. QED (e).

## The 3n-1 mirror

Let Cm(n) = n/2 for even n, 3n - 1 for odd n. Every computation above
runs verbatim with the landing class flipped: the odd Cm-preimage of x is
y = (x + 1)/3, which is an odd positive integer iff x == 2 (mod 6) (x
even and x == 2 (mod 3)), so Cm-branching nodes are units of the class
2 (mod 3); units are Cm-closed (even unit u: u/2 a unit; odd unit u:
Cm(u) = 3u - 1 == 2 (mod 3)); for 3 | n the orbit exits the class
0 (mod 3) at exactly step v_2(n) + 1 onto the unit 3 oddpart(n) - 1 == 2
(mod 3) and never returns; and (a), (c), (e) are proved by the identical
arguments with Anc_Cm(1) in place of Anc(1). The mirror content is
genuinely mixed: Anc_Cm(1) is a PROPER subset of Z+ -- the cousin orbits
of 5 (5 -> 14 -> 7 -> 20 -> 10 -> 5) and of 17 are periodic, so their
basins are disjoint from Anc_Cm(1), and the cousin backward forest has at
least three components (never build on exactly-three). The +1 of the
charter map enters none of the five clauses; what is map-specific is only
WHICH odd numbers are members -- unit-anchor orbit facts, exactly the
boundary any completed cover must cross.
