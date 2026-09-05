---
name: theory/g2_divergence/c1/L14_odd_children_rotation/_proof
desc: |
  Proof of L14 (odd children rotation): parameterization of odd
  children, the 4x+1 rotation, the inline valuation identity
  v_3(4^N - 1) = 1 + v_3(N) and the single-3^h-cycle conclusion,
  zero-error equidistribution, and the depth-D rigidity induction
  with its level-consumption bookkeeping.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/c1/L14_odd_children_rotation/_proof

***

Throughout, C is the charter map on Z_{>=1} (C(n) = n/2 for even n, 3n+1
for odd n). For odd u in Z_{>=1}, an odd child of u is an odd
v in Z_{>=1} whose C-orbit reaches u through even numbers only:
v -> 3v+1 -> (halvings) -> u; equivalently (the halvings are forced)
3v + 1 = 2^k u for some k >= 1.

**(0) and (1): parameterization.**

*Proof.* Given odd v with 3v + 1 = 2^k u: 3v + 1 is even, so k >= 1.
Conversely, given k >= 1, v = (2^k u - 1)/3 is an integer iff
2^k u == 1 (mod 3), and any such integer v is automatically odd and
positive: odd because 2^k u is even and == 1 (mod 3), i.e.
2^k u == 4 (mod 6), so 2^k u - 1 == 3 (mod 6) is 3 times an odd number;
positive because 2^k u >= 2. Since 2 == -1 (mod 3),
2^k u == (-1)^k u (mod 3). If 3 | u this is 0 for every k -- no k works,
proving (0). If u == 1 (mod 3) it equals 1 iff k is even (so k >= 2); if
u == 2 (mod 3) iff k is odd (so k >= 1). Listing the admissible k in
increasing order -- k_0, k_0 + 2, k_0 + 4, ... with k_0 = eps(u) = 2
resp. 1 -- gives exactly v_t = (2^{eps + 2t} u - 1)/3, t >= 0. QED.

**(2): rotation.**

*Proof.* 3 v_{t+1} + 1 = 2^{eps + 2(t+1)} u = 4 * 2^{eps + 2t} u
= 4 (3 v_t + 1) = 12 v_t + 4, so 3 v_{t+1} = 12 v_t + 3, i.e.
v_{t+1} = 4 v_t + 1 = sigma(v_t). QED.

**(3): sigma is a single 3^h-cycle on Z/3^h.**

*Proof.* Iterating the affine map, sigma^N(x) = 4^N x + (4^N - 1)/3
(geometric sum; (4^N - 1)/3 is an integer since 4 == 1 (mod 3)).

*Valuation identity, proved inline:* v_3(4^N - 1) = 1 + v_3(N) for every
N >= 1. Write 4^N - 1 = 3 S_N with S_N = 1 + 4 + ... + 4^{N-1}. Since
4 == 1 (mod 3), S_N == N (mod 3); so if 3 does not divide N then
v_3(S_N) = 0 and v_3(4^N - 1) = 1 exactly. If N = 3M, factor
4^N - 1 = (4^M - 1) Q_M with Q_M = 4^{2M} + 4^M + 1; mod 9 the value 4^M
is 1, 4, or 7, making Q_M congruent to 3, 21, or 57, each == 3 (mod 9),
so v_3(Q_M) = 1 exactly and v_3(4^{3M} - 1) = v_3(4^M - 1) + 1. Induction
on v_3(N), with the 3-does-not-divide-N case as base, gives the identity.

*Single cycle.* sigma^N = id on Z/3^h requires in particular
sigma^N(0) = (4^N - 1)/3 == 0 (mod 3^h), i.e. v_3(4^N - 1) >= h + 1, i.e.
v_3(N) >= h by the identity, i.e. 3^h | N. Conversely if 3^h | N then
v_3(4^N - 1) >= h + 1, so 4^N == 1 (mod 3^{h+1}); then both
4^N x == x (mod 3^h) (indeed mod 3^{h+1}) and (4^N - 1)/3 == 0 (mod 3^h),
so sigma^N = id on Z/3^h. Hence sigma has order exactly 3^h as a
permutation of Z/3^h. Every cycle length of sigma divides the order and
their lcm equals it; since the order is 3^h and all cycle lengths are
powers of 3, some cycle has length exactly 3^h -- i.e. it exhausts all
3^h elements: sigma is a single 3^h-cycle. QED.

**(4): zero-error equidistribution.**

*Proof.* Immediate from (2) + (3): reduction mod 3^h commutes with sigma,
so v_t, ..., v_{t+3^h-1} reduce to 3^h consecutive states of a single
3^h-cycle on Z/3^h -- every class exactly once. QED.

**(R): depth-D rigidity.**

*Statement.* For D >= 1 set J = J(D) = 1 + floor((D-1)/2) and
M = 2*3^J. If m == m' (mod M), the depth-D backward C-trees of m and m'
have the same shape: the same set of admissible path words in {E, O}*
(|w| <= D), where an E-edge is x -> 2x (always admissible) and an O-edge
is x -> (x-1)/3 (admissible iff x == 4 (mod 6), by
[[theory/g2_divergence/c1/L12_preimage_characterization/_index|L12]]).

*Proof.* Nodes are indexed by their path word w from the root; write
x_w, x'_w for the node values over m, m' and b(w) for the number of O's
in w. We prove by induction on |w| the invariant: (i) w is admissible
over m iff over m'; (ii) x_w and x'_w have the same parity; (iii) if
e(w) := J - b(w) >= 1 then x_w == x'_w (mod 2*3^{e(w)}).

*Base* |w| = 0: x = m, x' = m'; (iii) holds with e = J >= 1, (ii)
follows from m == m' (mod 2), (i) is vacuous.

*Step.* Let w satisfy the invariant, |w| <= D - 1.

E-extension: always admissible in both trees, so (i) holds for wE. The
children are 2 x_w, 2 x'_w: both even, so (ii). If e(wE) = e(w) >= 1,
then x_w - x'_w = 2*3^e s gives 2 x_w - 2 x'_w = 4*3^e s == 0
(mod 2*3^e): (iii) at the same exponent -- an E-step consumes no level.

O-extension: the admissibility test is x_w == 4 (mod 6). Two cases.

Case x_w odd (by (ii), x'_w is odd too): the test fails in both trees
(odd nodes never branch, L12), so wO is inadmissible in both -- (i) holds
with no residue data consumed. O-ended nodes never need clause (iii).

Case x_w even (hence x'_w even): we claim e(w) >= 1, so (iii) applies and
x_w == x'_w (mod 2*3^{e(w)}) with e(w) >= 1 determines the mod-6 test
identically in both trees -- (i) for wO. Indeed a path w of length
<= D - 1 with even endpoint either is empty or ends in E (an O-edge lands
on an odd node). No two O's are adjacent in any admissible word: an O
lands on an odd node, whose only child is its E-child. So the O's of w
sit non-adjacently among its first |w| - 1 edges, giving
b(w) <= ceil((|w| - 1)/2) <= ceil((D - 2)/2) = floor((D-1)/2) = J - 1,
hence e(w) = J - b(w) >= 1 as claimed. If the test passes, the O-children
are (x_w - 1)/3 and (x'_w - 1)/3: both odd, so (ii); and
x_w - x'_w = 2*3^e s gives (x_w - 1)/3 - (x'_w - 1)/3 = 2*3^{e-1} s == 0
(mod 2*3^{e-1}), so (iii) holds at exponent e(wO) = e(w) - 1 -- an O-step
consumes exactly one level. When e(wO) = 0, clause (iii) is vacuous and
(ii) was established directly.

The invariant gives (i) for every word of length <= D: the two depth-D
trees have identical admissible-word sets with identical edge types.
QED (R).

*Minimality caveat.* The proof gives sufficiency of the modulus
2*3^{J(D)}. Minimality in the 2*3^j scale is not claimed in general; it
is machine-witnessed for D <= 6 (for each D in 2..6 the evidence exhibits
two integers congruent mod 2*3^{J(D)-1} with different depth-D shapes).
Independent searches have found matching witnesses at D = 7 and D = 8 as
well; the claim here remains D <= 6.

**Cousin mirror (sign-blindness, derived alongside).** For
Cm (3n-1 charter-style), odd children satisfy 3v - 1 = 2^k u, so
admissibility is 2^k u == -1 (mod 3): the parities mirror (k odd for
u == 1 (mod 3), k even for u == 2 (mod 3), i.e.
eps_-(u) = 1 resp. 2), children are w_t = (2^{eps_- + 2t} u + 1)/3, and
the same telescoping gives w_{t+1} = 4 w_t - 1 = sigma_-(w_t). The map
sigma_-(x) = 4x - 1 is likewise a single 3^h-cycle mod 3^h: either rerun
the valuation computation with the constant negated
(sigma_-^N(x) = 4^N x - (4^N - 1)/3), or conjugate --
sigma_-(-z) == -sigma(z) (mod 3^h), so negation intertwines the two
permutations and carries the single cycle across. Zero-error
equidistribution follows verbatim. The +1 enters the backward-tree theory
only via which small cycles exist and hence which root data is reachable
from 1 -- the local rotation machinery cannot distinguish the signs.
