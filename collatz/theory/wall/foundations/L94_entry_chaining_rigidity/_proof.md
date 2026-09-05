---
name: theory/wall/foundations/L94_entry_chaining_rigidity/_proof
desc: |
  Proof of L94 (entry chaining and height rigidity): (i) by the
  symbol-level parity-tracking induction; (ii) by the ultrametric
  inequality with the equal-valuation case forced one level up;
  (iii) and (iv) by direct application; (v) by an exhaustive case
  split on horizon membership and phase match, with the necessity
  of the phase-match (not cycle-membership) split witnessed on the
  27-orbit.
tags: []
sources: []
created: 2026-07-23T20:45:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/foundations/L94_entry_chaining_rigidity/_proof

[[theory/wall/foundations/L94_entry_chaining_rigidity/_index|..]]

***

Notation as on the claim page: w realizable golden-mean, x_w its
periodic point, z_t = C^t(x_w), e_w(t) the evens among the first t
symbols of w^inf, d = v_2(y - x_w) >= 1, lead(t) = d - e_w(t),
horizon = {t : e_w(t) <= d - 1}.

**(i) Chaining.** Track h_t = C^t(y) - z_t symbol by symbol -- the
induction of L65's following claim, run per step rather than per
period. While v_2(h_t) >= 1 the two points have equal parity, so
both take the same branch, which is the branch z_t takes: symbol t
of w^inf. An odd step maps h_t to 3 h_t (valuation unchanged), an
even step to h_t / 2 (valuation drops by exactly 1); by induction,
while e_w(t) <= d - 1 the parities have matched throughout,
v_2(h_t) = d - e_w(t) = lead(t) >= 1, and the itinerary of y spells
w^inf through symbol t. The first time t* with e_w(t*) = d exists
(every period contains at least one even symbol, so e_w is
unbounded), and there the ledger gives v_2(h_{t*}) = 0: h_{t*} is
odd, the parities of C^{t*}(y) and z_{t*} differ, and the itinerary
of y disagrees with w^inf at symbol t* -- the horizon is exact.
QED (i). [L65(i) is the case t = pj plus the episode-count floor;
the induction is re-proved inline to keep this page self-contained.]

**(ii) Two-germ decomposition.** Decompose C^t(y) - xi =
h_t + (z_t - xi), with v_2(h_t) = lead(t) by (i) and
v_2(z_t - xi) = H_t. The ultrametric inequality gives v_2 of the sum
>= min(lead(t), H_t), with equality when the two valuations differ
(the lower one dominates). When they are equal and finite, write
h_t = 2^h alpha and z_t - xi = 2^h beta with h = lead(t) = H_t and
alpha, beta odd: the sum is 2^h (alpha + beta) with
alpha + beta === 0 (mod 2), so its valuation is >= h + 1. QED (ii).

**(iii) Height obstruction.** If v_2(C^t(y) - xi) > H_t and
lead(t) != H_t, the min formula of (ii) would force
v_2(C^t(y) - xi) = min(lead(t), H_t) <= H_t, a contradiction; so
lead(t) = H_t. Conversely at a tie step (ii) gives
v_2(C^t(y) - xi) >= lead(t) + 1 = H_t + 1 > H_t. For the height
form: a horizon arrival beyond H(w -> xi) is in particular beyond
H_t <= H(w -> xi), so it forces the tie lead(t) = H_t. Finiteness of
the height: xi off the cycle of x_w makes each z_t - xi a nonzero
difference of two points of Z_2; for rational germs it is a nonzero
rational with odd denominator, whose numerator's finite 2-part
bounds v_2(z_t - xi), exactly computable per phase, and the max runs
over one period. QED (iii).

**(iv) Same-cycle clause.** Substitute xi = z_{t_0}: then
C^{t_0}(y) - xi = h_{t_0}, whose valuation is lead(t_0) by (i).
(Outside the horizon lead(t_0) <= 0 while v_2 >= 0 on Z_2: the
clause is horizon-scoped exactly like (i), which supplies it.)
QED (iv).

**(v) Run decomposition.** Case split on where t_{i+1} sits relative
to u_i's horizon. OUTSIDE: exhaustion happened first -- by
definition of the horizon the orbit spent >= d_i halvings after t_i
before t_{i+1} -- case (3). INSIDE: (ii) applies at
t = t_{i+1} - t_i with xi = x_{u_{i+1}}. If xi = z_t, the current
phase point, (iv) gives the exact ledger depth -- case (1). If
xi != z_t -- regardless of whether xi lies on u_i's cycle at another
phase or on a different cycle -- then H_t = v_2(z_t - xi) is finite
and <= B by the hypothesis on B (B ranges over the non-matching
phases of ALL ordered germ pairs, same-cycle and same-germ
included), so the observed depth d_{i+1} > B >= H_t forces, by
(iii), the tie lead(t) = H_t, with d_{i+1} >= H_t + 1 by (ii) --
case (2). The cases are exclusive (inside/outside the horizon;
z_t = xi or not) and exhaust all configurations: a deep (> B >= H_t)
in-horizon arrival at a non-matching phase at a non-tie step would
violate (ii)'s min formula. QED (v).

**Why the split is by phase match, not cycle membership.** One might
hope the same-cycle case is always the ledger case (1): that
itinerary-following forces a same-cycle arrival germ to be the
current phase point. It does not -- following constrains the
DIFFERENCE from z_t, not which OTHER germ points the value happens
to approach -- and the hope is false on the smallest example. On the
orbit of 27 (entry depth v_2(27 + 5) = 5 into the -5 cycle's
shadow), two steps after the phase-match arrival at -10 the value 94
arrives at the germ -10 again while the cycle phase stands at -14:
lead = 5 - 3 = 2 equals H = v_2(-14 - (-10)) = 2, a tie, and the
arrival depth v_2(94 + 10) = 3 = H + 1 exceeds the ledger value 2.
The channel is not bounded either: the orbit of 15099 (entry depth
v_2(15099 + 5) = 8) arrives eleven steps later, at value 57334, at
the germ -10 at depth v_2(57344) = 13 from ledger 2 -- a same-cycle
tie resetting depth far beyond the ledger. Both witnesses are pinned
in the evidence. The corrected trichotomy above absorbs them as
case (2); any counting argument consuming "same cycle implies ledger
decay" is unsound.
