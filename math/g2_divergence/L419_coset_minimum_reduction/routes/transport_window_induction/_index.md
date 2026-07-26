---
name: g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction
desc: |
  Route (worth a node): the transport-recursion induction in its
  general form -- an exact descent identity moves offset-windowed
  coset minima between consecutive rungs with explicit affine
  loss, and elementary anchored-window floors supply the
  unconditional base, so fixed-window-all-rungs collapses to one
  finite certified computation plus the generic-offset residue.
  Tier-0 lead material; nothing here is a claim of record.
tags: []
sources: []
status: open
created: 2026-07-26T07:37:13Z
updated: 2026-07-26T07:40:35Z
---

# g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction

[[g2_divergence/L419_coset_minimum_reduction/routes/_index|..]]

***

**Status: open. Grade: worth a node.** The door's first opener (the
transport-recursion induction, general form) made concrete, with two
independent derivations converging on the same mechanism.

**Mechanism.** Write rung k's conductor step exactly: with
(a, c) = (A_k - A_{k-1}, K_k - K_{k-1}) and e' := 2^a - 3^c, the signed
errors e_k = 2^{A_k} - 3^{K_k} satisfy the step identity
**e_k = 2^a e_{k-1} + 3^{K_{k-1}} e'** (author-recorded: exact at all
eight consecutive certified rung pairs, with gcd(D_k, D_{k-1}) = 1 and
gcd(e', D_{k-1}) = 1 throughout). Two equivalent readings of the same
descent follow, each author-verified in exact integers at every
computable rung pair, both signs:

- **Descent integer.** For y representing the family member at offset
  t >= 0 at rung k, S := (y D_{k-1} - sigma 2^t)/e_k is an exact
  integer with S ≡ -sigma 3^{-K_{k-1}} e'^{-1} 2^t (mod D_{k-1}) --
  same offset, index shifted by -K_{k-1}, basis twisted by e' -- and
  |S| <= (y D_{k-1} + 2^t)/D_k with S never 0.
- **Bezout ledger.** The late-window quotients s_t in
  b_t 3^{K-beta} D_{k-1} = sigma 2^{A-t} + s_t D_k themselves run the
  digit recurrence at conductor D_{k-1}, so
  b_t = (s_t D_k + sigma 2^{A-t})/(3^{K-beta} D_{k-1}) exactly: the
  windowed problem renormalizes onto the family one rung down
  (observed: the s-walk at rung (27,17) passes through
  13^{-1} and -13^{-1} mod 7153, the transported cosets of (19,12)).

**The induction inequality.** For any window [0, T] with 2^T < D_k,
M_k(±, [0,T]) >= (M'_{k-1}([0,T]) D_k - 2^T)/D_{k-1}, where M' is the
transported member's windowed minimum one rung down. Author-recorded
sharpening: on the minus sign the transport is an equality up to
window fuzz (slack ≈ 2^T at every tested rung pair), so the normalized
minimum mu_k(T) := M_k(T)/D_k is a slowly varying invariant with
per-step additive loss 2^T/(D_k D_{k-1}) -- summable along the ladder.
Consequence if the lemma holds: for windows with 2^T <= theta D_k, the
offset-windowed family minimum at every rung collapses, with total
loss < 2^{T+1}/(D_j D_{j-1}), to ONE finite certified computation at
the first rung j whose scale exceeds the window -- computable by
modular powers past the factoring wall.

**Unconditional base (anchored-window floors).** With D = |2^A - 3^K|,
D' the previous conductor, states b_t of the digit recurrence: outside
one predicted degenerate cell, b_t >= (D - 3^beta)/(2^t D') and
b_t >= (D - 2^{A-t})/(3^{K-beta} D') -- elementary two-line size
forcing from the conductor relation, author-recorded with zero
violations across computed rungs (both signs, T up to 128) and TIGHT:
at rung (19,12), beta = 12, minus sign, the window minimum
549 = (7153 - 2^4)/13 attains the floor at s = 1. The floors are kin
to [[wall/wallb/d1/L260_schedule_rigidity/_index|L260]]'s T3 floor
(tier 2) read in coset coordinates; they cover the anchored window
[0, A], not the period bulk (see
[[g2_divergence/L419_coset_minimum_reduction/leads/window_zone_localization/_index|window_zone_localization]]).

**Posed sub-problem (what a child attacks).** (i) Prove the descent
congruence + size law as a one-page lemma (elementary; four displayed
lines) with a machine evidence leg over rungs 3-8, both signs. (ii)
Recompute the windowed table's offset anchors (lane-verified only --
recompute, never assume) and intersect with [0, A] plus mediant
translates: window identification, Zone I vs Zone II. (iii) Run the
s-walk/beta-shift law at the (149,94) collapse rung -- the cheapest
kill: the step data changes exactly there ((a,c) becomes (65,41)), and
survival of the LAW where the observed 13-recurrence dies is the
make-or-break. (iv) Evaluate the telescoped bound (amplification
product times first-swallowed-period floor) against the recomputed
table: 18 predictions, zero free parameters.

**Sign-site.** The +1 enters twice: D_k is the realizer denominator
|2^A - 3^K| (the +1's shadow), and the descent integer / Bezout ledger
is the carry of the digit-ledger identity -- the mechanism sits at the
digit recurrence and conductor arithmetic.

**Fences.** Offset-windowed, per-prime, index-carrying,
chain-compatible by construction; no Fourier object, no
ride-termination Baker, no fixed-profile re-walk;
[[wall/wallb/d1/L261_cf_ladder/_index|L261]] (tier 2) consumed only
for the certified convergents.

**What would kill or cap it.** The window cap is real (the inequality
dies at 2^T ~ D_k); mid-period offsets are untouched; a future rung
with the order of 3 in (Z/D)*/<2> exceeding 1 re-opens the 3-exponent
budget (at every computed rung 3 lies in <2>, absorbing the index
shift); failure of the closure or beta-shift law at (149,94) kills the
general form and must be recorded here if found.
