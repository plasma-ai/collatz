---
name: theory/spine_potential/L112_germ_channel_lockin/_proof
desc: |
  Proof of L112 (germ channel lock-in): (i) by the exact
  divergence formula and difference transport, (ii) by the
  ultrametric sum rule at in-lock points, (iii) by explicit
  Lemma-V composite words, (iv) by episode-local charge accounting
  and the renormalized product identity.
tags: []
sources: []
created: 2026-07-23T12:55:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/spine_potential/L112_germ_channel_lockin/_proof

[[theory/spine_potential/L112_germ_channel_lockin/_index|..]]

***

Notation as on the claim page. Throughout, V1/V2/V3 are the clauses of
Lemma V of [[theory/spine_potential/L93_entry_sequence_realizer/_index|L93]], and
(i') is the product identity of
[[theory/spine_potential/L92_renormalized_value_identity/_index|L92]].

## (i) Lock-in

The germ point xi is an odd 2-adic unit whose exact v-word is its channel
word W repeated (L93 grounding facts). V3 applied to the pair (n, xi):
v2(n - xi) = e + min(A, B), where e is the halvings of the shared v-word
prefix and (A, B) the first differing valuations. Because xi's word IS W
repeated, "shared prefix" is exactly channel agreement, so with d =
v2(n - xi):

    e_agree = d - min(A, B),   residual at divergence = d - e_agree
                             = min(A, B).

The consumed count adds the divergence block's own valuation A:

    consumed = e_agree + A = d - min(A, B) + A = d + (A - B)^+

by the identity A - min(A, B) = max(0, A - B); equality with d holds iff
A < B, the undershoot exit.

In-lock residual identity: while both sides take the same affine block
x -> (3x + 1)/2^v, the difference transports as
m' - c' = 3 (m - c)/2^v (V2 with one block), and 3 is odd, so
v2(m' - c') = v2(m - c) - v. Induction over the agreement blocks gives
v2(m_t - c_t) = d - h after h agreement halvings, where c_t is the flowed
cycle point at that phase.

Divergence is forced: n is a positive integer and xi a negative rational,
so n != xi and v2(n - xi) = d is finite, while indefinite agreement would
force v2(n - xi) = infinity by V3's prefix reading. Finally, an odd orbit
point with consumed < d cannot be post-divergence, because the divergence
block completes only at consumed = d + (A - B)^+ >= d. QED (i).

## (ii) Height cap / tie dichotomy

At an in-lock odd point m with residual r = v2(m - c) (by (i)), let
xi' != c be any germ point of the system and H = v2(c - xi'), finite
because c and xi' are distinct rationals. Decompose

    m - xi' = (m - c) + (c - xi').

The ultrametric rule for v2 reads off both clauses: if r != H the
valuation of the sum is exactly min(r, H); if r = H the leading terms can
cancel, so the valuation is >= H + 1 with no a-priori upper bound.
"Above-height implies tie" and "tie implies at-least-H+1" are the two
directions. Nothing in the argument sees cycle membership, so same-cycle
points xi' are covered identically. The empty forbidden region follows:
an in-horizon odd point (consumed < d) is in-lock by (i), and an
above-height arrival there forces r = H, a tie. QED (ii).

**Remark (T-side extension, even cycle points).** Between odd points every
T-step is x -> 3x + 1 (odd multiplier: difference transport preserves v2)
or x -> x/2 (shifts v2 by -1, legal while the residual is >= 1 since both
sides share parity). So (i) and (ii) hold verbatim at intermediate
T-states against even cycle points, with the residual d - (halvings so
far) counted at T-steps.

## (iii) Boundary sharpness

Fix germ points xi_1 (word W_1, rotated to its phase) and xi_2 (word
W_2), an exit configuration (j, i) with B := W_1[i] >= 2, and a target
depth d2 >= 1. Set A := B - 1 >= 1, e_agree := j sum(W_1) + sum(W_1[:i]),
d1 := e_agree + A. Build the W_2 side: take agreement blocks of W_2
summing e_2 halvings while e_2 + (next W_2 valuation) < d2, stop at the
first block valuation B2 with rest := d2 - e_2 satisfying
1 <= rest <= B2, and close with A2 := rest if rest < B2, else B2 + 1; in
both cases min(A2, B2) = rest. The composite word

    U = W_1^j . W_1[:i] . (A) . W_2-agreement . (A2)

is a finite word of positive integers, so V1 realizes it as exactly one
NONEMPTY odd class mod 2^{e(U)+1}. Let n be any member. Its v-word agrees
with xi_1's channel for e_agree halvings and then takes A != B, so V3
gives depth(n, xi_1) = e_agree + min(A, B) = e_agree + A = d1 exactly,
and by (i) the ride consumes d1 + (A - B)^+ = d1 exactly (undershoot).
The exit point m' (first odd value past the divergence block) realizes,
by construction of U, W_2's word for e_2 halvings and then a block of
valuation A2 != B2, so V3 applied to (m', xi_2) gives
depth(m', xi_2) = e_2 + min(A2, B2) = e_2 + rest = d2 exactly.

Nothing constrained the pair, the exit phase (any slot with
W_1[i] >= 2 -- both nontrivial cycles have such slots), or d2; in
particular d2 > H_max realizes above-height, non-tie arrivals at the
boundary consumed = d1. From the fixed point -1 the boundary is
unreachable: its word (1) has no valuation >= 2 slot, so no undershoot
exit exists and every exit from -1 overshoots to consumed > d; the
quantifier over exit configurations is correct and merely vacuous there.
QED (iii).

## (iv) Episode budget

Charge inequality. For a completed episode with entry depth d_i and exit
residual r_i: a divergence exit has r_i = 0 and consumed_i >= d_i by (i),
so charge_i := d_i - r_i = d_i <= consumed_i; a tie exit closes the
episode at an in-lock point with residual r_i >= 1, where by (i) the
consumed halvings are exactly the agreement halvings d_i - r_i, so
charge_i = d_i - r_i = consumed_i exactly (r_i is recorded because a
tie-restart decomposition hands the tail budget to the next episode, and
r_i <= H_max by (ii): a tie residual equals a local height; note
consumed_i < d_i here -- the unconsumed residual is the handed-off
budget, so d_i <= consumed_i holds only at divergence exits). Episodes
are block-disjoint and consumed_i counts only halvings of the episode's
own blocks, hence sum_i charge_i <= sum_i consumed_i <= e(K).

Budget cap, prefix form. Over any K-block PREFIX of the orbit of n_0 with
p = K odd steps and e(K) total halvings, (i') of
[[theory/spine_potential/L92_renormalized_value_identity/_index|L92]] gives

    2^{e(K)} x_p = 3^p x_0 prod_{j<p} (1 + 1/(3 x_j)).

For positive orbits x_p >= 1 and every factor is <= 4/3 (x_j >= 1), so
2^{e(K)} <= 3^p (4/3)^p x_0 = 4^p n_0 -- an inequality between integers.
Taking log_2 and substituting p = k - e(K) for k = p + e(K) total
T-steps: 3 e(K) <= 2k + log_2 n_0. QED (iv).

**Scope of the cap (prefix vs window).** The derivation above anchors at
x_0 = n_0 and is valid ONLY for prefixes. For a mid-orbit K-block window
starting at x_s the same computation gives 2^{e(K)} <= 4^p x_s -- with the
WINDOW START in place of n_0 -- and the n_0-anchored window form is false: on
the orbit of 27 the tail window from 3077 to 1 has p = 9, e(K) = 26, and
2^26 = 67108864 > 4^9 * 27 = 7077888. The charge inequality needs no such
restriction (its bookkeeping is episode-local). The counterexample and the
walled window-form door are recorded at
[[research/spine_potential/germ_channel_lockin_l112/doors/window_budget_cap/_index|window_budget_cap]].

**Remark (per-episode correction).** The tie residual r_i replaces
word-size corrections of the form 2 e(w_i) carried by coarser episode
budgets (L65's clause (ii)): r_i <= H_max = 5 uniformly, independent of
the channel word -- for the 7-point cycle's word (2 e(w) = 22) a 4x
sharper constant, and exact per-episode in all cases. This corollary is
the budget input the level-W obligation machinery consumes.
