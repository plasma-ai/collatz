---
name: theory/wall/wallb/d1/L241_prepayment_ledger/_proof
desc: |
  Proof of L241 (the prepayment ledger): the recurrence by case
  split on the defining max; OL0 by attainment algebra; OL1 by
  iterating the recurrence between pd endpoints; OL2 by taking
  the product of the per-step relations; OL3 by bracketing the
  response with the off-base eta bound; OL4 by two-line
  escalation algebra; OL7 by excluding interior odd steps and
  paying every no-tail-loud shape except the ladder.
tags: []
sources: []
created: 2026-07-24T00:20:00Z
updated: 2026-10-31T20:25:41Z
---

# theory/wall/wallb/d1/L241_prepayment_ledger/_proof

[[theory/wall/wallb/d1/L241_prepayment_ledger/_index|..]]

***

Notation as on the claim page: P(x) = 3 v_2(x+1),
D3(x) = max_{k>=0} (3 v_2(x_k+1) - 2k) along the T-orbit
x_0 = x, x_k = T^k(x); pd means D3(x) = P(x). Attainment first: since
2(T(x)+1) = 3(x+1) for odd x and 2(T(x)+1) = x+2 <= 3(x+1) for even
x, induction gives 2^k (x_k + 1) <= 3^k (x + 1), so
v_2(x_k+1) <= log2(x_k+1) <= k (L3 - 1) + log2(x+1) and the k-th term of
the max is at most 3 log2(x+1) - k(5 - 3 L3). The coefficient
5 - 3 L3 is positive exactly because 3^3 = 27 < 32 = 2^5, so the
terms decay linearly and the sup is attained at some finite k — and
the decay bound is integer-checkable, which is what lets an evaluator
stop provably rather than at an arbitrary cap.

**W2(i), the recurrence.** The defining max at x splits as the k = 0
term, P(x), against the k >= 1 terms; reindexing k = j + 1 turns the
latter into max_{j>=0} (3 v_2((Tx)_j + 1) - 2j) - 2 = D3(Tx) - 2.
Hence D3(x) = max(P(x), D3(Tx) - 2). QED.

**OL0 (pd-recurrence).** (a) Attainment at k* means
3 v_2(x_{k*}+1) - 2k* >= 3 v_2(x_{k*+j}+1) - 2(k*+j) for every
j >= 0; adding 2k* to both sides gives
P(x_{k*}) >= 3 v_2(x_{k*+j}+1) - 2j for every j >= 0, and the
supremum of the right side over j >= 0 (whose j = 0 term is
P(x_{k*})) is D3(x_{k*}); hence D3(x_{k*}) = P(x_{k*}): the
attainment point is pd. (b) From any index the shifted functional
D3(x_m) is again an attained max (attainment holds at every point by
the argument above), and its attainment index is pd by (a); so pd
times recur beyond every index. (c) If x is fd then the recurrence
reads D3(x) = D3(Tx) - 2 strictly (the max is not attained at the
present term), so D3(Tx) = D3(x) + 2: along the orbit D3 rises by
exactly +2 at each step out of a point of the fd stretch between
consecutive pd times. At the pd start s itself the recurrence gives
only D3(x_s) >= D3(x_{s+1}) - 2, i.e. D3(x_{s+1}) <= D3(x_s) + 2, and
the change there can be smaller (121 -> 182 rises +1) or negative
(1 -> 2 falls from 3 to 1). QED.

**OL1 (checkpoint budget).** The recurrence gives
D3(x_j) >= D3(x_{j+1}) - 2 for every j; iterate N times between s
and s + N: D3(x_s) >= D3(x_{s+N}) - 2N. At pd endpoints substitute
D3 = P = 3 v_2(.+1) on both sides and rearrange:
3 (v_2(x_{s+N}+1) - v_2(x_s+1)) <= 2N. Equality forces equality at
every intermediate step of the iteration, i.e.
D3(x_j) = D3(x_{j+1}) - 2 throughout the span; at j = s this is the
boundary tie P(x_s) = D3(x_{s+1}) - 2. The witness
61 -> 92 -> 46 -> 23 realizes equality integrally: both ends pd,
v_2(62) = 1, v_2(24) = 3, so Delta v = +2 with N = 3 and
3 Delta v = 6 = 2N. QED.

**OL2 (response identity and the collapse).** An odd step is the
integer relation 2 x_{j+1} = 3 x_j + 1, i.e.
x_{j+1} = 3 x_j (1 + 1/(3 x_j)) / 2; an even step is
x_{j+1} = x_j / 2. Take the product over the window of
x_{j+1} = (3 x_j + 1)/2 (odd) and x_{j+1} = x_j/2 (even) and clear
all denominators:
x_N 2^N prod_{odd j} (3 x_j) = x_0 3^O prod_{odd j} (3 x_j + 1),
every factor a positive integer. Taking log2 gives
Delta log2 x = O L3 - N + eta~ with
eta~ = sum_{odd j} log2(1 + 1/(3 x_j)) >= 0 (an empty sum, 0, when
O = 0; positive when O >= 1), and each summand is at
most log2(1 + 1/(3B)) when the window's odd points are >= B, giving
the stated eta~ cap. For the collapse: 24 R_A1 = 24 log2 x + 5 D3,
and at a pd time D3 = P = 3 v_2(x+1), so
24 R_A1 = 24 log2 x + 15 v_2(x+1) = 24 R_M there — the identity
R_A1 = R_M at every pd time, with no inequality anywhere. Across a
window with pd endpoints, Delta D3 = 3 Delta v by the collapse at
both ends, so 24 Delta R_A1 = 24 Delta log2 x + 15 Delta v: the
entire fd contribution between checkpoints is the single exact term
(5/8) Delta v, and OL1 budgets it at
(5/8)(2/3) = 5/12 per elapsed step. QED.

**OL3 (descent criterion and forced ledger).** From OL2,
24 Delta R_A1 = 24 (O L3 - N + eta~) + 15 Delta v with
0 <= eta~ <= O log2(10/9) at B = 3 (each odd factor
3 x_j + 1 <= (10/3) x_j exactly when x_j >= 3, and
L3 + log2(10/9) = log2(10/3)); at B = 41 the cap is O log2(124/123)
and L3 + log2(124/123) = log2(124/41) exactly. So Delta R_A1 sits in
the exact bracket 24 (O L3 - N) + 15 Delta v <= 24 Delta R_A1 <=
24 (O log2(10/3) - N) + 15 Delta v. (i) and (ii) are the two
directions of this bracket written as one integer power comparison:
24 O log2(10/3) - 24 N + 15 Delta v < 0 iff
10^{24O} 2^{15 Delta v} < 3^{24O} 2^{24N}. (iii) substitutes OL1 in
the form 15 Delta v <= 10 N into the real form of (ii):
8 O log2(10/3) >= 8N - 5 Delta v >= 8N - (10/3) N = (14/3) N, i.e.
24 O log2(10/3) >= 14 N. (iv) drops the Delta v term from (ii) when
Delta v <= 0: 8 O log2(10/3) >= 8N gives O/N >= 1/log2(10/3) =
delta*_3, and the B = 41 bracket gives O/N >= 1/log2(124/41) =
delta*_41 the same way. The ladder: 4/7 < delta*_3 iff
log2(10/3) < 7/4 iff 10^4 < 3^4 2^7 = 10368 (true: 10000 < 10368);
delta*_3 < delta*_41 iff log2(124/41) < log2(10/3) iff
3 * 124 = 372 < 410 = 10 * 41; delta*_41 < 1/L3 iff
L3 < log2(124/41) iff 3 * 41 = 123 < 124. The L142 reading: a Syracuse
block with v halvings is v T-steps (one odd step, then v - 1 even
steps), so an L142 span of p odd blocks and e halvings is a T-window
with O = p and N = e, and L142(ii)'s 4e <= 7p - 1 gives
O/N >= 4p/(7p - 1) > 4/7 on every off-base non-descending span. QED.

**OL4 (tail-loud escalation).** x_0 = 2^t (2w+1) - 1 with t >= 1 has
v_2(x_0 + 1) = t, and the first t steps are the climb (each odd,
each stripping one unit of depth), so v_2(x_t + 1) = 0, the k = t
term is -2t < 3t (t >= 1), and no S3-witness can sit at k <= t:
k* >= t + 1. Tail-loud means the
witness value S3 = 3 v* - 2 k* >= 3t; adding 2 k* >= 2t + 2 gives
3 v* >= 5t + 2, i.e. v* >= t + (2/3) k* and v*/t >= 5/3 + 2/(3t).
QED.

**OL7 (positive-hop dichotomy).** Let [x_s, x_{s+m}] be a
consecutive-pd hop (interior points all fd) with all points >= 41
and Delta R_A1 > 0, and suppose no step is tail-loud. An fd odd step
is tail-loud by definition (fd at x_j means
D3(x_{j+1}) - 2 > P(x_j) via the recurrence; the tie case
D3(x_{j+1}) - 2 = P(x_j) is tail-loud by the definition's >=), so
every interior odd step is excluded, and a tie start is likewise
excluded: all odd steps sit at the strictly-pd start, hence O <= 1.
Now pay every shape except the ladder. O = 0: the response is
24 Delta R_A1 = -24 m + 15 Delta v; OL1 gives 15 Delta v <= 10 m, so
24 Delta R_A1 <= -14 m < 0 — contradiction. O = 1, m = 1: a
both-pd single odd step at >= 41 has Delta v = -1 (present
domination at both ends of one odd step strips exactly one unit) and
24 Delta R_A1 <= 24 log2(124/41) - 24 - 15 < 0 by the certificate
124^24 < 41^24 2^39 (which is exactly
24 log2(124/41) < 39 = 24 + 15). O = 1, m >= 2, Delta v <= 0:
24 Delta R_A1 <= 24 log2(124/41) - 24 m + 0 < 39 - 48 < 0. The only
surviving positive shape is O = 1 with Delta v >= +1 — ladder mode,
a strictly-pd start funding a strictly deeper arrival. It is
realized: 121 -> 182 -> 91 (121 strictly pd, one odd step then one
even fd step; v_2(122) = 1 and v_2(92) = 2, so the arrival is one
deeper while the value decreases). Necessity of the >= 41 floor: the hop
3 -> 5 is a positive single-step pd hop with no tail-loud step and
Delta v = -1, violating both horns — below the floor the payment
inequality 24 log2((3B+1)/B) < 39 fails. QED.

**Why the floors are where they are.** The off-base floor 3 in OL3
is the trivial cycle's fence: at x = 1 the odd factor is
(3 + 1)/1 = 4 and the eta~ cap is vacuous. The 41 floor in OL7 is
the B = 41 rung of the constant ladder, at which the one-odd-step
response certificate 124^24 < 41^24 2^39 closes; it is not the
smallest such floor: the payment inequality
(3B + 1)^24 < B^24 2^39 holds from B = 12 on (it fails at B = 11),
so on odd points the certificate already closes from 13. The 3 -> 5
counterexample shows some floor is genuinely necessary, not an
artifact of the certificate chosen.
