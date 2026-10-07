---
name: theory/g1_tower/L380_theorem_nd/_proof
desc: |
  Proof of L380: the exact step identities and V-0 proved inline, the
  one consumed climb input stated exactly, LEMMA ND-A (repay
  crossing), LEMMA ND-B (the capped arrival premium) with the strong
  P_up certificate, the endpoint bracket, the exact-rational LP kill
  with both margin identities and the Dd <= 0 completion, the twin
  transport and corner pricing, and the E-7 twin-rigidity proof.
tags: []
sources: []
created: 2026-07-23T22:10:00Z
updated: 2026-10-07T20:13:54Z
---

# theory/g1_tower/L380_theorem_nd/_proof

[[theory/g1_tower/L380_theorem_nd/_index|..]]

***

## 0. Conventions and the exact step identities

Plus lane: T(x) = (3x+1)/2 at odd x, x/2 at even x; v(x) = v_2(x+1);
y = x + 1 = 2^v m, m odd; Phi_y(x) = y^24 2^{15 v(x)};
Lambda = log2 Phi_y = 24 log2 y + 15 v; Phi(x) = x^24 2^{15 v(x)}.
The pd/window/anchor convention and the stretch quantities O, E,
E_0, E_1, N_2, A_2, Dd are as in the claim statement. Throughout,
L3 = log2 3 and beta = 39 - 24 L3; certificate C1
(2^64 < 3^41 < 2^65) brackets L3 in (64/41, 65/41), hence beta in
(39/41, 63/41).

**Odd step (exact).** At odd x: y' = T(x) + 1 = (3x+3)/2 = (3/2) y,
so v' = v - 1 and Phi_y' 2^39 = Phi_y 3^24, i.e.
DLambda = -beta < 0. Two consequences used everywhere below:
each odd step drops v by exactly 1 (at v = 1 the successor is even);
and from an anchor of depth d the first d steps are odd, with
x_{s+d} even — the tower/cash-step fact, as on
[[theory/g1_tower/L377_u1_residual_collapse/_index|L377]].

**Even step (exact).** At even x (so v(x) = 0, y odd): the arrived
point x/2 has y'' = (y+1)/2 and arrival depth v' = v(x/2). Exact
identity: Phi_y' y^24 2^24 = Phi_y (y+1)^24 2^{15 v'}, i.e.
DLambda = 15 v' - 24 + eps with eps := 24 log2(1 + 1/y) > 0. The
+1's entire Archimedean footprint is this eps term — positive on
the plus lane, and the unique positive contribution to DLambda
besides the 15 v' depth purchase.

**V-0 (proved).** Over any stretch [s, q) between odd points:
each odd step drops v by exactly 1 (total -O); each even step
starts at v = 0 and lands at its arrival depth (total gain
= E_1 + A_2, since v' = 0 arrivals gain 0, v' = 1 arrivals gain 1,
deep arrivals gain their v' summing to A_2). Hence
v(x_q) = v(x_s) - O + E_1 + A_2, i.e. **O = E_1 + A_2 + Dd**. QED.

**Climb descent (proved; where x >= 13 enters).** For odd x >= 13:
T(x) = (3x+1)/2 <= (20/13) x, with equality iff x = 13 (clear
denominators: 13(3x+1) <= 40x iff x >= 13). Over an all-odd run of
t steps from x_s of depth >= t, values grow by at most (20/13) per
step while v drops by 1 per step, so
Phi(x_{s+t})/Phi(x_s) = (x_{s+t}/x_s)^24 2^{-15 t}
<= ((20/13)^24 2^{-15})^t < 1 by certificate C6:
**20^24 < 2^15 13^24** (exact integer; 24 log2(20/13) = 14.915...).
Strict Phi-descent along climbs at the >= 13 floor — the exceptions
{3, 7, 11} of the source frame are exactly the odd values below 13.

## 1. Certificates

C1: 2^64 < 3^41 < 2^65. C5: 14^24 < 8 * 13^24. C6:
20^24 < 2^15 13^24. C8: 2^281 < 15^72 (i.e.
24 log2(16/15) < 7/3). C7 (LEMMA ND-B's majorant, strong form):
P_up^72 < 2^35, with sharpness P_up^72 > 2^34, for the exact
rational P_up defined in sec 4. All are single bigint comparisons,
re-checked in `evidence/main.py`. The earlier record first froze
C7 as "P_up^72 < 2^105", which certifies only 35 bits per leg where
the assembly consumes 35/3; the repaired strong form is what the
proof requires, and the repair predates the source mint — recorded
here because the certificate line, not the mathematics, was the
defect.

## 2. The consumed climb input (the one external leg)

For an anchor s of a window with d := v(x_s) >= 2 and all orbit
points >= 13, define the beyond-climb discounted depth
C_s := sup over odd k >= s + d of (3 v(x_k) - 2 (k - s)), an
integer, with k* its first attainment.

**INPUT AW-CLIMB (consumed, not rebuilt).** C_s > 3 d - 5
(equivalently C_s >= 3 d - 4).

The upper companion C_s <= 3 d is definitional (the pd property at
s bounds every term by 3 v(x_s)). The lower bound is the wall
band's climb theorem, consumed exactly as stated and discharged by
[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]]
(tier 0 in the live ledger): THEOREM AW clause (ii) gives
3 d - 5 < C_p <= 3 d at a K-local anchor of depth d >= 2 with
x_p >= 13, and C_s is an attained sup of integers, so the strict
form is C_s >= 3 d - 4. `evidence/main.py` computes C_s and k* at
every harvested anchor pair with Dd >= 1 and checks the bound.

## 3. LEMMA ND-A (repay crossing)

Let s < q be anchors of one window with Dd >= 1 (so
d = v(x_s) >= 2). Then (a) q >= s + d + 1; (b) k* < q; (c)
x_{k*-1} is even, so k* is an arrival, of depth
d_1 := v(x_{k*}) >= ceil((5d - 2)/3) >= 3; (d) in the pair's
ledger N_2 >= 1 and
A_2 >= ceil((5 Dd + 3)/3) + 2 (N_2 - 1).

*Proof.* (a) If q were in the climb (s, s + d - 1], the climb
descent of sec 0 gives Phi(x_q) < Phi(x_s), contradicting the
suffix-min anchor property of s. So q >= s + d; x_{s+d} is even
(tower) while q is odd, so q >= s + d + 1.

(b) Suppose k* >= q. The pd property at q gives, for every odd
k >= q, 3 v(x_k) - 2(k - q) <= 3 v(x_q); applying it at k = k*
(when k* = q this is an equality of terms):
C_s = 3 v(x_{k*}) - 2(k* - s) <= 3 v(x_q) - 2(q - s). Hence with
AW-CLIMB and (a): 3 v(x_q) >= C_s + 2(q - s) >= (3d - 4) +
2(d + 1) = 5d - 2, so v(x_q) >= ceil((5d - 2)/3) > d for d >= 2 —
i.e. Dd < 0, contradiction. So k* < q.

(c) k* >= s + d + 1 (the index set is odd k >= s + d and x_{s+d}
is even). If x_{k*-1} were odd, the odd-step identity gives
v(x_{k*-1}) = d_1 + 1, and k* - 1 >= s + d is an odd index of
C_s's set with term 3(d_1 + 1) - 2(k* - 1 - s) = C_s + 5 > C_s —
contradicting the sup. So x_{k*-1} is even and the step into k* is
an even step: an arrival of depth d_1 inside [s, q). Its depth:
3 d_1 = C_s + 2(k* - s) >= (3d - 4) + 2(d + 1) = 5d - 2, so
d_1 >= ceil((5d - 2)/3), which is >= 3 at d >= 2.

(d) That arrival is deep, so N_2 >= 1 and it contributes
d_1 >= ceil((5d - 2)/3) to A_2; every other deep arrival
contributes >= 2. Finally v(x_q) >= 1 gives d >= Dd + 1, and
ceil((5(Dd + 1) - 2)/3) = ceil((5 Dd + 3)/3). QED.

## 4. LEMMA ND-B (the arrival premium is geometrically capped)

Over any stretch [s, q) with all points >= 13:
SUM eps < (35/3)(N_2 + 1) bits.

*Proof.* Split the even steps into legs: maximal runs of even steps
not separated by a deep arrival; there are at most N_2 + 1 legs.
Within a leg, consecutive even points decay geometrically:

- after a v' = 0 arrival (x/2 even), the next even point is x/2
  itself, and y' = (y + 1)/2 <= (4/5) y iff y >= 5/3 — always;
- after a v' = 1 arrival (x/2 odd of depth 1), the next step from
  x/2 is an odd step landing even, so the next even point is
  (3(x/2) + 1)/2, and y' = (3/4)(y + 1) <= (4/5) y iff y >= 15 —
  true since even points are >= 14 (all points >= 13);
- a deep arrival ends the leg.

So a leg's even-point values, listed in order y_1, ..., y_n,
satisfy y_i >= (5/4)^{n-i} y_n with y_n >= 15, hence
PROD_leg (1 + 1/y_i) <= PROD_{j >= 0} (1 + (4/5)^j / 15) =: P*.
Take P_up := (head of 61 exact factors) * 1/(1 - (4/5)^61 / 3),
a rational majorant of P* (Weierstrass: the tail's factor sum is
(4/5)^61 / 3 < 1). By C7, P_up^72 < 2^35, i.e.
24 log2 P_up < 35/3, so SUM_leg eps = 24 log2 PROD_leg <= 35/3 per
leg, strictly. QED.

*Remark (the 15 floor is conservative).* On a qualifying stretch
every even point's successor x/2 is itself an orbit point >= 13,
so even points in fact satisfy x >= 26, y >= 27; the proof consumes
only the definitional floor y >= 15 (even x >= 14 under the >= 13
filter), here and in R3's C8 bound below. The slack is deliberate —
the frozen certificates C7 and C8 are stated against the 15 floor,
and a bound proved from the weaker floor only widens what the cap
must cover.

## 5. The endpoint bracket

For anchors s < q of one window with x_s >= 13:
DLambda over [s, q) is > -3, i.e. 8 Phi_y(x_q) > Phi_y(x_s).

*Proof.* Phi < Phi_y everywhere (x^24 < (x+1)^24). q pd gives
Phi_y(x_q) > Phi(x_q); the suffix-min anchor property gives
Phi(x_q) >= Phi(x_s); the bridge C5 at x_s >= 13 gives
Phi(x_s) = Phi_y(x_s) (x_s/(x_s+1))^24 >= Phi_y(x_s) (13/14)^24
> Phi_y(x_s)/8. Chain the three. QED.

## 6. THEOREM ND: the exact-rational kill

Telescoping the sec-0 identities over [s, q) and applying the
bracket: SUM eps > (9 + beta) E_1 - (15 - beta) A_2 + 24 k +
beta Dd - 3, where k := E_0 + N_2. **(I)**

(Substitute E = E_0 + E_1 + N_2 and V-0's O = E_1 + A_2 + Dd into
DLambda = 15(E_1 + A_2) - 24 E + SUM eps - beta O > -3.)

**(R1) Consecutive pairs suffice.** All stretch quantities are
additive over concatenation at intermediate anchors, every
intermediate anchor of (s, q) is an anchor of the same window with
the same >= 13 floor, and strict inequalities sum. Assume s, q
consecutive below.

**(R3) k = 0 is impossible.** k = 0 means E_0 = N_2 = 0. If also
E_1 = 0 the stretch is all odd steps and the climb descent of sec 0
gives Phi(x_q) < Phi(x_s), contradicting suffix-min. If E_1 >= 1,
every arrival has depth exactly 1, so every odd point past the
anchor's climb has depth 1; q lies strictly past the climb
(suffix-min kills climb endpoints exactly as in the sec 0
descent), so v(x_q) = 1 and Dd = d - 1 >= 0. Each
even point has y >= 15, so each eps is at most 24 log2(16/15),
and by certificate C8 (2^281 < 15^72, i.e.
24 log2(16/15) < 7/3): SUM eps < (7/3) E_1. But (I) with k = 0,
A_2 = 0, Dd >= 0 gives SUM eps > (9 + beta) E_1 - 3 > 9 E_1 - 3,
and 9 E_1 - 3 >= (7/3) E_1 for every E_1 >= 1 (at E_1 = 1:
6 > 7/3). Contradiction — k = 0 pairs do not exist at all. QED.

**The violation.** Call the pair violating if 861 A_2 <= 285 O. By
V-0 this is exactly 576 A_2 <= 285 (E_1 + Dd). **(*)**

**Case Dd >= 1 (the main kill).** Apply to (I), in order:

- (i) (*) as A_2 <= (285/576)(E_1 + Dd) into the -(15 - beta) A_2
  term (its coefficient is negative; 15 - beta > 0):
  SUM eps > (9 + beta - r) E_1 + 24 k + (beta - r) Dd - 3, with
  r := (285/576)(15 - beta).
- (ii) (*) as E_1 >= (576/285) A_2 - Dd into the E_1 term — its
  coefficient 9 + beta - r = (1437 - 861 L3)/24 > 3 > 0 by C1:
  SUM eps > c_A A_2 - 9 Dd + 24 k - 3, with
  c_A := (576/285)(9 + beta - r) = (34488 - 20664 L3)/285 and the
  exact Dd-coefficient collapse -(9 + beta - r) + (beta - r) = -9.
- (iii) ND-A(d) as A_2 >= (5 Dd + 3)/3 + 2(N_2 - 1) into the
  positive c_A term:
  SUM eps > (5 c_A / 3 - 9) Dd + (2 c_A + 24) N_2 + 24 E_0
  - (c_A + 3).

By C1, c_A lies in (576/95, 744/95) exactly (the brackets clear to
integers: 20664/41 = 504, 861/41 = 21). Lower end on the positive
coefficients, upper end on the constant:

SUM eps > (21/19) Dd + (3432/95) N_2 + 24 E_0 - 1029/95. **(II)**

ND-B caps SUM eps < (35/3)(N_2 + 1). But for Dd >= 1, N_2 >= 1
(ND-A), E_0 >= 0:
(21/19) Dd + (3432/95) N_2 + 24 E_0 - 1029/95 - (35/3)(N_2 + 1)
>= 874/285 = **46/15 > 0**, the worst corner being
(Dd, N_2, E_0) = (1, 1, 0) since the N_2 slope is
3432/95 - 35/3 = 6971/285 > 0 and the Dd and E_0 slopes are
positive. Contradiction. At the source verifier's named regime
Dd >= 4 the margin is >= 1819/285 (~ 6.38 bits).

**Case Dd <= 0 (the completion — a repair recorded here).** The
source chain closed Dd <= 3 through the closed demand form of its
frame (an external input); the following removes that consumption.

- N_2 = 0, k >= 1: every arrival has v' <= 1, so (as in R3) every
  odd point past the anchor's climb has depth 1, and q lies past
  the climb, so v(x_q) = 1, hence
  Dd = d - 1 >= 0, i.e. Dd = 0 and d = 1. (I) with A_2 = 0:
  SUM eps > (9 + beta) E_1 + 24 k - 3 >= 21, against ND-B's cap
  35/3 with N_2 = 0. Contradiction — such pairs do not exist at
  all (this also yields Corollary ND-3 with R3).
- N_2 >= 1, violating, Dd <= 0: (*) gives
  576 A_2 <= 285 E_1 + 285 Dd <= 285 E_1, and A_2 >= 2 N_2 gives
  E_1 >= (1152/285) N_2. In (I)-after-(i), the Dd coefficient
  beta - r is negative (r > (95/192)(15 - 63/41) > 63/41 > beta by
  C1), so (beta - r) Dd >= 0, and with 9 + beta - r > 3, k >= N_2:
  SUM eps > 3 E_1 + 24 k - 3 >= (10296/285) N_2 - 3. Against
  ND-B's cap: (10296/285) N_2 - 3 - (35/3)(N_2 + 1)
  = (6971/285) N_2 - 44/3 >= 2791/285 > 0 at N_2 = 1, increasing.
  Contradiction.

With R1 and R3 this proves THEOREM ND at every qualifying pair. QED.

**Where each piece bites:** a violation forces a long E_1 payroll
on top of a mandatory deep repay (ND-A); every E_1 even step costs
the ledger ~3 bits net that only the +1's arrival premium can
refund; ND-B says the premium is worth < 35/3 bits per deep
arrival. The payroll cannot be met, with 46/15 bits to spare.

## 7. Corollaries and the twin lane

**ND-1.** 861 A_2 > 285 O is A_2/O > 95/287: at least 95/287 of all
odd steps between anchors are deep-funded in mass, at every pair.

**ND-2 (consumes the gated integer form as recorded).** Under
X-2': 2^{65 O} m_s^41 >= m_q^41 (the source frame's gated headroom
form, consumed as recorded and machine-checked at every harvested
pair), a mantissa-headroom rebuild of DH := log2 m_q - log2 m_s
bits across a pair costs O >= (41/65) DH odd steps, hence deep
mass A_2 > (95/287)(41/65) DH = (779/3731) DH ~ 0.2088 DH.

**ND-3.** Every plus anchor pair contains a deep arrival: R3 kills
k = 0, and the N_2 = 0, k >= 1 case is killed in sec 6.

**Twin lane (recorded scope; not the headline).** On
T_-(x) = (3x - 1)/2 with v = v_2(x - 1), the ledger transports with
eps_- := 24 log2(1 - 1/y_-) < 0: the twin corner needs no premium
supply. The twin naked rate 41 A_2 > 17 O holds per-pair for
**Dd <= 2 only**: the twin transport's demand-form arithmetic
(consumed as recorded; its taxes are lane-asymmetric) shows a
violating twin pair requires 8 (E_0 + N_2) <= 3 Dd, impossible for
Dd <= 2 with k >= 1, and k = 0 dies as in R3. The surviving corner
is priced, not killed: the analog of (I)-(II) leaves the sliver
(24/17)(65 - 41 L3) A_2 < 9 Dd + 3 - 24 k - |SUM eps_-|, whose
width is the C1 certificate slack 65 - 41 L3 ~ 0.0165. The scope is
sharp: the recorded witness x_0 = 25104713858611985 (with class
siblings x_0 + 2^57 and x_0 + 3 2^57) carries a qualifying
consecutive twin anchor pair (0, 25) with counters
(O, E_0, E_1, N_2, A_2) = (17, 0, 7, 1, 7) and Dd = 3, violating
the naked rate (41 A_2 = 287 <= 289 = 17 O) exactly inside the
surviving corner (8 (E_0 + N_2) = 8 <= 9 = 3 Dd) — walked end to
end in `evidence/main.py` — see
[doors/twin_dd3_corner](../../../research/g1_tower/theorem_nd_l380/doors/twin_dd3_corner/_index.md) — and a
sign-blind closure of the corner would sharpen past the 17-cycle's
margin, which is impossible. The +1 enters the plus proof precisely
as eps positivity; the sign flip is the exact boundary of what
survives.

## 8. Twin all-tight rigidity (E-7: one integer line)

An all-tight deep-top cycle is a cycle of the anchor hop map in
which every hop is tight (hop parameter v = 1 in the unified hop
identity m' 2^{d' + v} = 3^d m + sigma (2^v - 1) of
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]], sign
sigma = +1 plus lane, -1 twin) and every anchor is deep
(d_i >= 2). A tight hop reads m_{i+1} 2^{d_{i+1} + 1} =
3^{d_i} m_i + sigma.

**Plus case: no all-tight deep-top cycle.** For d >= 2 and m >= 1:
3^d m + 1 > 2^{d+1} m (since 3^d > 2^{d+1} at d >= 2: 9 > 8 and the
ratio grows). Multiply the W hop identities around a cycle: the
left side is PROD 2^{d_{i+1} + 1} m_{i+1} and the right side is
PROD (3^{d_i} m_i + 1) > PROD 3^{d_i} m_i >= PROD 2^{d_i + 1} m_i.
By cycle closure the two products of 2^{d+1} m factors are equal —
strict inequality against equality. QED.

**Twin case: the 5-cycle is unique.** The hop reads
m_{i+1} 2^{d_{i+1} + 1} = 3^{d_i} m_i - 1, and for d >= 2, m >= 1
odd: 3^d m - 1 >= 2^{d+1} m, i.e. (3^d - 2^{d+1}) m >= 1, with
equality iff (d, m) = (2, 1) (at d = 2: 9 - 8 = 1 forces m = 1; at
d >= 3 the gap 3^d - 2^{d+1} >= 11 makes the product >= 11).
Around a cycle: PROD (3^{d_i} m_i - 1) = PROD 2^{d_{i+1} + 1}
m_{i+1} = PROD 2^{d_i + 1} m_i (closure), so every factor
inequality 3^{d_i} m_i - 1 >= 2^{d_i + 1} m_i must be an equality —
every cell is (2, 1), which is the twin 5-cycle through x = 5
(y = x - 1 = 4 = 2^2 * 1). Display form (the E-7 line): per tight
hop 2^{g_sigma} = (3^d m + sigma)/(2^{d+1} m) with g_sigma the hop
gap; no transcendental brackets anywhere. QED.

**Riders (recorded, machine-checked).** The break-inclusive twin
cycle census to V <= 600 finds exactly the 5-cycle and the
17-cycle; the 17-cycle has 7 odd and 4 even steps,
N = 11 = floor(7 L3) — it saturates the Diophantine floor and has a
break, so it does not contradict all-tight uniqueness. The
hypothesis-free twin spike law prices any twin deep-top return off
the 5-cycle at > (D/2) log2(13/12) bits.
