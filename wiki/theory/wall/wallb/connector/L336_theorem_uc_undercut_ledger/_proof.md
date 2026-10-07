---
name: theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_proof
title: Proof of L336 (THEOREM UC, the undercut ledger)
desc: |
  Proof of L336 (THEOREM UC): the two exact step identities of the
  y-form instrument and their eps brackets; the trichotomy cap by
  suffix-minimality; the funding law by telescoping the ledger
  against the y/x bridge; the hop budget from DL-4 + AW(ii) + the
  bridge; the post-repay wash; the speed limit by the m-telescope
  chained with DL-5; the realized 61-member cascade construction
  with the reconciliation of the two cascade counts.
tags: []
sources: []
created: 2026-07-23T23:27:45Z
updated: 2026-10-07T19:53:23Z
---

# Proof of L336 (THEOREM UC, the undercut ledger)

***

Conventions, the window/anchor calculus, and the certificate
inventory are those of the claim statement; the setting is that of
[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]]
(THEOREM AW) and
[[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_index|L334]]
(THEOREM DL), whose clauses are consumed as stated. Throughout,
y = x + 1 = 2^v m with m odd, Phi_y(x) = y^24 2^{15 v} =
m^24 2^{39 v}, and Lambda = log2 Phi_y = 24 H + 39 v is display
shorthand for exact integer power compares.

## The certificates

UCc1 is the single pin: 2^64 < 3^41 < 2^65 as exact integers, i.e.
L3 = log2 3 lies in (64/41, 65/41). The burn bracket reduces to it at
both ends: 39 - 24 L3 > 39/41 is equivalent to 24 * 41 L3 <
39 * 41 - 39 = 1560 = 24 * 65, i.e. L3 < 65/41; and 39 - 24 L3 <
63/41 is equivalent to 24 * 41 L3 > 39 * 41 - 63 = 1536 = 24 * 64,
i.e. L3 > 64/41. UCc3 (3^24 > 2^38) gives (4/3)^24 = 2^48 / 3^24 <
2^10, so eps(y) := 24 log2(1 + 1/y) < 10 for y >= 3 by monotonicity.
UCc4 (14^24 < 13^24 2^3) gives (1 + 1/13)^24 < 8, hence both the
3-bit y/x bridge 0 < Lambda - log2 Phi = 24 log2((x + 1)/x) < 3 at
every pd point x >= 13 (using Phi = Phi_v = x^24 2^{15 v} at pd
points, whence Phi < Phi_y there since x < x + 1; at non-pd points
D3 >= 3v + 1 reverses the compare — see the claim's bridge-repair
paragraph) and eps(y) < 3 for y >= 14 (since 1 + 1/y <= 15/14 <
14/13).
UCc7 is UCc1 cubed (123 = 3 * 41): 3^123 < 2^195 gives 123 L3 < 195,
and 3^123 > 2^192 gives 123 (L3 - 1) > 192 - 123 = 69.

## Lemma UC-1: the exact step ledger

**(a) Odd step.** For odd x, T(x) + 1 = (3x + 1)/2 + 1 =
3(x + 1)/2 = 3y/2. Since v >= 1 at odd x, y = 2^v m gives
T(x) + 1 = 2^{v-1} (3m): the mantissa multiplies by exactly 3 and
the depth drops by exactly 1 (3m is odd). Hence
Phi_y(T x) = (3m)^24 2^{39(v-1)}, and multiplying by 2^39 gives
Phi_y(T x) 2^39 = 3^24 m^24 2^{39 v} = Phi_y(x) 3^24 — an identity.
In Lambda terms: Delta Lambda = 24 log2 3 - 39 = -(39 - 24 L3),
constant, in (-63/41, -39/41) by the burn-bracket reduction. This is
where the y-form earns its keep: in x-coordinates the odd-step Phi
motion varies with x, while in y-coordinates the pd instrument is
exactly linear along climbs. (Provenance echo: 39 - 24 L3 =
24 (13/8 - L3) is the recession rate of the committed bar rows; the
y-form makes the recession response the pointwise odd-step rate.)

**(b) Even step.** For even x >= 2, T(x) = x/2, so
2 T(x) + 2 = x + 2 = y + 1, i.e. the landing point's y-value is
(y + 1)/2. Writing v' = v(T x) for the arrival depth,
Phi_y(T x) = ((y + 1)/2)^24 2^{15 v'}, and multiplying by 2^24 y^24
gives Phi_y(T x) 2^24 y^24 = Phi_y(x) (y + 1)^24 2^{15 v'} (note
v(x) = 0 at even x, so Phi_y(x) = y^24) — an identity. In Lambda
terms: Delta Lambda = 15 v' - 24 + eps(y) with eps(y) =
24 log2(1 + 1/y), bracketed by UCc3/UCc4 as above. The premium
15 v' - 24 is net positive exactly at v' >= 2: deep arrivals are the
only funding channel of the pd potential. QED.

## Lemma UC-0: hop trichotomy and repay cap

Let p < p' be consecutive anchors of one window, p deep with repay
k* <= K. The three positions p' < k*, p' = k*, p' > k* are exhaustive
and exclusive — the content is the cap.

**Monotonicity Phi(x_p) <= Phi(x_{p'}).** p attains the suffix
minimum of Phi over the window's odd pd indices in [p, K], and p'
lies in that range.

**Cap Phi(x_{p'}) <= Phi(x_{k*}).** Early case: k* is an odd pd index
(AW-iii of L332) with p' < k* <= K, and p' attains the suffix minimum
over [p', K], which contains k*. Cascade case: equality.
Undercut-past case: no anchor lies in (p, k*] (an anchor there would precede
p', contradicting consecutiveness), and k* itself is not an anchor;
since k* is an odd pd index of the window, Phi(x_{k*}) strictly
exceeds the suffix minimum of Phi over odd pd indices in [k*, K].
Let q be the FIRST index attaining that suffix minimum; q is an
anchor (its suffix minimum over [q, K] is the same value) and
q > k*. No anchor lies in (k*, q): an anchor a in (k*, q) has
Phi(x_a) = min over [a, K] <= Phi(x_q) = min over [k*, K] <=
Phi(x_a) (the last inequality since a lies in [k*, K]), so a attains
the [k*, K] minimum, contradicting q first. Hence p' = q and
Phi(x_{p'}) < Phi(x_{k*}) strictly. QED.

## UC-2: the funding law

Telescope UC-1 over the steps of [p, p'): with O odd steps, E even
steps, and arrival depths v'_1..v'_E,

Lambda(x_{p'}) - Lambda(x_p) = Sum_j (15 v'_j - 24 + eps_j) - (39 - 24 L3) O.

The left side exceeds -3: Lambda(x_{p'}) > log2 Phi(x_{p'}) >=
log2 Phi(x_p) > Lambda(x_p) - 3, using Phi < Phi_y at p', UC-0
monotonicity, and the bridge at x_p >= 13. On the right, each
eps_j < 3 (every even point of the window is >= 13, hence >= 14 by
parity, so y_j >= 15; UCc4) and the burn coefficient exceeds 39/41
(UCc2). Rearranging: 15 Sum v'_j > 24 E - 3 E + (39/41) O - 3 =
21 E + (39/41) O - 3. Clearing denominators by 41 gives the integer
form 615 Sum v'_j > 861 E + 39 O - 123. An all-shallow window
(every v'_j = 1) with E >= 1 would need 15 E > 21 E + (39/41) O - 3,
impossible: windows fund their own length in germ arrivals. QED.

## UC-3: the hop budget

The overshoot is log2 Phi(x_{k*}) - log2 Phi(x_p) =
24 log2 x_{k*} + 15 v(x_{k*}) - 24 log2 x_p - 15 d. Bound the four
pieces: 24 log2 x_{k*} < 24 H(x_{k*}) + 24 v(x_{k*}) (x < y);
-24 log2 x_p < -24 H_p - 24 d + 3 (the bridge at x_p >= 13);
24 (H(x_{k*}) - H_p) <= 32 - L (DL-4 of L334, committed integer
form); and 39 (v(x_{k*}) - d) <= 26 L, which is AW(ii) of L332
multiplied by 13: 3 v(x_{k*}) = C_p + 2L <= 3d + 2L. Summing:
overshoot < (32 - L) + 26 L + 3 = 25 L + 35. The integer form
x_{k*}^24 2^{15 v(x_{k*})} < x_p^24 2^{15 d + 25 L + 35} is exactly
equivalent. With UC-0's cap, the per-hop Phi growth of the anchor
chain obeys the same bound. QED.

## UC-4: the post-repay wash

At an undercut-past hop with x_{p'} >= 13:
Phi_y(x_{p'}) < 2^3 Phi(x_{p'}) (the bridge at p') <=
2^3 Phi(x_{k*}) (UC-0's cap) < 2^3 Phi_y(x_{k*}) (Phi < Phi_y). In
ledger form, telescoping UC-1 over (k*, p'):
Sum (15 v'_j - 24 + eps_j) < (39 - 24 L3) O + 3 over the post-repay
stretch — its arrival premiums are burned to within the bridge
slack. Every bit of net anchor-ladder funding therefore lands on the
pre-repay legs (p, k*). QED.

## UC-5: the depth speed limit

**(a) The m-telescope.** At an odd step m -> 3m exactly (UC-1a). At
an even step the landing y-value is (y + 1)/2, so m' <= (y + 1)/2 <=
(2/3) y = (2/3) m (at even x the depth is 0, so m = y; y >= 3 holds
at every even orbit point x >= 2). Multiplying the per-step laws
over any stretch from s to t with O odds and E evens:
m(t) <= m(s) 3^O (2/3)^E, i.e. m(t) 3^E <= m(s) 3^O 2^E — exact
integers, hypothesis-free on positive orbits.

**(b) Chained with DL-5.** At a later deep in-window anchor p' of
depth d', DL-5 of L334 (sharpened form) gives
2^{10 d'} <= m_{p'}^123 2^164. Raising (a) to the 123rd power:
m_{p'}^123 3^{123 E} <= m(s)^123 3^{123 O} 2^{123 E}. Substituting:
2^{10 d'} 3^{123 E} <= m(s)^123 3^{123 O} 2^{123 E + 164}. The
display form follows by UCc7: taking log2 and using 123 L3 < 195 on
the O-term and 123 (L3 - 1) > 69 on the E-term,
10 d' < 164 + 123 H(s) + 195 O - 69 E. Anchor depth grows at most
linearly in elapsed odd steps, and every even step subtracts. QED.

## The realized cascade

The construction target stated loud on L334 — a realized multi-hop
repay-anchor cascade — is discharged constructively. The minimal
two-hop template chains depths 2 -> 3 -> 5 (the DL-1 escalation
floor at both hops): v-profile (2, 3, 5) at orbit indices (0, 3, 7),
with half-conditions v_2(x_2) = v_2(x_6) = 1 so that the cash steps
land odd at indices 3 and 7. These are congruence conditions on x_0,
determined modulo 2^S for small S, so the hunt is a staged 2-adic
lift: enumerate the classes x_0 == 3 (mod 8) satisfying the template
modulo 2^14, refine stage by stage to modulus 2^26 keeping EVERY
residue any of whose lifts can still realize the template (greedy or
least-member pruning is lossy: the residues that extend to the next
stage need not be the least ones), then lift each surviving residue
by 64 multipliers and accept members whose REALIZED window makes
(0, 3, 7) consecutive anchors with repays exactly (3, 7). All caps
are stated; the hunt is fence-bounded.

Realized: 61 members in budget, least x_0 = 2139 (~2^11). Every
member passes the full predicate — anchors (0, 3, 7) consecutive
under the suffix-min convention, x_0 pd, (C_p, k*) = (3, 3) at
p = 0 (inside AW(ii)'s window (1, 6] for d = 2) and (7, 7) at p = 3
(window (4, 9] for d = 3), anchor depths (2, 3, 5) realizing DL-1's
escalation at both hops (d' - 1 >= (5/3)(d - 1) reads 2 >= 5/3 and
4 >= 10/3), and UC-0 monotonicity plus UC-3 budgets on both hops.
Hand replay of the least member:
2139 -> 3209 -> 4814 -> 2407 -> 3611 -> 5417 -> 8126 -> 4063, with
v(2139) = v_2(2140) = 2, v(2407) = v_2(2408) = 3, and
v(4063) = v_2(4064) = 5.

**Reconciliation of the two cascade counts.** L334 reports zero
realized multi-hop cascades among the committed battery's window
anchors; the hop-kind census here reports cascade-kind hops on the
same battery. Both stand, because they count different things: L334
counts continuation-eligible chains, in which each repay's own climb
stays in the window (k* + v(x_{k*}) - 1 <= K), while the trichotomy
classifies by position alone (p' = k*). Every realized cascade-kind
hop on the battery has its repay's climb exiting the window; the
engineered family's second repay likewise exits (7 + 5 - 1 = 11 >
K = 7). The multi-hop regime that DL-6's undercut bookkeeping asks
about is the hop-kind one, and it is realized terrain.

## The forced consequence on integral orbits

On every plus orbit and window per the stated conventions — in particular
cofinally on deep-cofinal divergent orbits, where every window is eventually
above 13 and DL-6 forces undercut events infinitely often — the ledger reads:
(i) every consecutive-anchor window funds 15 Sum v' > 21 E + (39/41) O - 3 in
germ arrivals (UC-2); (ii) every deep hop's Phi growth is capped by its repay
overshoot < 25 L + 35, with hop length 10 L <= 123 H_p + 164 (UC-3 with DL-3),
and all net funding lands on pre-repay legs, post-repay stretches washing to
under 3 bits (UC-4); (iii) anchor depth obeys the speed limit 10 d' < 164 + 123
H(s) + 195 O - 69 E from every suffix start (UC-5). The deep ladder must
therefore bank its entire DL-1 escalation demand inside the (p, k*) legs, at
arrival depths, at a rate the orbit's own odd steps tax at 39 - 24 L3 > 39/41
bits each. What this does NOT close is the recurrence question — whether a
deep-cofinal orbit can recur that pre-repay arrival mass forever — recorded with
its pinned constants on the
[[research/wall/wallb/connector/theorem_uc_undercut_ledger_l336/doors/v3_pre_repay_recurrence/_index|v3_pre_repay_recurrence]]
door.
