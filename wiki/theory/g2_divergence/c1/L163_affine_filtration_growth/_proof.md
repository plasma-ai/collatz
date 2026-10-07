---
name: theory/g2_divergence/c1/L163_affine_filtration_growth/_proof
desc: |
  Proof of L163 (affine filtration growth): the substitution
  identity by exact integer algebra; sigma_1's two-generation
  failure by reduction to the first free coordinate plus explicit
  adjacent-x witnesses, with a uniform-in-K child-scale stability
  lemma; and the K-even exact-equality anatomy.
tags: []
sources: []
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T22:41:31Z
---

# theory/g2_divergence/c1/L163_affine_filtration_growth/_proof

***

Setting as in the claim statement: x >= 2, N = 3x + 1, odd unit u,
eps(u) = 2 if u == 1 (mod 3) else 1, children
v_t = (2^(eps+2t) u - 1)/3 with branch exponent m = eps + 2t,
v_t <= x iff 2^m u <= N, K(u,x) = max{k >= 0 : 2^k u <= N},
T = floor((K - eps)/2) + 1 for K >= eps, kappa = K - eps - 2(T-1) in
{0,1}. The restated one-line derivations used below: for a child v at
branch m and any j >= 0, 2^j v <= N iff 2^(j+m) u <= 3N + 2^j
(substitute 3v = 2^m u - 1); hence for u >= 5,
K(v) in {K - m + 1, K - m + 2}, with K(v) = K - m + 2 iff the
selector 2^(K+2) u <= 3N + 2^(K+2-m) holds (the bracket is proved in
L152's _proof.md section 1 and is not repeated). sigma_1(u,x) =
(u mod 27, T, kappa, A) with A the 3T bits named in-statement; the
one-generation exactness of sigma_1 -- it determines the child
multiset one level coarser, all u, x -- is the input claim of
[[theory/g2_divergence/c1/L133_boundary_consumption_transitions/_index|L133]]
(the boundary-consumption theorem), whose reduction step below is
re-verified elementwise by
the evidence sweep.

## 1. Proof of (a): the substitution identity

Multiply the child-level selector 2^(K_v+2) v <= 3N + 2^(K_v+2-m')
by 3 and substitute 3v = 2^m u - 1:
2^(K_v+2) (2^m u - 1) <= 9N + 3 2^(K_v+2-m'), i.e.

    2^(K_v+m+2) u <= 9N + 3 2^(K_v+2-m') + 2^(K_v+2).

Every step is an equivalence over the integers (multiplication by
3 > 0, exact substitution). In general, a cut
p 2^i v <= 3^b N + c 2^j at the child, multiplied by 3 with the same
substitution, becomes p 2^(i+m) u <= 3^(b+1) N + 3c 2^j + p 2^i at
the parent: coefficient one 3-power higher, additive terms 3c 2^j
(the old term tripled) and p 2^i (one new term). QED (a).

## 2. Proof of (b): reduction, then the witness

**Reduction to the first free coordinate.** Fix two nodes with equal
sigma_1. Their per-t child sequences agree element-wise in the
one-level data: the class column v_t mod 9 (hence eps(v_t) and
sterility) is a function of u mod 27 and t (v_0 = (2^eps u - 1)/3
maps a mod-27 datum to a mod-9 datum, and the rotation
v_{t+1} = 4 v_t + 1 advances it); the K-drop K - K(v_t) is decided
by the t-th selector bit, which is a coordinate of A; T(v_t) mod 3
and kappa(v_t) are functions of (K(v_t), eps(v_t)) by the kappa
identity; and B_1(v_t) is decided by the two pullback bits, also
coordinates of A. So any D2 difference between equal-sigma_1 nodes
must occur inside a fertile child's grandchild multiset
{(w mod 3, K(v) - K(w), T(w) mod 3, kappa(w))}. Within that multiset,
w_s mod 3 is a function of v mod 9 and s (the same class argument one
level down), and (T(w) mod 3, kappa(w)) are functions of
(K(w), eps(w)); so the first datum free to differ is a grandchild
scale drop K(v) - K(w) -- decided, by the selector applied at
(v, m'), by the (a)-cut. The (a)-cut is NOT a coordinate of sigma_1,
which carries exactly one generation of bits; nothing in sigma_1
pins it.

**The witness pair at K = 24.** Take u = 5, x1 = 47535445,
x2 = 47535444 = x1 - 1; then N1 = 3 x1 + 1 = 142606336 = 17 2^23 and
N2 = N1 - 3 = 142606333.

- Scale and window: 5 2^24 = 83886080 <= N2 < N1 < 167772160 =
  5 2^25, so K = 24 at both nodes; eps(5) = 1, T = 12, kappa = 1 at
  both. (Uniformly in even K >= 2: both N1 = 17 2^(K-1) and N1 - 3
  lie in [5 2^K, 5 2^(K+1)) since 10 2^(K-1) <= 17 2^(K-1) - 3 and
  17 2^(K-1) < 20 2^(K-1).)
- Child-scale stability, uniform in even K. K(v, .) can differ
  between N2 and N1 = N2 + 3 only if 2^j v lands in (N2, N1] =
  {N1 - 2, N1 - 1, N1} for some j >= 0, where v is a windowed child
  of u = 5 (odd, v <= x). The three candidates: 2^j v = N1 =
  17 2^(K-1) forces v = 17 (the only odd part), and 17 is not a
  child of 5 (2^m 5 = 3 17 + 1 = 52 has no solution); 2^j v =
  N1 - 1 (odd) forces j = 0 and v = N1 - 1 > x; 2^j v = N1 - 2 =
  2 (17 2^(K-2) - 1) forces j = 1 and v = 17 2^(K-2) - 1 > x for
  K >= 4 (3v = 51 2^(K-2) - 3 exceeds 3x = N1 - 1 = 34 2^(K-2) - 1
  since 51 > 34). So every windowed child's K(v_t) is stable across the
  pair, at every even K >= 4 -- one of the (c)-family margin
  conditions holds uniformly, not merely at the checked scales.
- All 36 sigma_1 bits are equal at (x1, x2). Each bit is a
  comparison of p 2^i 5 against a right side whose N-coefficient is
  3, 9 or 6, so the right side differs by exactly three times that
  coefficient between the nodes (N1 - N2 = 3): 9 for selector bits,
  27 for the 9N pullback bits, 18 for the 6N pullback bits.
  The evidence does not rely on margin reasoning: it evaluates
  every bit directly on both nodes and finds equality (the actual
  minimum margin at K = 24 is 3 2^23 = 25165824, astronomically
  above 27).
- The decider at (v = 13, m' = 2), child form: 2^25 13 <= 3N + 2^23.
  At N1: 2^25 13 = 436207616 = 427819008 + 8388608 = 3 N1 + 2^23 --
  EQUALITY, the cut holds, K(w) = K_v and the drop is 0 (indeed
  w = (2^2 13 - 1)/3 = 17 and 2^23 17 = N1 exactly). At N2:
  3 N2 + 2^23 = 436207607 < 436207616 -- the cut fails,
  K(w) = K_v - 1, drop 1. By (a) the parent form is
  2^28 5 <= 9N + 3 2^23 + 2^25; the evidence verifies child and
  parent forms agree on each node and differ across the pair.

Hence D2(5, x1) != D2(5, x2) at (t = 1, s = 0) while
sigma_1(5, x1) = sigma_1(5, x2). The second pair, u = 5,
x1 = 3042268501, x2 = 3042268500 (K = 30, T = 15, kappa = 1, all 45
bits equal), verifies identically -- it is the K = 30 member of the
(c)-family. QED (b).

## 3. Proof of (c): the exact-equality anatomy

For even K, N1 = 17 2^(K-1) == 2^K == 1 (mod 3), so x1 = (N1 - 1)/3 is an
integer; set x2 = x1 - 1. Then 3 N1 = 51 2^(K-1), and the child-level selector
at (13, m' = 2) with K_v = K - 1 reads 2^(K+1) 13 <= 3N + 2^(K-1). At N1 both
sides equal 52 2^(K-1): the cut holds with equality, identically in K. At
N2 = N1 - 3 the right side is smaller by 9, so the cut fails. The pair is
therefore a (b)-witness at scale K exactly when the remaining sigma_1 bits agree
at (x1, x2) -- a finite margin check per K, which passes at K = 24 and K = 30
(machine-verified; these are the two witness pairs of section 2). The all-even-K
statement -- that the margins never obstruct -- is OPEN as stated. The margins
do not appear to need the accumulation analysis of
[[theory/g2_divergence/c1/L152_straggler_nonemptiness/_index|L152]]'s separation
section: at N1 every selector bit has margin 11 2^(K-1) + 2^(K+2-m) > 0, so
K(v_t) = K - m + 2 for every windowed child, and the 9N and 6N pullback bits
then have margins 2^(K+4-m) - 7 2^(K-1) and 3 2^(K+2-m) - 18 2^(K-1); each
margin has absolute value at least 3 2^(K-1) (the K = 24 minimum 3 2^23 of
section 2) and each positive one is at least 9 2^(K-1), above every right-side
difference at every even K >= 4. This computation is a remark, not part of
the proof of (c) as scoped. See the
[[research/g2_divergence/c1/affine_filtration_growth_l163/doors/all_even_k_uniformity/_index|all_even_k_uniformity]]
door. QED (c), as scoped.

## Remarks

1. **Both growth axes now carry theorems.** L152 proves every pure-lattice
   bucket fails at one generation, at every lattice depth; this page proves the
   exact affine state fails at two generations. What remains of the
   filtration-growth conjecture is the g -> g+1 induction for every g -- the
   (a)-identity supplies the cut family, the witness machinery here is the
   g = 1 -> 2 case; see the
   [[research/g2_divergence/c1/affine_filtration_growth_l163/doors/g_induction/_index|g_induction]]
   door.
2. **Thinness.** The deciding bands have phase width about 2^(-m')/v, so sweep
   censuses see few natural collisions; the growth is real but thin --
   consistent with the measured straggler-census constancy, which remains the
   sharpest kill-or-confirm numerical target (see the
   [[research/g2_divergence/c1/affine_filtration_growth_l163/doors/census_constancy/_index|census_constancy]]
   door).
3. **Sign scope.** +1 system only; the mirror is not run. The
   additive terms of every cut here are the -1 of the inverse map
   made visible; the substitution of (a) is sign-blind as algebra,
   but no mirror witness is claimed.
