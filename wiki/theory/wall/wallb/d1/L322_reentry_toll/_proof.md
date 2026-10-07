---
name: theory/wall/wallb/d1/L322_reentry_toll/_proof
desc: |
  Proof of L322 (the re-entry toll and the second germ): TL0 by
  the anchor pair (-28 maps to -10 along the tight word); TL1 by
  word rotations + core rigidity (rotations preserve totals, keep
  the constant positive, so every composite core is negative);
  TL2 by prefix rigidity at the periodic word plus the floor
  identity; TL3 by the exact affine bracket and integer power
  certificates; SG by the difference-6 exclusion and the forced
  -7 congruence at offset 2.
tags: []
sources: []
created: 2026-07-24T03:05:00Z
updated: 2026-10-07T20:39:03Z
---

# theory/wall/wallb/d1/L322_reentry_toll/_proof

[[theory/wall/wallb/d1/L322_reentry_toll/_index|..]]

***

Throughout, u(O) = 0 || W*(O) is the N-step tight map word (odd O,
N = (3O+3)/2), and following a word u acts affinely,
x -> (3^k x + c_u)/2^b with k = ones(u), b = len(u) (L261's Theorem
B). The core of u is c_u / (2^b - 3^k), the 2-adic realizer of
u^inf; L260's T1 rigidity says an integral orbit whose letters
eventually read u^inf has its tail point EQUAL to the core, and
L261's prefix rigidity says a point reading the first D letters of
u^inf is congruent to the core mod 2^D.

## TL0: the closed form

Follow u(O) from -28. The first two letters are 0, 0: two halvings,
-28 -> -14 -> -7. The remaining letters are 1 (011)^((O-1)/2): from
-7 the odd step gives T(-7) = (3(-7)+1)/2 = -10, and each (011)
block walks -10 -> -5 -> -7 -> -10 (one halving, two odd steps) --
the minus cycle. After the (O-1)/2 blocks the point is back at -10,
and the letter count is 2 + 1 + 3(O-1)/2 = N exactly. So the N-step
affine image of -28 under u(O) is -10:

3^O (-28) + c_u = 2^N (-10), i.e. c_u = 28 * 3^O - 10 * 2^N.

(The word u(O) has O odd letters, so k = O and b = N.) At (17, 27)
this is 28 * 3^17 - 10 * 2^27 = 2273747284, L307's BR-K constant.
The evidence checks the closed form against the affine constant at
every odd O in 3..29 and the anchor image exactly.

## TL1: the periodic-schedule kill

Let U be any nonempty finite concatenation of realized-corridor map
words and suppose a positive integral T-orbit eventually reads
U^inf. From some offset on, the orbit's letters are exactly the
periodic sequence U^inf entered at some phase, i.e. some tail of
the orbit reads (U')^inf where U' is a ROTATION of U. The rotation
step is what makes the argument close: U' need not itself be a
concatenation of corridor words, but the two facts the kill needs
are rotation-invariant.

First, supercriticality of the totals. Each factor word w of U has
a realized cell (O_w, N_w), and every realized cell is
supercritical -- L307's BR-C on the tight branch (odd O >= 19), and
the census-cell compares at (24, 38), (26, 41), (28, 44). Letter
totals add under concatenation and are preserved by rotation, so
with (O_U, N_U) the totals of U' (= those of U), multiplying the
per-cell compares gives 3^(O_U) > 2^(N_U).

Second, positivity of the constant. c_(U') is a sum of one positive
term per 1-letter of U' (the affine display), and U' contains odd
letters (every corridor word does), so c_(U') > 0.

Hence the core of U' is c_(U') / (2^(N_U) - 3^(O_U)) < 0. By T1
rigidity the orbit's tail point equals this core -- a negative
rational -- impossible for a positive integral orbit. So no such
orbit exists, for any U and any phase: corridor residency is
inherently intermittent.

The machine data sharpen the single-word case: all 48 realized
words' cores are not only negative but non-integral (denominator
table pinned at (19, 30) and (28, 44)), and the killed subcritical
(17, 27) word's core is POSITIVE (in (447, 448)) -- the sign in
this argument is genuinely criticality, not an artifact.

## TL2: the consecutive re-entry toll

Fix a supercritical tight cell (O, N), odd O >= 19, and write the
core of u(O) as -a/b in lowest terms, a, b > 0, b odd (negativity
is TL1's sign law; oddness because 2^N - 3^O is odd). Suppose a
positive integral orbit realizes m >= 1 consecutive tight-(O, N)
segments from x_0. L298's WD1 forces each segment's interior word,
so the orbit reads the letters (u(O))^m || 0 from x_0 -- and these
are exactly the first mN + 1 letters of u(O)^inf (the trailing 0 is
u(O)'s own first letter). Prefix rigidity then pins

x_0 == -a b^(-1) mod 2^(mN+1).

Multiply by b (odd, hence invertible): b x_0 + a == 0 mod
2^(mN+1). Since x_0 > 0 and a > 0, the integer b x_0 + a is
positive, so b x_0 + a >= 2^(mN+1), i.e.

x_0 >= r_m, where b r_m + a = k 2^(mN+1) for some integer k >= 1,
and in particular x_0 >= (2^(mN+1) - a)/b.

Consistency at m = 1: the depth-(N+1) residue of the core is
2^(N+1) - 28 (BR0's entry price) -- checked at every tight O in
19..29.

The floor's growth per re-entry is an algebraic identity: for
a > 0,

2^((m+1)N+1) - a > 2^N (2^(mN+1) - a) <=> a (2^N - 1) > 0,

so each extra consecutive re-entry multiplies the floor
(2^(mN+1) - a)/b by MORE than 2^N. This is derived, not
machine-checked -- an identity cannot fail. The falsifiable form of
"the corridor cannot self-fund its re-entry ladder" is pointwise:
ride m segments from the minimal member r_m and compare the end
value against the next rung's entry floor,

b A^m(r_m) < 2^((m+1)N+1) - a,

checked exactly at m = 1..3 for (19, 30). The budget form is the
floor read as information: m consecutive segments from x_0 force
2^(mN+1) <= b x_0 + a, i.e. mN + 1 <= log2(b x_0 + a) -- consecutive
same-cell residency is capped by the start point's own bit budget.

The worked (19, 30) instance has c_u = 28 * 3^19 - 10 * 2^30 =
21805902836 and 2^30 - 3^19 = -88519643 with gcd(21805902836,
88519643) = 1, so a = 21805902836, b = 88519643. The rungs r_1 =
2^31 - 28, r_2 = 1352969444040638436, r_3 ~ 2^91, r_4 ~ 2^121 are
pinned as exact integers in evidence; r_2's 61 letters are verified
letter for letter against (u(19))^2 || 0, with both entry points in
-28 mod 2^31.

## TL3: price vs growth

On a tight entry the affine display gives 2^N x_N = 3^O x_0 + c_u
exactly, and TL0 brackets the constant: 0 < c_u = 28 * 3^O -
10 * 2^N <= 28 * 3^O (positivity is supercriticality of the
realized cells at O >= 19 -- 10 * 2^N < 10 * 3^O < 28 * 3^O needs
only 2^N < 3^O). Dividing, 1 < 2^N x_N / (3^O x_0) <= 1 +
28/x_0 <= 1 + 28/(2^(N+1) - 28) on the BR0 floor; at N = 30 the
relative excess is below 2^-25 by the integer compare 28 * 2^25 <
2^31 - 28. So a tight segment multiplies value by 3^O / 2^N up to
that excess: the per-segment log-gain is O log2(3) - N. It is below
ONE bit at every realized tight cell (3^O < 2^(N+1), odd
O = 19..29, exact), and at the floor cell (19, 30) it lies in
(1/9, 1/8) bits: 19 log2(3) - 30 > 1/9 <=> 3^171 > 2^271 and
19 log2(3) - 30 < 1/8 <=> 3^152 < 2^241, both pure integer power
compares. The ledger: one extra consecutive re-entry deepens the
toll floor by more than 2^N -- at the floor cell, 30 bits -- while
the segment pays back less than 1/8 bit: a toll-vs-payback deficit
of at least 30 * 8 = 240.

## SG: the second germ

(a) Shift exclusion. (x + 7) - (x + 1) = 6 and v_2(6) = 1. If both
v_2(x+1) >= 2 and v_2(x+7) >= 2 then 4 divides their difference 6,
false. So min(v_2(x+1), v_2(x+7)) <= 1 for every x.

(b) Tight entries are germ(-1)-invisible. BR0 pins x_0 == -28 mod
2^(N+1). The word starts 0, 0, so x_0 and x_1 = x_0/2 are even
(their +1 reads are 0), and x_2 = x_0/4 is odd with x_2 == -7 mod
2^(N-1). Hence v_2(x_2 + 7) >= N - 1 >= 29 on the realized ladder,
while x_2 == 1 mod 4 (since -7 == 1 mod 4 and N - 1 >= 2) gives
x_2 + 1 == 2 mod 4, so v_2(x_2 + 1) = 1 EXACTLY -- the exclusion in
action: a maximally deep +7 read forces the shallowest possible +1
read. In germ(-1) coordinates a corridor entry therefore reads
(0, 0, 1, ...): indistinguishable from a generic odd arrival. The
datum that does see the corridor is v_2(x + 7) -- the minus cycle's
odd core (-7 is the odd point of {-5, -7, -10}, BR0's anchor) read
as a shift valuation. Under L260's T2 transport the map's sign and
the shift's sign flip together (+7 on the 3n+1 side is -7 on the
3n-1 side), so v_2(x + 7) is SIGN-VARIANT: an instrument that
prices the corridor is, by that fact, reading the sign of the
affine constant at its shift set.

(c) Census entries anchor at their own rational cores: for each of
the 48 realized words, the committed lift (minimal class member)
equals the core's 2-adic residue at depth N + 1 -- prefix rigidity
and the enumerator agree word by word (machine).

## The S5 data legs (registration, not theory)

D3_7(x) = max_k (3 v_2(T^k(x) + 7) - 2k), computed horizon-capped
(cap 700, stated loud; the uncapped max's finiteness is NOT
claimed). The recursion identity D3_7(x) = max(3 v_2(x+7),
D3_7(Tx) - 2) is the definition split at k = 0. On the anchor
family x_0 = 2^t (2w+1) - 1, the climb points satisfy x_j == -1
mod 2^(t-j) (induction: x == -1 mod 2^s with s >= 2 is odd and
T(x) = (3x+1)/2 == -1 mod 2^(s-1)), so for t >= 3 and j <= t/2
(then t - j >= 2) the +1 read is >= 2 and the exclusion pins
v_2(x_j + 7) = 1: the in-window contributions to D3_7(x_0) are
3 - 2j, maximized at 3 (j = 0), giving the window response formula
D3_7(x_0) = max(3, D3_7(x_K) - 2K). On the even-approach family
(x_0 = 2^K x_K) the window points are even, their +7 reads are 0,
and the formula degrades to
D3_7(x_0) = max(0, D3_7(x_K) - 2K). On the jump family (K - 1
evens, then one odd pre-image z of the deep-even landing point) the
identity keeps z's own term:

D3_7(x_0) = max(0, 3 v_2(z+7) - 2(K-1), D3_7(x_K) - 2K),

and z's +7 read is UNPINNED -- z is not germ(-1)-deep, so the
exclusion says nothing about it. The observed spectrum on the
evidence grid is {2}: the second germ surfaces exactly at jump
pre-images, which is the registration's sharpest datum and the
reason the identity is stated in its honest three-term form.
