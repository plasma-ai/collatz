---
name: theory/models_computation/L128_carry_bounded_atoms/_proof
desc: |
  Proof of L128 (carry-bounded atoms): the interval structure of
  liveness and the one-directional atom lemma A1, the endpoint
  closure with the zero-exclusion A2, the one-line b-negation
  identity B, the two-sided-margin depth bound C with the refuted
  one-sided form recorded, the certificate semantics of the
  Nerode lower bounds D, and the periodic-word carry law E with
  the cycle-element identity and the sign-consumption dichotomy.
tags: []
sources: []
created: 2026-07-23T18:30:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L128_carry_bounded_atoms/_proof

[[theory/models_computation/L128_carry_bounded_atoms/_index|..]]

***

Throughout, fix a rig (m, b) with m odd >= 3 and b = +-1, under the shortcut map
T; Lemmas A, B, C, and E hold at this generality, while Theorem D certifies the
three named rigs. Words are LSB-first parity words over {0, 1}; the integer
carries are rho_0 = 0 and rho_{i+1} = rho_i (letter 0), m rho_i + b 2^i (letter
1); the normalized carry r_i = rho_i / 2^i evolves by the exact affine maps
f_0(r) = r/2 and f_1(r) = (m r + b)/2 from r_0 = 0, and W^(C) = { p : |r_i| <= C
for all i <= |p| }. A state r is LIVE when some infinite continuation keeps the
walk in [-C, C] for at least one more step sequence under consideration; in all
statements below liveness of a word w from a state r means the walk started at r
and reading w stays in [-C, C] at every prefix.

## Lemma A: interval structure and binding endpoints

Reading a word w of length t with h_t ones from a start state r
produces the affine image (m^{h_t} r + rho_t(w)) / 2^t — the
composition of the f-maps, with rho_t(w) the carry of w read from
0. Each prefix constraint |image| <= C is therefore a condition on
r of the form r in [(-C 2^t - rho_t)/m^{h_t}, (C 2^t -
rho_t)/m^{h_t}], and w is live from r iff r lies in the interval

J_w = intersection over t <= |w| of [(-C 2^t - rho_t)/m^{h_t},
(C 2^t - rho_t)/m^{h_t}].

A BINDING endpoint of w is a boundary point of the full
intersection J_w (when J_w is nonempty), as opposed to a boundary
of one depth-t constraint that lies strictly inside another
constraint of the same word. An endpoint is EFFECTIVE when
reachable r-values lie strictly on both sides of it.

**A1 (one-directional).** Two live states r < r' are
Nerode-inequivalent for W^(C) iff some word w has exactly one of
r, r' in J_w; when that happens a binding endpoint of w lies
strictly in (r, r'). Consequently the live Nerode classes of
W^(C) are unions of the atoms cut out of the reachable r-set by
the binding endpoints, and if only finitely many binding endpoints
are effective then W^(C) is regular.

*Proof.* The Nerode behavior of a live state is its liveness
vector over all words, and liveness of w from r is exactly r in
J_w; so inequivalence of r, r' is a membership difference on some
J_w. An interval that contains r but not r' > r (or vice versa)
has a boundary point in (r, r'), and that boundary is binding by
definition — a non-binding depth-t endpoint is strictly inside
some other constraint of the same word, so it is not a boundary of
J_w at all. Two reachable values in the same atom (no binding
endpoint strictly between them) therefore have identical
membership in every J_w, i.e. identical Nerode behavior. If only
finitely many binding endpoints are effective, they cut the
reachable set into finitely many atoms, so there are finitely many
live classes; all dead states are one class (prefix-closure: once
the bound is violated, every continuation stays violated), so the
right-congruence has finite index and W^(C) is regular. QED

**A1' (converse — a machine-corroborated CONJECTURE, not proved).** The converse
— a binding endpoint strictly between two reachable values implies
Nerode-inequivalence, i.e. the live classes are EXACTLY the atoms — is open. The
obstruction is real: an entire interval J_w can lie strictly inside (r, r') with
both states outside it and agreeing on w, and no construction of a genuinely
separating word from a mere endpoint-between is known. Status and consequences
are kept on the
[[research/models_computation/carry_bounded_atoms_l128/doors/a1_prime_converse/_index|a1_prime_converse]]
door; nothing below consumes A1'.

**A2 (endpoint closure and zero-exclusion).** Every constraint
endpoint is a composite of +-C under the inverse maps g_0(y) = 2y
and g_1(y) = (2y - b)/m — the endpoint of the word a.w' at depth
t + 1 is g_a applied to the endpoint of w' at depth t. Hence all
endpoints are m-adic rationals (denominator dividing a power
of m; at composite m the reduced denominator can be a proper
divisor, e.g. endpoint 1/3 at m = 9). All
reachable r-values are dyadic (denominator a power of 2), and the
only integer reachable value is 0: after any 1-letter the value is
an odd integer over 2^i with i >= 1, and all-zero words keep the
value 0. The value 0 is excluded from the endpoint closure: an
endpoint 0 at g-depth t would force the forward image of 0 under
its witness word to equal the seed +-C, a nonzero integer —
impossible by the preceding sentence. So a reachable value never
equals an endpoint, and the atom of a reachable value is always
well-defined and open. QED

## Lemma B: b-negation pairing at the language level

For every m and C, W^(C) under (m, -b) EQUALS W^(C) under
(m, +b) — the same set of words, not merely isomorphic.

*Proof.* Negation conjugates the walk: f_0(-r) = -f_0(r) and, with
the (m, -b) odd step, (m(-r) - b)/2 = -(m r + b)/2. By induction
r_i^{(-b)}(p) = -r_i^{(+b)}(p) for every word p, and |r| <= C is
symmetric under negation. QED

This is the language-level shadow of the negation pairing law
([[theory/models_computation/L70_negation_pairing_law/_index|L70]],
cited as upstream mechanism and context; the proof above is
self-contained). It explains why fixed-C coverage grids are
identical at (3, +1) and (3, -1): the carry filter itself is
b-blind. Where the sign DOES enter is Lemma E below.

## Lemma C: indistinguishability depth bound (two-sided form)

Let r, r' be live states with delta = |r - r'| > 0 and let k >= 1.
Suppose every word w of length t <= k keeps a TWO-SIDED margin on
the r-side image: | |image_t(r)| - C | > (m/2)^t delta for all
t <= k — live images more than (m/2)^t delta BELOW the bound, dead
images more than (m/2)^t delta ABOVE it. Then no word of length
<= k separates r from r'.

*Proof.* |image_t(r) - image_t(r')| = (m^{h_t} / 2^t) delta <=
(m/2)^t delta, so under the two-sided margin every prefix of every
word of length <= k has both images strictly on the same side of
the liveness boundary |.| = C: identical live/dead behavior
throughout. QED

**Refuted original form, recorded.** The original statement
required the margin only at LIVE images of the r-side path. That
version is FALSE: at m = 3, b = +1, C = 1, take r = 2/5,
r' = 3/10, delta = 1/10, word "1". The images are 11/10 (dead,
margin 1/10 <= (3/2) delta = 3/20 — but the one-sided hypothesis
constrains only live images, and the start values are live) versus
19/20 (live), a length-1 separation with the one-sided hypothesis
satisfied. Only the two-sided form stands; nothing else on this
page ever consumed the one-sided form.

*Corollary.* A separating word for states at distance delta whose
r-side path keeps two-sided margin M_0 has length >
log_{m/2}(M_0 / delta): deep separations are forced to be long.
This is the quantitative reason the effective-endpoint tables need
depth to grow, and the W^(C)-analogue of the depth bound in the
Terras coding wall (L69), with (m/2)^t in place of mod-2^j
congruence.

## Theorem D: machine-certified lower bounds on the Nerode index

For each rig in {(3,+1), (3,-1), (5,+1)} and C in {1, 2, 4}, the
live Nerode congruence of W^(C) has at least K_cert classes, with
K_cert = 15 at C = 1 and K_cert = 41 at C in {2, 4} (41 is the
chain cap of the certifying run, not a maximum).

Certificate semantics: a chain r_1 < ... < r_K of reachable values
(each with its reaching word from 0), plus, for EVERY pair i < j,
an explicit word live from exactly one of r_i, r_j with the
recorded first-violation index — a complete pairwise separation
matrix of K(K-1)/2 = 105 resp. 820 entries per (rig, C). Each
certified pair witnesses Nerode-inequivalence DIRECTLY (a word
live from one state and dead from the other), consuming only the
proven direction of Lemma A — none of this depends on A1'. So the
live congruence has at least K_cert classes, and any DFA for
W^(C) needs at least K_cert + 1 states counting the dead class
(nonempty: the all-ones word exits every C). This is a finite
certified bound, NOT a non-regularity proof; non-regularity is
[[theory/models_computation/L114_carry_language_nonregular/_index|L114]]'s
theorem, by a different, infinite mechanism.

## Decision data (finite-data observations, labeled as such)

With backward endpoint closure to g-depth 14 and forward reachable
values to level 18 (m = 3; level 14 for m = 5), exact arithmetic
throughout, the count of effective endpoints by g-depth d is:

(3, +-1) C = 1: 1, 2, 3, ..., 14 — exactly d, one new effective
endpoint per depth. (3, +-1) C = 2: 1, 2, 3, 5, 7, 10, 13, 17, 22,
29, 38, 49, 63, 81. (3, +-1) C = 4: 1, 2, 4, 6, 10, 16, 26, 39,
59, 85, 126, 187, 280, 414. (5, +1) C = 1: 1, 2, ..., 14 (linear
again); C = 2: to 75; C = 4: to 402.

No stabilization occurs anywhere in range. Honest reading: a
decision SIGNAL only — "regular implies the effective table
freezes" would need the unproven converse A1'. What is true
unconditionally is the route through Theorem D: an infinite
certified chain proves non-regularity outright, and that is
exactly the mechanism L114 delivers (its endpoint family grows
from the same C = 1 linear pattern observed here, one new
effective endpoint per depth at both m = 3 and m = 5). A closed
finite congruence (regularity certificate) was never found at any
(rig, C) — consistent with L114's theorem that none exists.

**Coverage-DP consequence.** A coverage DP over "the fixed-C
automaton" beyond the per-level horizon required that automaton to
exist; by L114 it does not, at any fixed C, so that deepening is
walled — not blocked on an open gap. Per-level exact DP remains
exact and available, and the surviving uniform route is exact
tools for budgets C growing with depth (L114's open door).

## Lemma E: periodic-word carry law and the cycle-element identity

Let v be a nonempty parity word of length k with h ones, and
consider the pure periodic word v^infinity. The period map on
normalized carries is the exact affine map P(r) = lambda r + mu
with lambda = m^h / 2^k and mu = rho(v) / 2^k, whose unique fixed
point is r* = rho(v) / (2^k - m^h).

**E1 (cycle-element identity).** If v is the coding word of a
T-cycle through n0 (T^k(n0) = n0 with parity word v), then
r* = n0 exactly. *Proof.* The cycle equation is n0 (2^k - m^h) =
rho(v). QED

**E2 (dichotomy; no third case).** lambda != 1 always (2^k = m^h
is impossible for m odd, k, h not both 0). If lambda < 1: each
phase subsequence r_{s + tk} converges one-sidedly and
geometrically (distance scaled by exactly lambda per period) to
its phase limit (r* pushed through the first s letters of v), so
sup_i |r_i| is the exact rational maximum over per-phase
first-vs-limit values, and v^infinity has all prefixes in W^(C)
iff C >= sup (the sup possibly unattained). If lambda > 1:
|r_i| -> infinity geometrically unless the start lies exactly on
the fixed orbit, which is impossible from r_0 = 0: mu != 0
whenever h >= 1, because every summand of rho(v) = b sum over
1-positions of m^(ones after) 2^(position) carries the sign of b.
So v^infinity exits W^(C) at an explicit computable index for
every C. QED

**E3 (sign consumption).** For a POSITIVE cycle (all elements
> 0): b = +1 forces rho(v) = n0 (2^k - m^h) with rho(v) > 0, hence
2^k > m^h and lambda < 1; b = -1 forces rho(v) < 0, hence
m^h > 2^k and lambda > 1. Therefore every positive cycle of an
(m, +1) rig has a CARRY-PERMANENT word — it lies in W^(C) for all
C >= sup, and since the walk from r_0 = 0 < n0 under monotone maps
approaches the phase limits from below, the phase limits are the
cycle elements themselves and sup = the maximum cycle element —
while every positive cycle of an (m, -1) rig has a
CARRY-TRANSIENT word, exiting EVERY W^(C) at an explicit level.
QED

The mechanics of E2 are b-blind (a structure fact); E3 is where
the additive sign is consumed, through the sign of rho — the same
threshold layer where the negation pairing law locates the sign.
The carry bound therefore sees the cycle asymmetry: the (3, +1)
trivial cycle word inhabits W^(C) permanently for C >= 2, while
the (3, -1) cycles through 5 and 17 visit every W^(C) only
finitely long.

**Instances (machine-verified in evidence/).** Trivial cycle
(3, +1), n0 = 1, v = "10": lambda = 3/4, sup |r| = 2 = the maximum
element of the cycle 1 -> 2; exits W^(1) at index 5; never exits
W^(2) or W^(4). Cycle through 5 at (3, -1), v = "110":
lambda = 9/8, exits C = 1 at index 2, C = 2 at 5, C = 4 at 8.
Cycle through 17 at (3, -1), v of length 11 with h = 7:
lambda = 2187/2048, exits C = 1 at 2, C = 2 at 3, C = 4 at 4.
13-cycle at (5, +1), n0 = 13, v = "1110000": lambda = 125/128,
sup |r| = 208 = the maximum element of that cycle; exits C in
{1, 2, 4} early and is permanent for C >= 208. The (5, +1)
instance is the honesty datum: carry-permanence marks b = +1
cycles as such regardless of triviality — it separates the SIGN,
not "convergent from divergent".

## Encoding fidelity

Alphabet {0, 1}, LSB-first step letters (1 = odd step), no
padding, prefix-closed, no canonicity constraint: all words are
legal carriers and liveness is the semantic filter. Via Terras
coding (classes c mod 2^i correspond to length-i parity words,
with conventions as in the D_k encoding of L129), the level-i
class map is T^i(n) = (m^{a_i} n + rho_i)/2^i on n == s_p mod 2^i,
and r_i = T^i(s_p) - (m^{a_i}/2^i) s_p is the deviation of the
class orbit from its linear model at the representative: p in
W^(C) iff the corresponding class chain stays within additive
deviation C 2^i of linear for all i. The class-level quantity
M(c) satisfies M(c) <= C iff the word of c lies in W^(C);
first-dip and coverage semantics are n-indexed per the
quantification paragraph on the
[[theory/models_computation/L128_carry_bounded_atoms/_index|claim index]].
