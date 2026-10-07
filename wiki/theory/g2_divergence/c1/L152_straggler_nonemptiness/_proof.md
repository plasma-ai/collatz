---
name: theory/g2_divergence/c1/L152_straggler_nonemptiness/_proof
desc: |
  Proof of L152 (straggler nonemptiness): frac normal form of every
  one-generation cut, the off-lattice lemma (u0 = 5 thresholds are
  never lattice points), threshold separation with tail bands, an
  integer realization lemma, and the assembly; plus the sterile
  variant and the sign-mirror transcription.
tags: []
sources: []
created: 2026-07-23T21:05:00Z
updated: 2026-10-07T19:28:42Z
---

# theory/g2_divergence/c1/L152_straggler_nonemptiness/_proof

***

Throughout, x >= 2 is an integer, N = 3x + 1, and u denotes an odd
unit (odd, not divisible by 3) with u <= x. Set eps(u) = 2 if
u == 1 (mod 3), else 1. The odd children of u are
v_t = (2^(eps(u)+2t) u - 1)/3 for t >= 0 (integers, since
2^(eps+2t) u == 1 (mod 3)); v_t <= x iff 2^(eps+2t) u <= N (multiply
out: 3 v_t <= 3x <=> 2^(eps+2t) u - 1 <= N - 1); a child is sterile
iff v_t == 0 (mod 3). Define T(u,x) = #{t >= 0 : v_t <= x},
K(u,x) = max{k >= 0 : 2^k u <= N},
kappa(u,x) = K - eps - 2(T-1), and frac(u,x) = log2(N/u) - K, so
2^frac = N/(2^K u) lies in [1,2). Since t is in the window exactly
when eps + 2t <= K, we get K - eps = 2(T-1) + kappa with kappa in
{0,1}. Writing m = eps(u) + 2t for the t-th branch exponent, the
one-generation child data of (u,x) is the multiset over t = 0..T-1 of
tuples (v_t mod 9, K - K(v_t,x), T(v_t,x) mod 3, kappa(v_t,x),
B_1(v_t,x), eps(v_t)) with the sterile count, and B_b(u,x) is the
depth-b pure-lattice bucket: the 2b bits frac >= frac(b' log2 3) and
frac >= frac(-b' log2 3), b' = 1..b. With f(b') the integer
satisfying 2^f <= 3^b' < 2^(f+1) (computed by exact integer
comparison), these bits are the integer comparisons
3^b' 2^K u <= 2^f N and 2^(K+f+1) u <= 3^b' N respectively.

## 1. Frac normal form of the one-generation cuts

Fix the node (u, x) with scale K = K(u,x) and consider the branch
t with exponent m = eps + 2t, child v = v_t. Every coordinate of the
child's tuple is decided by u mod 27, (T, kappa, eps), and finitely
many threshold comparisons on 2^frac, as follows.

**Child scale.** For j >= 0: 2^j v <= N iff 2^(j+m) u <= 3N + 2^j
(substitute 3v = 2^m u - 1 and multiply by 2^j). Hence
K(v, x) = max{j : 2^(j+m) u <= 3N + 2^j}.

**Selector.** For u >= 5 the child scale satisfies
K(v) in {K - m + 1, K - m + 2}, and K(v) = K - m + 2 iff
2^frac >= r_sel(u, m) := (4/3)(1 - 2^(-m)/u). Proof of the bracket:
at j = K - m + 1 the right side of the scale identity is
3N + 2^(K+1-m) >= 3 2^K u > 2^(K+1) u, so j = K - m + 1 qualifies;
at j = K - m + 3 we would need 2^(K+3) u <= 3N + 2^(K+3-m), but
3N < 3 2^(K+1) u = 6 2^K u and 2^(K+3-m) <= 2^(K+2) = 4 2^K
give 3N + 2^(K+3-m) < 2^K (6u + 4) < 8u 2^K = 2^(K+3) u using
u > 2 (6u + 4 < 8u iff u > 2). For
the threshold: j = K - m + 2 qualifies iff
2^(K+2) u <= 3N + 2^(K+2-m); dividing by 2^K u and using
2^frac = N/(2^K u) this reads 4 <= 3 2^frac + 2^(2-m)/u, i.e.
2^frac >= (4 - 2^(2-m)/u)/3 = r_sel(u, m).

**Child phase cuts.** Write K_v = K(v) = K - m + 1 + s with s in
{0,1}. The two bits of B_1(v) at the child's own scale are
3 2^(K_v) v <= 2N and 2^(K_v + 2) v <= 3N (the b' = 1 lattice cuts
of v, with f(1) = 1). Pull both back through 3v = 2^m u - 1: the
first is equivalent to 2^(K_v + m) u <= 2N + 2^(K_v), and dividing
by 2^K u gives 2^(1+s) <= 2 2^frac + 2^(1+s-m)/u, i.e.
2^frac >= 2^s (1 - 2^(-m)/u); the second is equivalent to
2^(K_v + m + 2) u <= 9N + 2^(K_v + 2), i.e.
2^frac >= (2^(3+s)/9)(1 - 2^(-m)/u). At s = 0 both thresholds fall
below 1, so on 2^frac in [1,2) those instances are vacuously
satisfied; the nontrivial thresholds are the s = 1 instances, which
equal the s = 0 instances multiplied by 2. So the threshold set
these cuts contribute is independent of s: the B-cut threshold is
2(1 - 2^(-m)/u) and the A-cut threshold is (16/9)(1 - 2^(-m)/u).

**Class coordinates.** v_t mod 9, eps(v_t), and sterility are
functions of u mod 27 and t: v_0 = (2^eps u - 1)/3 reduces a mod-27
datum to a mod-9 datum, and the rotation v_{t+1} = 4 v_t + 1
([[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14]], used as
an identity and immediate from the formula) advances it. T(v) and
kappa(v) are functions of (K(v), eps(v)) through the kappa identity
of the preamble (T(v) = floor((K(v) - eps(v))/2) + 1 when
K(v) >= eps(v), else 0).

**Summary.** The entire one-generation behavior of the stratum
(u fixed, K fixed) is a function of which side of finitely many
rational points the value 2^frac = N/(2^K u) falls on: the selector,
A-cut, and B-cut thresholds per branch m, all of the form
(rational)(1 - 2^(-m)/u) reduced into [1,2), plus the lattice bucket
rationals 3^b'/2^f(b') and 2^(f(b')+1)/3^b'. Every comparison is
exact integer arithmetic.

## 2. Off-lattice lemma

**Lemma A.** Let u >= 5 be an odd unit, m >= 1, and let r be any of
the thresholds r_sel(u, m), (16/9)(1 - 2^(-m)/u),
2(1 - 2^(-m)/u), up to multiplication by a power of 2. Then
r != 3^a 2^sigma for all integers a, sigma: no threshold is a
lattice point.

*Proof.* Each listed r equals 3^(a0) 2^(s0) (u 2^m - 1)/u for some
integers a0, s0. Suppose r = 3^a 2^sigma. Clearing denominators
yields an equation (u 2^m - 1) 3^(a1) 2^(s1) = u 3^(a2) 2^(s2) with
nonnegative exponents. The left side is divisible by u; but
gcd(u, u 2^m - 1) = gcd(u, 1) = 1, and gcd(u, 6) = 1 since u is an
odd unit, so u is coprime to every factor on the left. Hence u
divides 1, contradicting u >= 5. QED.

For u0 = 5 every decision threshold of section 1 therefore lies in
the open interior of some depth-b lattice cell, for every b: lattice
cut points never collide with it. (Concretely, the reduced
denominator of each threshold carries the factor 5; the evidence
prints this factor certificate per threshold.)

## 3. Separation of the pivot threshold

The construction pivots on the t0 = 1 selector threshold of u0 = 5:
eps(5) = 1, branch exponents m = 1 + 2t, and
r0 = r_sel(5, 3) = (4/3)(39/40) = 13/10, whose child is
v_1 = (2^3 5 - 1)/3 = 13, fertile (13 == 1 mod 3). Two separations
hold, both exact.

1. (Explicit list.) r0 differs from every other decision threshold
   of u0 = 5 with m <= 60 -- the evidence compares the reduced
   rationals exactly; the minimum distance is
   |53/40 - 13/10| = 1/40, attained by r_sel(5, 5) = 53/40.
2. (Tail, m > 60.) For m > 60 the selector thresholds lie in the
   band ((4/3)(1 - 2^(-60)/5), 4/3), of rational width less than
   4/(5 2^60); the A-cut thresholds lie in the corresponding band
   below 16/9 and the B-cut thresholds in the band below 2. The
   construction window of section 5 has upper end at most 53/40,
   and 4/3 - 53/40 = 1/120, so the selector band -- and a fortiori
   the two higher bands -- stays at distance at least
   1/120 - 4/(5 2^60) > 0 from every point of the window. Only this
   disjointness is load-bearing; the evidence asserts it per
   instance.

## 4. Realization lemma

**Lemma B.** Fix an integer K >= 3 and rationals
1 <= r_lo < r_hi <= 2 with 5 2^K (r_hi - r_lo) > 6. Then there is an
integer N == 1 (mod 3) with r_lo < N/(5 2^K) < r_hi; setting
x = (N - 1)/3, the node (5, x) satisfies x >= 2 and K(5, x) = K.

*Proof.* The open interval (5 2^K r_lo, 5 2^K r_hi) has length
greater than 6, so it contains at least two integers congruent to 1
mod 3; pick one, N (constructively: the ceiling of the left end,
then at most two increments). x = (N-1)/3 is a positive integer with
N = 3x + 1, and x >= 2 since N > 5 2^K >= 40. Finally
5 2^K <= 5 2^K r_lo < N < 5 2^K r_hi <= 5 2^(K+1) pins
K(5, x) = K. QED.

Any two nodes realized at the same K share T = floor((K - 1)/2) + 1
(eps(5) = 1), kappa = K - 1 - 2(T-1), and trivially
u0 mod 27 = 5.

## 5. Proof of the claim

Fix b >= 1. Let AVOID be the finite set of rationals consisting of
the depth-b lattice rationals 3^b'/2^f(b') and 2^(f(b')+1)/3^b'
(b' = 1..b) together with every decision threshold of section 1 for
u0 = 5 with m <= 60, EXCEPT r0 = 13/10 itself. By Lemma A, r0 is not
a lattice rational at any depth; by section 3(1) it differs from
every other listed threshold. Hence
r_lo := max{r in AVOID : r < r0} and
r_hi := min{r in AVOID : r > r0} satisfy r_lo < r0 < r_hi, and the
open window (r_lo, r_hi) contains no lattice cut of depth <= b and
no decision threshold with m <= 60, and by section 3(2) it is
disjoint from all three m > 60 threshold bands (its upper end is at
most 53/40, the smallest threshold above r0).

Choose K = K(b): any integer with K >= 120 and
5 2^K min(r0 - r_lo, r_hi - r0) > 6 -- such K exists since the
window has positive rational width, and it must be allowed to grow
with b, because the depth-b lattice rationals accumulate near r0 as
b grows and the window narrows accordingly. Apply Lemma B twice: N1
in the sub-window (r_lo, r0), N2 in (r0, r_hi); x_i = (N_i - 1)/3.

**Key equality.** Both nodes have u0 = 5 and the same K, hence the
same (u mod 27, T, kappa) (section 4). Every depth-b bucket bit of
B_b is a cut at a lattice rational lying outside (r_lo, r_hi), while
N1/(5 2^K) and N2/(5 2^K) both lie inside; so both nodes sit on the
same side of every bucket cut: B_b agrees bit for bit.

**Data difference, only at t0 = 1.** For every branch t != t0 with
exponent m = 1 + 2t: if m <= 60, its selector, A-cut, and B-cut
thresholds are in AVOID, hence outside the window, hence both nodes
sit on the same side -- K(v_t) agrees, and then B_1(v_t) (computed
at the common child scale) agrees; if m > 60, the same holds by
tail disjointness. The class coordinates (v_t mod 9, eps(v_t),
sterility) are shared functions of u0 mod 27 and t, and
(T', kappa') are functions of the shared (K(v_t), eps(v_t)), so the
full tuple of branch t agrees. For t0 = 1 (m = 3): on the N1 side,
2^frac < 13/10, so the selector fails and K(v_1) = K - 2 (drop 2);
on the N2 side, 2^frac > 13/10 and K(v_1) = K - 1 (drop 1). The
K-drop coordinate differs, and (T', kappa') differ correspondingly
(both computed at eps(13) = 2). v_1 = 13 is fertile.

**Multiset difference.** The two child multisets agree in the
T - 1 tuples of the branches t != t0 (a common sub-multiset M) and
differ in the t0 tuple: if the multisets were equal, removing M
from both would leave equal singletons, contradicting the K-drop
difference. The sterile count agrees (same class pattern), so the
difference is genuinely in the recursing data. QED.

## 6. The sterile variant

Running the same construction at t0 = 0 (m = 1, pivot
r_sel(5, 1) = (4/3)(9/10) = 6/5, child v_0 = (2 5 - 1)/3 = 3,
sterile) realizes a key-equal pair whose difference is a STERILE
child's K-drop: K(v_0) in {K, K + 1}, drops 0 versus -1. The
argument of section 5 runs verbatim with r0 replaced by 6/5 (its
separation from the other thresholds is part of the same explicit
list and tail-band check; the window's upper end is then at most
the smallest listed threshold above 6/5, still below the tail
bands). This is the anatomy of the measured stragglers whose
differing coordinate is a sterile child's scale: the same-unit,
different-x witness shape is forced by the mechanism proved here.

## Remarks

1. **Quantifier honesty.** The "for every b" strength is carried by
   the proof (one off-lattice pivot plus positive window width);
   the evidence re-executes the construction from raw integers at
   b = 1..30 per variant, with no threshold shortcuts -- key
   equality and the single-branch difference are recomputed from
   the integers N_i, never assumed. The machine range is
   illustration.
2. **Scale growth.** K(b) must grow with b: by three-distance the
   gap around r0 in the depth-b lattice rationals shrinks (it is at
   least of order 1/(10 3^b) since distinct rationals p/q and p'/q'
   differ by at least 1/(q q'), and at most of order the
   equidistribution gap), so the window-width condition
   5 2^K (width) > 6 forces K to grow without bound in b, while the
   lower bound shows that K > b log2 3 + log2 12 (linear in b)
   always suffices. The evidence chooses the least admissible
   K >= 120 per depth.
3. **Sign mirror (transcription only; nothing run).** In the -1
   system the children are v = (2^m u + 1)/3, the additive term of
   every pullback cut enters with the opposite sign, and each
   threshold becomes (rational)(1 + 2^(-m)/u). Lemma A's
   coprimality argument is sign-blind. No mirror construction is
   claimed.
4. **What is consumed.** The construction consumes exactly one off-lattice
   threshold (Lemma A) and positive window width (section 3); it does not bound
   how many stragglers survive at a given depth -- the census question is out of
   scope (in-statement), and the affine-refinement companion is the
   [[research/g2_divergence/c1/straggler_nonemptiness_l152/doors/affine_refinement_case/_index|affine_refinement_case]]
   door.
