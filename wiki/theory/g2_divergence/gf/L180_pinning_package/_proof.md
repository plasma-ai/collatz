---
name: theory/g2_divergence/gf/L180_pinning_package/_proof
desc: |
  Proof of L180 (the pinning package): Lemma R by halving descent
  and unit-step arithmetic; Sub-lemma P (word-to-orbit periodicity,
  restated from L172); Prop W by F_2-linear-recurrence determinism
  plus Sub-lemma P; Prop W' by the exact gap law, reduced mod p^s
  and bounded by lifting-the-exponent; family C by explicit
  construction. With the Remark-I indicator dichotomy.
tags: []
sources: []
created: 2026-07-23T22:45:00Z
updated: 2026-10-07T22:41:41Z
---

# theory/g2_divergence/gf/L180_pinning_package/_proof

***

## Setting

As in
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172]]:
a >= 3 odd, k odd, sigma in {0, 1}; U(x) = (a x + k)/2^sigma for
odd x, U(x) = x/2 for even x; a_m = U^m(n), w_m = a_m mod 2 (the
parity word), F_n(z) = sum_m a_m z^m as a formal power series over
Z.

For a prime p and an integer series G = sum_m b_m z^m, the p-adic
radius is R_p(G) = 1 / limsup_m |b_m|_p^{1/m}; since |b_m|_p <= 1,
always R_p(G) >= 1, and

    R_p(G) > 1  <=>  there is eps > 0 with v_p(b_m) >= eps m
                     for all large m,                         (RAD)

where v_p(0) = +infinity is allowed. R_infty(G) is the archimedean
radius. "D2 orbit" means limsup |a_m|^{1/m} = lambda > 1 (so
R_infty(F_n) = 1/lambda < 1).

Standing exclusion: "not eventually periodic" excludes orbits
hitting 0 (0 is an even fixed point of U), so a_m != 0 and
|a_m| >= 1 throughout. The only growth bound used below:
|a_m| <= (a + |k|)^m |a_0| (one step multiplies |x| by at most
a + |k| when |x| >= 1).

## Lemma R (adelic radius pinning)

**Let (a_m) be an orbit of U that is not eventually periodic. Then
for every prime p with p not dividing k, v_p(a_m) = 0 for
infinitely many m. Consequently R_p(F_n) = 1 exactly, for every
such p. For the named maps (k = +-1) every prime is pinned, and a
D2 orbit has adelic convergence-radius product
R_infty(F_n) prod_p R_p(F_n) = 1/lambda < 1.**

*Proof.* (a) p = 2 (2 never divides odd k): if a_m were even for
all m >= M, every step from M on would be a halving, so
a_{M+j} = a_M / 2^j in Z for all j, forcing a_M = 0 -- excluded.
So a_m is odd infinitely often; in particular odd STEPS recur,
which is used throughout this page.

(b) p odd, p not dividing k: suppose p | a_m for all m >= M. By (a)
pick an odd a_m with m >= M. If sigma = 0, a_{m+1} = a a_m + k ==
k (mod p); if sigma = 1, a_{m+1} = (a a_m + k)/2 == k 2^{-1}
(mod p) -- in both cases a unit mod p since p does not divide k, so
v_p(a_{m+1}) = 0, contradicting p | a_{m+1}.

(c) Radii: |a_m|_p <= 1 gives R_p >= 1; the unit subsequence gives
limsup |a_m|_p^{1/m} = 1, so R_p = 1. With R_infty = 1/lambda under
D2 and all p pinned (k = +-1), the product is 1/lambda. **QED.**

*Remark (p | k is genuinely excluded).* For p | k step (b) breaks
(a a_m + k == 0 mod p when p | a_m); e.g. a = 3, k = 3 preserves
v_3 = 1 along odd steps. The case is vacuous for 3x+1, 3x-1, 5x+1
and is not investigated.

*Remark (minimal hypotheses).* The proof uses only that the orbit
avoids 0 and that odd values recur; the gap law of Prop W' below
holds on ANY orbit. "Not eventually periodic" is the reuse-relevant
hypothesis, not the minimal one -- eventually periodic orbits also
show recurring units, as the evidence harness exhibits.

*Consequence, stated exactly.* A Borel-Dwork-type criterion
(rationality from meromorphy at several places with radius product
> 1) gets no traction from radii of convergence: under D2 those
multiply to 1/lambda < 1 by hypothesis. Any such application must therefore
SUPPLY meromorphic continuation past a convergence barrier at some place. Two
routes exist: (a) raise a convergence radius by transforming the coefficient
stream -- closed at p = 2 for all finite-window transforms (Prop W) and at every
prime for the canonical faithful proxy (Prop W'); (b) prove genuine meromorphic
continuation with poles (convergence radius 1 does not preclude meromorphy --
any rational function shows that) -- no mechanism is known at any place; this is
residual door (e) on
[[research/g2_divergence/gf/pinning_package_l180/doors/mt1_below_radius_one_criterion/_index|the
MT1 door]].

## Sub-lemma P (word periodicity forces orbit periodicity)

**If the parity word (w_m) is eventually periodic -- say
w_{m+P} = w_m for all m >= K, P >= 1 -- then a_{m+P} = a_m for all
m >= K.**

This is exactly the onset-sharpening corollary of L172 (see
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof|the L172 proof]],
Steps 4-6 and the corollary after Step 6); the short proof is
restated so this page reads alone. *Proof.* For m >= K the step
applied at time m is determined by w_m, and the word segment on
[m, m + P) is the same for every m in K + P Z; so b_j = a_{K+jP}
satisfies b_{j+1} = psi(b_j) for the single affine map
psi(x) = (a^o x + c)/2^e, where o counts odd steps in the segment,
c in Z, and e = sigma o + (P - o) >= 1 (for sigma = 0, o = P is
impossible: an odd value maps to an even one). Set q = a^o / 2^e,
so v_2(q) = -e <= -1; the fixed point x* = c / (2^e - a^o) has odd
denominator, so v_2(x*) >= 0. Induction gives
b_j - x* = q^j (b_0 - x*). If b_0 != x*, then v_2(b_j - x*) =
-e j + v_2(b_0 - x*) -> -infinity, while b_j in Z and v_2(x*) >= 0
force v_2(b_j - x*) >= 0 for every j -- contradiction. So b_0 = x*,
and determinism (equal values have equal futures) propagates
a_{m+P} = a_m for all m >= K. **QED.**

## Proposition W (window closure at p = 2)

**Let (a_m) be an orbit of U that is not eventually periodic, let
c = (c_0, ..., c_{w-1}) in Z^w be not all zero, and set
nu = min { v_2(c_i) : c_i != 0 } and b_m = sum_i c_i a_{m+i} (the
c-window stream). Then v_2(b_m) = nu for infinitely many m. In
particular the stream G_c = sum_m b_m z^m satisfies R_2(G_c) = 1
and R_infty(G_c) <= 1: NO finite-window Z-linear transform of a
non-eventually-periodic orbit raises the 2-adic radius above 1, so
none can feed a Borel-Dwork-type product criterion at p = 2.**

*Proof.* Dividing every c_i by 2^nu shifts every v_2(b_m) by -nu
and changes no radius; assume nu = 0 and put S = { i : c_i odd }
(nonempty). Mod 2, b_m == sum_{i in S} w_{m+i}. Suppose
v_2(b_m) >= 1 for all m >= M; then the parity word satisfies the
fixed F_2-linear recurrence

    sum_{i in S} w_{m+i} == 0 (mod 2)   for all m >= M.       (REC)

Let L = max S. If L = 0 then (REC) reads w_m == 0 for m >= M. If
L >= 1, (REC) determines w_{m+L} from (w_m, ..., w_{m+L-1}) (L is
in S), so the window state in F_2^L evolves deterministically on a
finite state space: some state recurs, determinism cycles it, and
the word is eventually periodic. Either way the word is eventually
periodic, so Sub-lemma P makes the orbit eventually periodic --
contradiction. Hence (REC) fails infinitely often, and at each
failure b_m is odd: v_2(b_m) = 0 (= nu) infinitely often. Radii:
b_m != 0 with |b_m|_2 = 2^{-nu} infinitely often gives
R_2(G_c) = 1, and |b_m| >= 2^nu >= 1 infinitely often gives
R_infty(G_c) <= 1. **QED.**

*Remark (the dichotomy is sharp).* On an eventually periodic orbit
(REC) CAN hold: the window (1, 0, 0, 1) locks to even values on the
3x+1 C-norm 1-4-2 tail (word period 3), and (1, 0, 1) locks on the
T-norm tail (word period 2), while on aperiodic-looking 5x+1
streams every sampled window keeps returning to v_2 = nu, as Prop W
demands. The lock/recur dichotomy is Sub-lemma P read empirically;
the evidence harness certifies both sides.

## Proposition W' (canonical stream: full pinning)

**Same orbit hypotheses; let b_m = 2 a_{m+1} - a_m and
G = sum_m b_m z^m (the canonical stream). Then:**

**(i) b_m = 0 exactly at even steps, and at odd steps b_m is odd:
explicitly b_m = (2a - 1) a_m + 2k (sigma = 0) resp.
(a - 1) a_m + k (sigma = 1) there. Hence R_2(G) = 1.**

**(ii) For every odd prime p not dividing k: R_p(G) = 1. The
load-bearing mechanism is the exact GAP LAW: for consecutive odd
steps m < m' at gap g = m' - m,**

    min(v_p(b_m), v_p(b_{m'})) <= v_p(2^g - 1).              (GAP)

**(iii) G is a faithful rationality proxy:
z G(z) = (2 - z) F_n(z) - 2 a_0, so G is rational iff F_n is. In
fact EVERY nonzero window transform is a faithful proxy:
z^{w-1} G_c(z) = C(z) F_n(z) - D(z) with
C(z) = sum_i c_i z^{w-1-i} != 0 and D a polynomial, so G_c is
rational iff F_n is. For k = +-1 the canonical stream therefore
has EVERY radius pinned (R_p(G) = 1 for all p, R_infty(G) <= 1): a
faithful window transform closed at every place.**

*Proof.* (i) Even step: a_{m+1} = a_m/2 gives b_m = 0. Odd step:
substitute a_{m+1} = (a a_m + k)/2^sigma; the stated forms are
odd*odd + even resp. even*odd + odd, both odd. Odd steps recur
(Lemma R(a)), so b_m is odd infinitely often and R_2(G) = 1.

(ii) Fix p odd not dividing k, and suppose R_p(G) > 1: by (RAD)
there is eps > 0 with v_p(b_m) >= eps m for all large m (even steps
hold vacuously, v_p(0) = +infinity).

Case p | (2a - 1) (sigma = 0) resp. p | (a - 1) (sigma = 1): at odd
steps b_m == 2k resp. k (mod p), a unit -- so v_p(b_m) = 0 at every
odd step, and odd steps recur: contradiction. (These are the
"special primes": p = 5 for 3x+-1 and p = 3 for 5x+1 at sigma = 0;
none <= 13 at sigma = 1.)

Case p not dividing (2a - 1) resp. (a - 1): first the gap law.
Let m < m' be consecutive odd steps, g = m' - m,
s = min(v_p(b_m), v_p(b_{m'})); assume s >= 1 (else (GAP) is
trivial). From v_p(b_m) >= s: a_m == c* (mod p^s) with
c* = -2k (2a - 1)^{-1} resp. -k (a - 1)^{-1}, and likewise
a_{m'} == c*. The orbit relation between consecutive odd steps is
2^{g-1+sigma} a_{m'} = a a_m + k (one multiply step, then halvings;
the exponent counts total divisions by 2). Reducing mod p^s (2 is a
unit): c* (2^{g-1+sigma} - a) == k, and substituting c* gives, for
sigma = 0: -2k (2^{g-1} - a) == k (2a - 1), i.e.
-2^g + 2a == 2a - 1; for sigma = 1: -k (2^g - a) == k (a - 1), i.e.
-2^g + a == a - 1 -- in both cases 2^g == 1 (mod p^s), which is
(GAP).

Now let d = ord_p(2) and t = v_p(2^d - 1) >= 1 (finite). By
lifting-the-exponent (p odd, applied to 2^d == 1 mod p):
v_p(2^g - 1) = t + v_p(g) if d | g (p does not divide d, since
d | p - 1), and 0 otherwise; in every case
v_p(2^g - 1) <= t + log_p(g). The gap g is bounded linearly in m:
g - 1 + sigma = v_2(a a_m + k) <= log_2(a |a_m| + |k|) <=
m log_2(a + |k|) + O(1) by the growth bound of the Setting. So
along the infinitely many consecutive odd pairs with m large,

    eps m <= s <= v_p(2^g - 1) <= t + log_p(g) = O(log m),

a contradiction. Hence R_p(G) = 1.

(iii) sum_m 2 a_{m+1} z^m = (2/z)(F_n - a_0) and
sum_m a_m z^m = F_n give z G = (2 - z) F_n - 2 a_0; rationality
transfers both ways (z and 2 - z are nonzero). For a general
window: z^{w-1} G_c(z) = sum_i c_i z^{w-1-i} (F_n(z) - sum_{j<i}
a_j z^j), which collects to C(z) F_n(z) - D(z) with C != 0 and D a
polynomial of degree at most w - 2 (each term has degree
(w-1-i) + j <= w - 2 for j < i); a rational F_n makes G_c rational
and conversely G_c rational makes F_n = (z^{w-1} G_c + D)/C
rational. Radii for k = +-1: (i) and (ii) pin every prime;
R_infty(G) <= 1 by Prop W. **QED.**

*Remark (T-norm climbs).* At sigma = 1 consecutive odd steps can be
ADJACENT (g = 1, climbs); (GAP) then reads
min v_p <= v_p(2 - 1) = 0 -- the valuation is forced to zero on the
spot. The evidence harness checks the g = 1 bins along with all
larger gaps.

## Counterexample family C (radii-only criteria are false below 1)

**For every T >= 1 let f_T(m) = ceil(m/T) and let S be an infinite
set of positive integers that is not eventually periodic (e.g. the
squares). Then H_T(z) = sum_m (2^{f_T(m)} + 1_S(m)) z^m has integer
coefficients, R_infty(H_T) = 2^{-1/T} (arbitrarily close to 1),
R_p(H_T) = 1 for EVERY prime p, and H_T is irrational. Hence: for
every threshold r < 1 there is NO true criterion of the shape
"integer coefficients + R_infty >= r + all p-adic radii = 1 (or any
radii condition satisfied by some H_T, in particular any
threshold-type condition) => rational". A Polya-Carlson/Szego
analog below radius 1 must use more than adelic radius data; the
one-step ratio-set hypothesis ({1/2} u (3, 4] for 3x+1 C-norm) is
essential, not decorative.**

*Proof.* The coefficients h_m = 2^{f_T(m)} + 1_S(m) are integers;
h_m grows like 2^{m/T}, giving R_infty = 2^{-1/T}. S is infinite
and, not being eventually periodic, co-infinite. For m in S, h_m is
odd (f_T(m) >= 1 for m >= 1): v_2 = 0 infinitely often, so
R_2 = 1. For p odd and m not in S, h_m = 2^{f_T(m)} is a p-adic
unit: R_p = 1. Rationality: the sequence 2^{f_T(m)} satisfies
u_{m+T} = 2 u_m, so its series is rational; hence H_T is rational
iff sum_{m in S} z^m is rational. A rational series has C-finite
coefficients, and a C-finite sequence taking finitely many values
has deterministically evolving finite window states, hence is
eventually periodic (the same companion-determinism argument as
(REC) in Prop W) -- so S would be eventually periodic, a
contradiction. The squares are not eventually periodic: an infinite
eventually periodic subset of N has bounded gaps. **QED.**

*Remark (where the ratio set enters).* The H_T family has one-step
coefficient ratios accumulating at {1, 2} -- disjoint from the
orbit ratio data {1/2} u (a, a + 1] (C-norm, k = 1). The counterexample
does not touch ratio-restricted criteria; it proves such a
restriction is NECESSARY. The 3-versus-5 discriminant of any future
positive result must therefore live in the ratio-set / margin data
(3 < 2^2 < 5; density windows [log2/log6, 1/2] versus
[log2/log10, 1/2]) -- radii cannot see the difference between 3x+1
and 5x+1 (Lemma R pins both identically).

## Remark I (indicator series: an honest open dichotomy)

Let O be the value set of a divergent orbit and chi_O(z) = sum over v in O,
v >= 1, of z^v (0/1 coefficients; radius exactly 1 since O is infinite).
Polya-Carlson applies AT radius 1: chi_O is rational or has |z| = 1 as a natural
boundary. Rational here means the indicator of O is eventually periodic, which
(O infinite) implies that O contains a full arithmetic progression from some
point on (the converse fails).
So: **every divergent orbit either contains an entire arithmetic progression in
its value set, or its indicator series has the unit circle as a natural
boundary.** Neither branch is claimed resolvable here; the open branch and what
was tried live on the door
[[research/g2_divergence/gf/pinning_package_l180/doors/ap_dichotomy_indicator/_index|ap_dichotomy_indicator]].
Recorded because it is the one place Polya-Carlson genuinely applies to a
forward-orbit object at radius exactly 1 -- and it still yields no D2 leverage
as stated (chi_O forgets the orbit order entirely).
