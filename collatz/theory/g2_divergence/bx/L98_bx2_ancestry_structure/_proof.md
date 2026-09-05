---
name: theory/g2_divergence/bx/L98_bx2_ancestry_structure/_proof
desc: |
  Proof of L98 (BX2 ancestry structure): the zero-branch induction
  from BX2/BX3 with the size-window count (repaired range
  hypothesis derived, not assumed), the unit branch via the L97
  engine, the Ax2-only odd-steps lemma, the reduction of thick
  divergence to the engine at the first post-odd point, and both
  legs of the P'-separation with the exact axiom usage read off.
tags: []
sources: []
created: 2026-07-23T21:30:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/bx/L98_bx2_ancestry_structure/_proof

[[theory/g2_divergence/bx/L98_bx2_ancestry_structure/_index|..]]

***

Throughout, S = (X, T, s, pi) is a (2,3) parity system in class A
(constants (C0, C1, C2), axioms Ax1-Ax3 as on
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]]) satisfying
BX(eps, 2), the backward package of
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]] at levels 1
and 2: labels lambda_1 : X -> Z/3 and lambda_2 : X -> Z/9 with
coherence (BX0), the unique even preimage E (BX1), label transport
lambda_k(E(x)) = 2 lambda_k(x) and 2 lambda_k(T(y)) =
3 lambda_k(y) + eps for pi(y) = 1 (BX2), and the odd-preimage law:
x has an odd-type preimage iff lambda_1(x) = 2 eps in Z/3, unique
when it exists, written O(x) (BX3). Two facts from L96 are used by
name. **Lemma B** (odd steps land unit-label): if pi(y) = 1 then
2 lambda_1(T(y)) = 3 lambda_1(y) + eps = eps in Z/3, so
lambda_1(T(y)) = 2 eps != 0. **Lemma S** (size windows, from Ax2
alone): for every x, s(E(x)) >= 2 s(x) - 2 C1, and for pi(y) = 0,
s(T(y)) <= s(y)/2 + C1. Write s~ := s + 2 C1 and
Anc(u) := {z : T^m(z) = u for some m >= 0}.

## (i) Ancestry dichotomy

**Zero branch: the ray equality.** Let lambda_1(u) = 0 in Z/3. By
BX2, lambda_1(E^j(u)) = 2^j lambda_1(u) = 0 for every j >= 0: the
whole E-ray is zero-label. Since 3 does not divide eps, 2 eps != 0
in Z/3, so a zero-label point never satisfies the enabling condition
of BX3: no point of the ray has an odd-type preimage. By BX1 each
ray point E^j(u) has exactly one even-type preimage, namely
E^(j+1)(u). Hence T^(-1)(E^j(u)) = {E^(j+1)(u)} for every j, and by
induction on m, {z : T^m(z) = u} = {E^m(u)}. Taking the union over
m >= 0: Anc(u) = {E^j(u) : j >= 0}, exactly.

**Zero branch: the count, with its range.** Assume s(u) > 2 C1. Set
s^ := s - 2 C1. Lemma S gives s(E(y)) >= 2 s(y) - 2 C1, i.e.
s^(E(y)) >= 2 s^(y). Since s^(u) = s(u) - 2 C1 > 0, induction gives
s^(E^j(u)) >= 2^j (s(u) - 2 C1), hence
s(E^j(u)) >= s^(E^j(u)) >= 2^j (s(u) - 2 C1) for every j >= 0. In
particular s(E(y)) >= 2 s(y) - 2 C1 >= s(y) whenever s(y) >= 2 C1,
so by induction every ray point has s >= s(u): below s(u) the ray is
empty. Now fix x >= s(u). If s(E^j(u)) <= x then
2^j (s(u) - 2 C1) <= x, i.e. j <= log2(x / (s(u) - 2 C1)); the
number of such j >= 0 is at most log2(x / (s(u) - 2 C1)) + 1, which
is positive at x = s(u) and increasing. So
#{z in Anc(u) : s(z) <= x} <= log2(x / (s(u) - 2 C1)) + 1 for all
x >= s(u). The range hypothesis is load-bearing, not decorative: for
x < s(u) the left side is 0 while the right side can be negative --
in genuine T (C1 = 1, s = id) the zero-label point u = 6 at x = 1
gives 0 on the left and log2(1/4) + 1 = -1 on the right -- so the
unrestricted inequality is false and only the stated range is
claimed or proved.

**Unit branch.** Let lambda_1(u) != 0 in Z/3 and u non-periodic.
Then #{z in Anc(u) : s(z) <= x} >= (1/2)(x / s~(u))^(1/4) for all
x >= s~(u): this is the engine floor
[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]](i) applied
verbatim -- its hypotheses (class A with BX(eps, 2), non-periodic
unit-label root) are exactly the present ones.

**Coverage note.** A unit-label periodic u satisfies neither
branch's hypotheses, and neither conclusion is asserted for it: at a
periodic root the engine's two subtrees need not be disjoint
(backward paths can wrap the cycle), and the ray equality is a
zero-label phenomenon. QED (i).

## (ii) Divergence forces odd steps (Ax2 only)

Let z be divergent and suppose, for contradiction, that
pi(T^m(z)) = 0 for all m > m0. Write s0 := s(T^(m0+1)(z)). For
every m > m0 the point T^m(z) is even-type, so Lemma S's forward
half (pure Ax2) gives s(T^(m+1)(z)) <= s(T^m(z))/2 + C1. Iterating
k times from time m0 + 1:
s(T^(m0+1+k)(z)) <= 2^(-k) s0 + C1 (1 + 1/2 + ... + 2^(-(k-1)))
<= 2^(-k) s0 + 2 C1. Hence limsup_m s(T^m(z)) <= 2 C1 < infinity,
contradicting s(T^m(z)) -> infinity. So no m0 can bound the odd
times of a divergent orbit: pi(T^m(z)) = 1 for infinitely many m --
in particular m1 := min{m >= 0 : pi(T^m(z)) = 1} exists. Only Ax2
was used. QED (ii).

## (iii) Thick divergence

Let g be divergent. By (ii), m1 := min{m >= 0 : pi(T^m(g)) = 1}
exists; put x1 := T^(m1+1)(g), the first point of g's orbit
immediately after an odd step. Three facts about x1:

1. **Unit-label:** x1 = T(y) for y = T^(m1)(g) with pi(y) = 1, so
   Lemma B gives lambda_1(x1) = 2 eps != 0.
2. **Divergent:** the orbit of x1 is a tail of g's orbit, so
   s(T^m(x1)) -> infinity.
3. **Non-periodic:** a divergent point is non-periodic. If
   T^m(w) = T^m'(w) with m < m', the orbit's tail from time m is a
   finite cycle, on which s is bounded -- contradicting divergence.

So the unit branch of (i) applies to x1:
#{z in Anc(x1) : s(z) <= x} >= (1/2)(x / s~(x1))^(1/4) for all
x >= s~(x1). Finally Anc(x1) is contained in D(S): if T^m(z) = x1,
the orbit of z has x1's orbit as a tail, so z is divergent.
Therefore #{z in D(S) : s(z) <= x} >= (1/2)(x / s~(x1))^(1/4) for
all x >= s~(x1). In particular a nonempty divergent set has at
least c x^(1/4) points of size <= x for large x and is never
O(log x)-thin. QED (iii).

## (iv) The boundary, exactly

**Satisfiable under Ax1-Ax3.** In the ghost-ray member S* of
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] -- a class-A
member by L34(a) -- take A := G = {g_0, g_1, ...}, the ghost set.
Then A is nonempty; every ghost is divergent, since
s(T^m(g_i)) = d_(i+m) is strictly increasing and unbounded
(L34(b)); A is T-invariant, since T(g_i) = g_(i+1) in G; A is
backward-closed, since T^(-1)(g_0) is empty and
T^(-1)(g_(i+1)) = {g_i} -- no point of the N-part maps into G by
the construction on L34; and A is log-thin, since d_m >= 4 (5/4)^m
(L34(b)) gives #{i : d_i <= x} <= log(x/4)/log(5/4) + 1 = O(log x).
So S* |= P'.

**Unsatisfiable under Ax1-Ax3 + BX(eps, 2).** Suppose a member S
with BX(eps, 2) has a set A witnessing P'. Pick a divergent g in A.
By (ii), m1 := min{m : pi(T^m(g)) = 1} exists; put
x1 := T^(m1+1)(g). Then x1 in A by T-invariance; x1 is unit-label
(Lemma B), divergent (tail of g's orbit), hence non-periodic (as in
(iii)). Backward-closure T^(-1)(A) subset A gives, by induction on
m, T^(-m)(x1) subset A for every m, so Anc(x1) subset A. But the
unit branch of (i) makes Anc(x1) at least x^(1/4)-thick, while A is
O(log x)-thin: contradiction, since (1/2)(x / s~(x1))^(1/4) exceeds
any C log x for large x. So no BX(eps, 2) member satisfies P'. QED
(iv).

**Scope of the S* leg.** The satisfiability leg is about the
invariant ghost set G, not about the full divergent set D(S*): the
N-part of S* is the genuine map, whose divergent set is unknown, so
P' deliberately quantifies over SOME invariant backward-closed
log-thin divergent set, and G is one. No claim about D(S*) itself,
and none about the genuine map, is made or needed.

## Axiom usage, read off the proofs

The zero branch of (i) uses BX1, BX2, BX3 at level 1 and Lemma S
(= Ax2); the unit branch uses Ax2 and BX0-BX3 at levels <= 2
(through [[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]](ii));
(ii) uses Ax2 only; (iii) and (iv) use (i), (ii), and Lemma B (BX2
at level 1). Ax1 and Ax3 are used nowhere: the separation P' is
carried entirely by backward completeness and label transport.
