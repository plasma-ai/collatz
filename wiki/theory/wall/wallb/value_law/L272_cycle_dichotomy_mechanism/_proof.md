---
name: theory/wall/wallb/value_law/L272_cycle_dichotomy_mechanism/_proof
title: L272 — proofs
desc: |
  Proofs for L272: M0 (functional-graph dichotomy) with the
  window-free Consequence A, M1 (rung-price identity; the minus
  side exact for all r, the plus side certified r <= 10 with the
  even-letter lemma and the r = 5 partial-sum kill), M1-G (the
  anchor-entry lemma with its three consequences), M2 (the
  pigeonhole floor by simple-cycle-plus-simple-path
  decomposition), and the ride-append inequality.
tags: []
sources: []
created: 2026-07-24T00:55:50Z
updated: 2026-10-07T20:42:36Z
---

# L272 — proofs

***

Conventions as on the claim page: T_c(u) = (q u + c) / 2^{v_2(qu+c)}
on odd u coprime to q; INTO-u chains, rungs, budgets as on
[[theory/wall/wallb/value_law/L253_margin_collatz_comparison/_index|L253]] and
[[theory/wall/wallb/value_law/L264_spine_growth_skeleton/_index|L264]].

## Theorem M0 (functional-graph dichotomy)

A depth-r INTO-u chain is a word f_r, ..., f_1 of backward steps
whose state sequence x_r, x_{r-1}, ..., x_0 = u satisfies
q x_i + c = 2^{f_i} x_{i-1} with full extraction: each backward
step inverts one application of T_c. Read from the deep end, the
state sequence is therefore the forward T_c-orbit of x_r, of
length r, ending at u. T_c is a function: each state has exactly
one forward image. In the functional graph of T_c, a forward
orbit that repeats a state y is periodic from the first
occurrence of y onward — once two positions carry the same state,
determinism forces every subsequent position to agree. So if a
chain revisits a state, the orbit from the first occurrence is a
T_c-cycle traversed repeatedly; the orbit ends at u, and every
state at or beyond the first occurrence lies on the cycle — in
particular u does, and the chain's tail rides the cycle.
Contrapositively, if u lies on no T_c-cycle, no INTO-u chain can
revisit any state: every INTO-u chain is simple. ∎

### Consequence A (every rung is off-cycle; window-free)

A rung is a non-leaf anchor preimage: odd u != 1 with
q u + c = 2^{e_u}, i.e. T_c(u) = 1. At q = 3 and either sign,
T_c(1) = 1 (the anchor self-loop: 3 + 1 = 4, 3 - 1 = 2). Hence
the forward orbit of any rung u is u, 1, 1, 1, ... — it reaches
the anchor in one step and stays. Since u != 1, the orbit never
returns to u, so u lies on no T_c-cycle, and by M0 every INTO-u
chain is simple. This is a one-liner from the rung definition:
no census, no window. What it kills: eventual periodicity of the
increments dB_u(r) via chains that wrap a cycle through u (the
period would be forced by the cycle length). It does NOT kill dB
regularity from other sources — the D_r residue-box question of
L264 is untouched — and the observed irregularity of dB remains
data, not a theorem. The census (46,925 INTO-rung chains at
r <= 7, E <= 30, zero revisits) corroborates but is not the
proof. ∎

## Theorem M1 (rung-price identity and the all-ones spine)

**Identity.** (q, c) is loop-admitting iff the anchor is a T_c
fixed point, iff q + c = 2^s with s = v_2(q + c) — the fixed-point
set of L253. The anchor's self-loop letter is then exactly s. So
in the frontier law E_fail(r) = min_u [e_u + B~_u(r)] - s of
L264, the subtracted offset is the loop's per-level price: the
law stages a race between the cheapest rung-routed tree spine
(price e_u + B~_u(r)) and the anchor loop (price s per level),
and the offset is one letter s, not s(r + 1). (Witness that the
smaller offset is correct: r = 2, c = +1 has min = e_5 + B~_5(2)
= 4 + 5 = 9 and E_fail(2) = 7 = 9 - 2.)

**Minus side, exact for all r.** At (3, -1), s = 1. Every letter
is >= 1, so any depth-r word costs E >= r, i.e. B_1(r) >= r. The
all-ones word rides the anchor loop r times (3·1 - 1 = 2·1) and
is realized, costing exactly r. Hence B_1^-(r) = r for all r. ∎

**Plus side, certified r <= 10.** At (3, +1), s = 2. The
even-letter lemma: 3 v + 1 = 2^e with v odd forces e even and
e >= 2 (2^e == 1 (mod 3) iff e even; e = 0 is impossible), so
every anchor-adjacent letter is even while every letter costs at
least 1. Enumerating all INTO-1 words of
depth r <= 10 under budget cap E <= 20 yields minima
B_1^+(r) = 2r exactly (2, 4, ..., 20); the cap is sound because
the all-ones word realizes E = 2r <= 20, so the enumerated
minimum inside the cap is the true minimum. The only sub-2r
candidate profile in the certified range, r = 5 with E = 9, dies
by exact partial-sum analysis: it would need
rho = 269 with 27·2^a + 9·2^b + 3·2^c + 2^d = 188 for exponent
positions a < b < c < d; 27·2^a <= 188 forces a <= 2, a = 2
leaves 9·2^b + 3·2^c + 2^d = 80 with b >= 3 impossible
(9·8 = 72, remainder 8 = 3·2^c + 2^d has no solution with
c < d, c >= 4), a = 1 leaves 134 ≡ 2 (mod 4) while
9·2^b + 3·2^c + 2^d with 2 <= b < c < d is ≡ 0 (mod 4) — both
branches die (a = 0 is excluded: a = e_0 >= 1, as every letter
is >= 1). Audit closure: E <= 7 is
impossible outright (2^E < 3^5 violates the margin identity),
and E = 8 forces rho = 13, below 211 = 81 + 27·2 + 9·4 + 3·8 + 16,
the least rho over all depth-5 words with letters >= 1. Hence
B_1^+(5) = 10. ∎

The general-r statement B_1^+(r) = 2r is FALSE (refuted from
r = 22; see the claim page's cross-note, L314/L288): the r <= 10
certification here is finite-range and stands.

## Theorem M1-G (anchor-entry lemma)

Fix odd q >= 3 and c = +-1. u is an M_{q,c}-predecessor of 1 (on all odd
integers, q-divisible leaves included) iff q u + c = 2^e for
some e >= 1, iff u = (2^e - c)/q with 2^e == c (mod q); such u is automatically
odd (e >= 1 makes 2^e even and c is odd, so q u = 2^e - c is odd, hence u is
odd). The solvable exponents form a residue class: 2^e == c (mod q) has a
solution iff c lies in the cyclic subgroup <2> of (Z/q)^*, and then the solution
set is exactly one class e == e_0 (mod ord_q(2)). Consequences:

1. **Loop-admitting pairs.** q + c = 2^s gives
   2^s = q + c == c (mod q), so the class is
   e == s (mod ord_q(2)), and e = s recovers u = 1 (the loop
   edge). Any proper entry (u >= 3 odd) needs
   2^e = q u + c >= 3 q + c > q + c = 2^s, so e > s, hence
   e >= s + ord_q(2): the minimum s is attained uniquely by the
   loop edge, and tree entries trail the loop by at least
   ord_q(2) at the anchor — tree and loop are never tied there.
2. **Non-admitting c in <2>.** The same class law holds; the
   minimal exponent's preimage is a proper rung, not the anchor.
   At (5, +1): ord_5(2) = 4, 2^e == 1 (mod 5) iff e == 0 (mod 4),
   minimal entry e = 4 with u = (16 - 1)/5 = 3 — the partner of
   the 2-cycle {1, 3}.
3. **c outside <2>.** No exponent solves the congruence: the
   depth-1 INTO-1 set is empty. At (7, -1): ord_7(2) = 3,
   <2> = {1, 2, 4} mod 7, and -1 ≡ 6 is not in it. ∎

Scope: the lemma constrains anchor-adjacent letters only.

## Theorem M2 (pigeonhole floor)

Let a depth-r INTO-u chain have all its states inside a finite
set S, and suppose every T_c-cycle contained in S has letter mean
>= mu. The chain's state sequence is a length-r walk in the
functional graph of T_c restricted to S. Decompose the walk:
repeatedly excise simple cycles (each excision removes a closed
sub-walk that is a T_c-cycle in S, of some length L_i and letter
total >= mu L_i) until what remains is a simple path, which has
at most |S| - 1 edges. The excised cycles cover at least
r - (|S| - 1) edges, each batch at mean >= mu, so the total
weight satisfies E >= mu (r - (|S| - 1)). ∎

Contrapositive, in the frontier-law setting with mu = s: a chain
that beats the floor inside its own state set would exhibit an
interior T_c-cycle of letter mean < s — a NEW cycle (at q = 3,
c = +1 no such cycle exists in the inventory below the fence).
In-window sub-mu spine growth is therefore a cycle-existence
witness. Machine leg: on all 4,106 INTO-1 chains (r <= 7,
E <= 26), S = the chain's own states, mu = s, the floor holds;
the corrupted control mu + 1 fails at 18/18 probes, confirming
the check bites.

## Ride-append inequality (on-cycle contrast, proved half)

If u lies on a T_c-cycle of length L and letter total Sigma, then
from any realized depth-r INTO-u word of weight B_u(r), appending
one full backward traversal of the cycle yields a realized
depth-(r + L) INTO-u word of weight B_u(r) + Sigma; minimality
gives B_u(r + L) <= B_u(r) + Sigma. ∎ (Equality and onset
patterns are fenced window data, not claimed.) The (5, +1)
instance: the anchor rides its own 2-cycle {1, 3} (letters:
5·1 + 1 = 6 = 2·3 gives T(1) = 3 with letter 1, and
5·3 + 1 = 16 = 2^4 gives T(3) = 1 with letter 4), Sigma = 5,
L = 2, so
B_1(r + 2) <= B_1(r) + 5 with observed dB = 1, 4, 1, 4, ... —
the per-period budget increment 5 is exactly the exponent shift
of the companion block law rho'' = 25 rho + 7·2^E on
[[theory/wall/wallb/value_law/L254_letter_residue_shift_invariance/_index|L254]]:
one block-law application is one cycle ride written as spine
arithmetic.

## Cycle inventory (q = 3, exhaustive under fence)

Search all odd cycle minima <= 10^5 with orbit caps 10^15 in
value and 3000 steps; zero orbits hit a cap. c = +1: the 1-loop
(letter 2) only. c = -1: the 1-loop (letter 1); the 2-cycle
{5, 7} (T(5) = 7 via 3·5 - 1 = 14 = 2·7, letter 1; T(7) = 5 via
3·7 - 1 = 20 = 4·5, letter 2; letter sum 3); the 17-cycle with 7
states and letter sum 11. Three cycles versus one is the
in-inventory sign asymmetry the program reading rests on. The
zero-abort property is admitting-specific: at q = 21 (admitting
neither sign) roughly 9,170 minima per sign abort under the same
orbit caps already at a sweep of minima <= 2 x 10^4, so any
restatement beyond q = 3 must carry the abort fence.
