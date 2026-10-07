---
name: theory/wall/wallb/connector/L323_s5_bar_verdict/_proof
desc: |
  Proofs of L323's components: the D3_7 recursion and window pins
  by two lines of 2-adic arithmetic, the certified evaluator V1 by
  a decaying-ceiling argument on 3^19 < 2^31, the exhaustion read
  TQ7a by one factorization, the deep face by engineering the
  exhaustion term past the response cap, the class-exit pair by
  the mod-2^t pinning of every fixed form, the jump pins JP by one
  more factorization, and absorption AB by the exact identity
  13/8 - 5/136 = 27/17 with 3^17 < 2^27.
tags: []
sources: []
created: 2026-07-23T23:50:00Z
updated: 2026-10-07T20:42:36Z
---

# theory/wall/wallb/connector/L323_s5_bar_verdict/_proof

[[theory/wall/wallb/connector/L323_s5_bar_verdict/_index|..]]

***

Notation as on the claim page: T(x) = (3x + 1)/2 at odd x, x/2 at
even x; D3_s(x) = max_{k >= 0} (3 v_2(T^k(x) + s) - 2k); L3 = log2 3;
the anchor family x_0 = 2^t m - 1, m = 2w + 1 odd, parity word 1^K,
t >= K + 8, so x_j = 2^{t-j} 3^j m - 1 for j <= t.

## Preliminaries: the recursion and the window pins

**The one-step recursion.** Splitting the defining max of D3_s at
k = 0 gives, at every x,

D3_s(x) = max(3 v_2(x + s), D3_s(T x) - 2).

Iterating K times along any window unrolls it to
D3_s(x_0) = max over j < K of (3 v_2(x_j + s) - 2j) joined with
D3_s(x_K) - 2K. The consequence used throughout: D3_s never rises
faster than 2 per step (D3_s(x_K) <= D3_s(x_0) + 2K), so
unconditionally Delta D3_7 <= 2K. No lower bound of this kind holds
in general — a deep read at x_0 makes D3_s(x_0) exceed D3_s(x_K) by
any amount — so on the anchor family the lower bound
Delta D3_7 >= 0 comes from the response formula below.

**Window pins.** On the anchor family, for 0 <= j <= t - 2,

x_j + 7 = 2^{t-j} 3^j m + 6 = 2 (2^{t-j-1} 3^j m + 3),

and the inner factor is even + odd = odd (t - j - 1 >= 1), so
v_2(x_j + 7) = 1 exactly. (This instantiates the elementary shift
exclusion min(v_2(x + 1), v_2(x + 7)) <= 1: their difference is 6,
so 4 cannot divide both.) With the pins, unrolling the recursion
over the K-window (K <= t - 8, so every window slot is pinned)
gives

D3_7(x_0) = max(3, D3_7(x_K) - 2K),

and since v_2(x_K + 7) = 1 forces D3_7(x_K) >= 3,

Delta D3_7 = D3_7(x_K) - D3_7(x_0) = min(D3_7(x_K) - 3, 2K),

always in [0, 2K] on this family. The response formula is proved,
not imported.

## Lemma V1 (the certified shift-7 evaluator)

Every term of D3_7 at index k is at most the ceiling
3 log2(T^k(x) + 7) - 2k, and the ceiling strictly decreases along
the orbit:

- even step, y -> y/2: y/2 + 7 = (y + 14)/2 <= y + 7 for y >= 0
  (the difference is y/2 >= 0), and the -2k term drops by 2, so
  the ceiling drops by at least 2;
- odd step, y -> (3y + 1)/2: (3y + 1)/2 + 7 = (3y + 15)/2 =
  3 (y + 5)/2 <= 3 (y + 7)/2, so the log term grows by at most
  3 (L3 - 1) while the -2k term drops by 2: net decay at least
  2 - 3 (L3 - 1) = 5 - 3 L3 > 2/19, the certificate 3^19 < 2^31.

So once the running best b at step k dominates the ceiling —
decided by the exact integer comparison
2^(b + 2k) >= (current + 7)^3 — no later term can win and b is the
true sup. Because the ceiling decays by at least 2/19 per step
unconditionally, the rule fires within a certificate-forced number
of steps depending only on the starting bit length: termination
uses no Collatz input, and every D3_7 value on this page is an
exact sup, not a horizon artifact.

The exponent 3 in the stopping comparison is load-bearing: the
analogous rule with exponent 2 (ceiling 2 log2(y + 7)) stops too
early and returns 6 instead of the true sup 7 at x = 133 — an
executed falsifier in evidence, not a hypothetical.

## Lemma TQ7a (the exhaustion read)

The climb-exhaustion point is x_{t-1} = 2 * 3^{t-1} m - 1, the one
window slot with v_2(x + 1) = 1 — the only slot where the shift
exclusion leaves a deep +7 read possible. There, for t >= 2,

x_{t-1} + 7 = 2 (3^{t-1} m + 3) = 6 (3^{t-2} m + 1),

so v_2(x_{t-1} + 7) = 1 + v_2(3^{t-2} m + 1). The inner depth
v_2(3^{t-2} m + 1) is m-dependent and unbounded over w at fixed t:
prescribing m == -3^{-(t-2)} mod 2^N (an odd unit residue class)
forces it >= N for any N. The closed form is shift-7-specific — at
shift 5 the same factorization fails (x_{t-1} + 5 =
2 (3^{t-1} m + 2), whose inner factor is always odd, so the read
is pinned at 1), and the +1-perturbed form fails — both executed
controls.

## Theorem TQ7 (the two faces and the class exit)

**(a) The deep face.** Fix (K, t) with t >= K + 8, put
v_ex = ceil((2t - 2)/3), and let m be any member of the odd unit
residue class m == -3^{-(t-2)} mod 2^{v_ex}. By TQ7a the
exhaustion read is v_act = 1 + v_2(3^{t-2} m + 1) >= 1 + v_ex.
Inside D3_7(x_K), the exhaustion slot sits at index t - 1 - K, and
its term is

3 v_act - 2 (t - 1 - K) >= 3 (v_ex + 1) - 2 (t - 1 - K)
>= (2t - 2) + 3 - 2t + 2 + 2K = 2K + 3,

using 3 v_ex >= 2t - 2. A max only grows with its terms, so
D3_7(x_K) >= 2K + 3 with no control on any other slot — no tail
hypothesis enters. By the response formula,
Delta D3_7 = min(D3_7(x_K) - 3, 2K) = 2K exactly. Saturation is
unconditional on the class, which has 2-adic measure 2^{-v_ex}
(2^{1-v_ex} among odd m) per (t, K): membership is constructive,
and nothing here claims orbits meet it.

**(b) The generic face.** For m outside engineered classes the
exhaustion read is shallow and every certified sup on the
committed grids comes out D3_7(x_K) = 3 — the k = 0 window term —
so the response is 0 exactly. This face is a machine statement:
V1 upgrades each grid value to a true sup, and the evidence
replays the full committed anchor grid (30 members, K = t//2, to
~2^283), the deep grid (K in {2, 4, 8}, t to 600, members to
~2^600), and a same-(t, K) contrast at (120, 4) where the generic
member responds 0 while the engineered class member responds 2K.
No claim is made beyond the evaluated members; the dichotomy's
content is that both faces are realized at the same (t, K), which
(a) plus any one generic member already delivers.

**(c) The class-exit pair.** Take (K, t) = (4, 300),
v_ex = ceil(598/3) = 200. The generic member is m_q = 3; the deep
member m_l is the least lift m + j 2^{v_ex} (j >= 0) of the
engineered residue whose shift-1 response is also tail-quiet
(Delta D3 = -3K); the scan realizes j = 0. The pair then
satisfies, all computed exact:

1. On both members x_0 == -1 mod 2^t and x_K == -1 mod 2^{t-K}
   (x_K + 1 = 2^{t-K} 3^K m). Hence for every fixed linear
   nu_2-form c x + a and both window endpoints,
   c x + a == a - c mod 2^{t-K}: whenever v_2(a - c) < t - K the
   read v_2(c x + a) equals v_2(a - c) on both members — pinned by
   the coefficients alone — and in the degenerate direction a = c
   the read is v_2(c) + v_2(x + 1), which matches slot-for-slot
   since both members share the window word 1^K at the same t. A
   form with a != c and v_2(a - c) >= t - K is not pinned and can
   separate the pair: at x_K, x + 1 + 2^296 = 2^296 (81 m + 1)
   reads 2 + 296 = 298 on m_q (81 * 3 + 1 = 4 * 61) and
   3 + 296 = 299 on m_l (81 m_l + 1 == 1 - 3^{-294} mod 2^200, and
   v_2(3^294 - 1) = 3). Every probed fixed atom — including the
   pointwise +7 read, pinned = 1 on both — agrees across the pair
   at both endpoints.
2. The shift-1 responses agree: Delta D3 = -3K on both (both
   tail-quiet; the first germ's arithmetic is face-blind).
3. The +7 responses split: 0 on m_q (face (b), certified sup)
   versus 2K on m_l (face (a), theorem).

Suppose some instrument of the kill's shape — increments an affine
functional of reads over a fixed finite atom set U whose forms
all have a = c or v_2(a - c) < t - K = 296, with coefficients
(alpha, beta, gamma) fixed per (K, m, U) template — reproduced s5's
increments on the family. All its inputs agree on the pair (item
1), so its output would agree; but s5's increments differ by
2K beta_7 != 0 (items 2 and 3). So no such U and no coefficient
family realizes s5's increment vector: increment-vector constancy
over such U fails on the anchor family itself. This is the escape
from the standing kill (bare row L167): the kill's constancy
hypothesis and its linear-realization hypothesis both fail for
s5's class on such U. The split lives in the order atom D3_7 — a
max over the future — and in no fixed linear form item 1 pins.

## Lemma JP (the jump pins)

**(a) The pre-image pin.** The JUMP_X family enters its deep even
target 2^t w~ through the one odd pre-image
z = (2^{t+1} w~ - 1)/3 (w~ chosen so z is integral and odd;
T(z) = (3z + 1)/2 = 2^t w~). Then

z + 7 = (2^{t+1} w~ - 1 + 21)/3 = (2^{t+1} w~ + 20)/3
      = 4 (2^{t-1} w~ + 5)/3,

and for t >= 2 the inner factor 2^{t-1} w~ + 5 is even + odd =
odd. Dividing by the odd 3 leaves v_2 unchanged, so
v_2(z + 7) = 2 identically — a symbolic pin for every realizable
(t, w~), closing what a member sweep alone could only observe. The
once-drafted pin v_2(z + 7) = 1 fails on every member (the
realized spectrum is {2}); the shift-5 read pins differently
(z + 5 = 2 (2^t w~ + 7)/3, odd inner factor, so v_2(z + 5) = 1):
the pin is shift-specific arithmetic, not an artifact.

**(b) Window identities.** Even points read v_2(x + 7) = 0
(x + 7 odd). On JUMP_X (K - 1 even steps, then the odd z, then the
target), unrolling the recursion with reads 0 at the evens and 2
at z gives D3_7(x_0) = max(0, 3*2 - 2(K - 1), D3_7(x_K) - 2K) =
max(0, 8 - 2K, D3_7(x_K) - 2K). On JUMP_X1 (all-even approach) the
same unroll with all reads 0 gives
D3_7(x_0) = max(0, D3_7(x_K) - 2K). Both verified exact on
certified sups in evidence.

Jump-side +7 reads are pinned constants in every direction; the
non-constancy realized by TQ7 lives on the climb family — exactly
where the kill's binding face is.

## Lemma AB (the absorption window)

Over the anchor K-window the first germ's response is
Delta R_A1 = Delta log2 x + (5/24) Delta D3. On the realized faces
Delta D3 = -3K (tail-quiet both, TQ7(c) item 2), and each climb
step maps x -> (3x + 1)/2 > (3/2) x, so
Delta log2 x = K (L3 - 1) + eps with a per-member correction
eps > 0 that the end-to-end integer checks price exactly; the
committed first-germ response on the family is
K (L3 - 13/8) + eps < 0 (certificate 3^8 < 2^13, i.e. L3 < 13/8,
with eps absorbed member-by-member at exponent 816 below). s5 adds
beta_7 Delta D3_7 with Delta D3_7 in {0, 2K} on the two faces:

- generic face: response = the first germ's committed negative —
  beta_7 * 0 adds nothing;
- deep face, 0 < beta_7 <= 5/272: response
  <= K (L3 - 13/8) + eps + 2K (5/272)
  = K (L3 - 13/8 + 5/136) + eps = K (L3 - 27/17) + eps,
  by the exact identity 13/8 - 5/136 = 221/136 - 5/136 = 216/136 =
  27/17; and L3 < 27/17 is the certificate 3^17 < 2^27.

beta_7 <= 0 absorbs trivially on both faces. The end-to-end signs
at beta_7 = 5/272 are certified per member by one integer power
comparison at the common denominator 816 = lcm(24, 272): with
g = 170 Delta D3 + 15 Delta D3_7 (the exact
integer weights (5/24) * 816 = 170 and (5/272) * 816 = 15), the
response is negative iff x_K^816 * 2^g < x_0^816 (shifted to the
positive side when g < 0). Evidence runs this on a deep member and
a generic member at (t, K) = (60, 4), double-routed through an
independent exact-rational evaluation, both faces negative.

The window boundary is load-bearing: at beta_7 = 1/2 the deep face
needs K (L3 - 13/8) + K < 0, i.e. L3 < 5/8, and 3^8 > 2^5 refutes
that — the control fails exactly as the window says it must.

## The kill-only budget

On every anchor-climb window the +7 reads are pinned = 1
(preliminaries) and |Delta D3_7| <= 2K (the response formula's
range [0, 2K]; on any window the recursion bounds it above by 2K),
so at beta_7 = 5/272 the s5 window ledger differs from R_A1's by at
most (5/272) * 2K = (5/136) K. The corridor lane's excursion-terrain
kill-only gate compares per-window ledgers against a slack that
dwarfs (5/136) K, and s5 states no cap clause over past marks —
the same structural reason the first germ passed. The gate does
not fire; being kill-only, it admits nothing either.

## Assembly: why this is a verdict and what stays open

The lane's bar asks three things of a candidate instrument. First,
symbolic control: responses on the realized admission families
computed in closed form where pins allow (the response formula,
TQ7a, JP) and as certified-exact values elsewhere (V1 on grids to
~2^600). Second, a realized escape with absorbed gain: the
class-exit pair defeats every fixed-finite-U representation whose
forms item 1 of TQ7(c) pins at one stroke, while Lemma AB certifies
that the escaping coordinate's climb gain +K (L3 - 1) is absorbed
on both faces throughout 0 < beta_7 <= 5/272. Third, honesty about
what is not delivered: no certificate is emitted, no descent or
delta-validity claim is made, and the kill-only gate is reported as
not-fired rather than as support. All three are met above; the row
is an admission, and everything an admission does not settle —
descent theory on s5, validity, the connector re-acquisition
program — is the open content recorded on the doors.
