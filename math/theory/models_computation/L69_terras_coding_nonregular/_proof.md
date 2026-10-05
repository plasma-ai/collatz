---
name: theory/models_computation/L69_terras_coding_nonregular/_proof
title: Proof of L69 (Terras coding relation not synchronized-regular)
desc: |
  Proof of L69: the extension-state machine and the prefix identity
  at every integer shift, Lemma A (mod-2^j congruence implies
  depth-j indistinguishability), Lemma B (incongruence separates
  with witness <= j, tight), Lemma C (all-ones family; C2 lift-sweep
  saturation of ord_{2^j}(3) * 2^j via lifting-the-exponent),
  nonregularity by Myhill-Nerode, and the exact depth-j resolution
  with its min-DFA growth consequences.
tags: []
sources: []
created: 2026-07-23T17:15:38Z
updated: 2026-07-23T17:15:38Z
---

# Proof of L69 (Terras coding relation not synchronized-regular)

***

Notation and conventions as on the
[[theory/models_computation/L69_terras_coding_nonregular/_index|claim page]]:
T is the shortcut map at step data (3, +1), letters are pairs
(t, w) in {0,1}^2, s-bits are read LSB-first, and
R = union_k R_k = union_k {(s, v(s, k)) : s in [0, 2^k)}.

## Step 0: prefix closure and the extension-state machine

**Prefix closure.** For l <= k, v(s mod 2^l, l) is the length-l
prefix of v(s, k): the i-th parity depends only on s mod 2^i. Hence
R is prefix-closed, and a word lies in R iff it is **live**: at
every step its w-letter equals the parity forced by the class read
so far.

**Prefix identity (all integer shifts).** For every s, every l >= 0,
and EVERY integer t, T^l(s + 2^l t) = T^l(s) + 3^{a_l(s)} t, where
a_l(s) counts odd steps among the first l steps of s and T is
extended to Z by the same two branches. Induction on l: at l = 0
both sides are s + t. For the step, n = s + 2^{l+1} t has the parity
of s. If s is even, T(n) = T(s) + 2^l t and the level-l identity at
T(s) with the same t closes, the odd-step count unchanged; if s is
odd, T(n) = T(s) + 3 * 2^l t and the level-l identity at T(s) with
shift 3t closes, the odd-step count up by one. Nothing restricts t
to {0, 1}; the machine leg exercises t in [-3, 3].

**The machine.** A live prefix of length l encodes a class
s in [0, 2^l); set A = 3^{a_l(s)} and u = T^l(s) (representative in
[0, 2^l)). Appending the s-bit t produces, by the prefix identity,
the value x = A t + u; the forced parity of the next letter is
w = x mod 2, and the successor state is (A, x/2) on an even step,
(3A, (3x+1)/2) on an odd step. A letter (t, w) with w != x mod 2 is
dead: no word through it lies in R. Both t-branches of every live
state are live (each t has its one live w), so liveness never
strands: every live prefix extends to arbitrary lengths inside R.

## Step 1: Lemma A (congruence implies indistinguishability)

**Lemma A.** If two live prefixes have states with A == A' and
u == u' mod 2^j, then exactly the same extension words of length
<= j are live from both.

*Proof.* Induction on j; j = 0 is vacuous. For j >= 1, on a letter
(t, w) the values x = A t + u and x' = A' t + u' are congruent mod
2^j, hence mod 2, so the same w is forced on both sides: both live
or both die. If both continue, on an even step the successors have
A == A' mod 2^j (so also mod 2^{j-1}) and x/2 == x'/2 mod 2^{j-1};
on an odd step 3A == 3A' mod 2^{j-1} and
(3x+1)/2 - (3x'+1)/2 = 3(x - x')/2 has 2-adic valuation >= j - 1.
Either way the successors are congruent mod 2^{j-1} and the
induction hypothesis covers the remaining <= j - 1 letters. QED

## Step 2: Lemma B (separation with witness <= j, tight)

**Lemma B.** If two live prefixes have states (A, u), (A', u') that
differ mod 2^j (componentwise), some extension word of length <= j
is live from exactly one of them.

*Proof.* **Case (i): u != u' mod 2^j.** Let d = v_2(u - u') <= j - 1.
If d = 0 the forced parities of the single letter with t = 0 already
differ: (0, u mod 2) is live for one and dead for the other. If
d >= 1, extend both with s-bit t = 0 repeatedly: with t = 0 the
value is x = u itself, so while v_2(u - u') >= 1 both sides force
the same parity and the common letter keeps both alive; the
successor u-components are u/2, u'/2 (even step) or (3u+1)/2,
(3u'+1)/2 (odd step), whose difference is (u - u')/2 resp.
3(u - u')/2 — the valuation drops by exactly 1 per step (3 is a
2-adic unit), and the A-components never enter (t = 0). After d
letters the valuation is 0 and the (d+1)-st letter separates as in
the d = 0 case: witness length d + 1 <= j.

**Case (ii): u == u' mod 2^j, A != A' mod 2^j.** Set
e = v_2(A - A'); both A, A' are odd so e >= 1, and incongruence mod
2^j gives e <= j - 1. Play ONE letter with s-bit t = 1: the values
x = A + u, x' = A' + u' differ by (A - A') + (u - u') with
v_2(u - u') >= j > e, so v_2(x - x') = e >= 1 — same forced parity,
both alive on the common letter, and the successor u-components
differ with valuation exactly e - 1. Now Case (i) applies to the
successors (its cascade plays only t = 0 and consumes exactly the
finite valuation of the u-difference): e - 1 zero-bit letters and
one separating letter. Total 1 + e <= j. QED

Lemmas A and B together give **Theorem 2's characterization**: two
live prefixes are distinguishable by an extension of length <= j iff
their states differ mod 2^j. The bound <= j is tight: by C2 below
there are, for every j, pairs congruent mod 2^{j-1} but not mod 2^j;
Lemma A makes them inseparable below depth j, Lemma B separates them
at j. (An earlier record of this material proved only <= j + 1; the
two-case valuation descent above sharpens it, and the machine leg
observes max witness = j.)

## Step 3: Lemma C (realization)

**C0 (reachable set).** By construction the states of live length-l
prefixes are exactly {(3^{a_l(s)}, T^l(s)) : s in [0, 2^l)}.

**C1 (all-ones family).** The word ((1,1))^m is live with state
(3^m, 3^m - 1): T^i(2^m - 1) = 3^i 2^{m-i} - 1 for i <= m, by
induction (each value is odd while i < m, and
T(3^i 2^{m-i} - 1) = 3^{i+1} 2^{m-i-1} - 1), so every step is odd
and every forced parity is 1.

**C2 (saturation).** For j >= 3, every pair (alpha in Z/2^{j-2},
omega in Z/2^j) is realized: some live prefix has A == 3^alpha and
u == omega mod 2^j. Hence the reachable states mod 2^j are exactly
(the subgroup generated by 3, of order ord_{2^j}(3) = 2^{j-2}) x
(all residues): ord_{2^j}(3) * 2^j = 2^{2j-2} states. For j = 1, 2
the same saturation holds with the finite caps 2 and 8.

*Proof of C2.* Three ingredients.

(1) **Window identity.** From a live state (A, u), appending j
s-bits delta in [0, 2^j) (LSB-first, parities forced) lands, by the
prefix identity applied twice, on the state
(A * 3^{h_j(x)}, T^j(x)) with x = u + A delta, where h_j(x) counts
odd steps among the first j steps of x; h_j and the window's parity
word depend only on x mod 2^j, and for x == r mod 2^j with lift
c = (x - r)/2^j, T^j(x) = T^j(r) + 3^{h_j(r)} c. As delta sweeps
[0, 2^j), x hits exactly one representative of each residue r, at
the lift determined by (u, A) — so landing on a target state means
controlling the lift.

(2) **Base family with linearly sweeping lifts.** Let P'_m be the
all-ones word of length m followed by one (0, 0) letter: from
(3^m, 3^m - 1) the value 3^m - 1 is even, so P'_m is live with state
(3^m, (3^m - 1)/2), every m >= 1. By lifting-the-exponent,
v_2(3^{2^{j-1}} - 1) = v_2(2^{j-1}) + 2 = j + 1 for j >= 2, so
3^{2^{j-1}} = 1 + 2^{j+1} gamma with gamma odd, and along
m = m_0 + 2^{j-1} f both state components have fixed residues mod
2^j while their integer lifts move linearly in f: the A-lift with
step 2^{j+1} sigma, the u-lift with step 2^j sigma, sigma odd.

(3) **Assembly.** Fix (alpha, omega), j >= 3. Land on the residue
r = 0: its window is all-even (T^i(0) = 0), so h_j(0) = 0 and
T^j(0) = 0 — the window preserves A. Take m_0 == alpha mod 2^{j-2}
with m_0 >= 1 and the base family m = m_0 + 2^{j-1} f. The window
block delta_0 = ((-u) A^{-1}) mod 2^j depends only on the fixed
mod-2^j data, hence not on f; expanding x_0 = u + A delta_0 mod
2^{2j} with the two linear lifts gives
c_0 = x_0 / 2^j == C_0 + sigma (1 + 2 delta_0) f (mod 2^j) with odd
slope, so as f runs over [0, 2^j) the lift c_0 sweeps all of Z/2^j
(the family is infinite; no constraint binds m). The final state is
(3^m, c_0) with 3^m == 3^{m_0} == 3^alpha mod 2^j (2^{j-1} is a
multiple of ord_{2^j}(3) = 2^{j-2}); choose f with
c_0 == omega mod 2^j. QED

## Step 4: the theorem

By C1 the words P_m = ((1,1))^m are live with states
(3^m, 3^m - 1). For m < m' the u-components differ by
3^m (3^{m'-m} - 1), of finite 2-adic valuation
d = v_2(3^{m'-m} - 1); with j = d + 1 the states differ mod 2^j and
Lemma B produces an extension live for exactly one of P_m, P_{m'}:
they lie in different Myhill-Nerode classes of R. The family {P_m}
meets infinitely many Nerode classes, so by the Myhill-Nerode
theorem R is not regular over {0,1}^2 — not synchronized-regular.
QED

**Theorem 2.** Lemmas A + B give the depth-j characterization;
with C2, the number of depth-j Nerode classes of live prefixes, all
lengths together, is exactly ord_{2^j}(3) * 2^j = 2^{2j-2} (j >= 3).

## Consequences

- **Min-DFA growth of R_k.** If R were regular with N states, R_k =
  R intersect (length k) would have min-DFA size <= N (k + 2),
  linear in k. The measured minimal sizes 3, 4, 7, 10, 14, 22, 33,
  48, 69, 102, 155, 232, 350, 514, 757, 1103 (k = 1..16, dead state
  included, ratio about 1.46 per level) are superlinear; the theorem
  removes the conditional. The machine evidence recomputes this
  table two independent ways: leveled-DAG signature minimization,
  and the Theorem-2 class count
  sum_l #(states at length l mod 2^{k-l}) + 2 — no cross-level
  merging can occur since every live state extends to an accepted
  word and accepted extension lengths differ across levels.
- **Resolution scale.** Deciding depth-j behavior of R takes
  2^{2j-2}-fold state resolution — geometric in the congruence
  depth, uniformly in j.
- **Certificate families.** Coverage statements quantifying over R cannot be
  phrased in Buchi/automatic arithmetic through synchronized encodings of R; the
  live route is the bounded-carry sub-relations, which are automatic (see the
  [[research/models_computation/terras_coding_nonregular_l69/doors/bounded_carry_route/_index|bounded_carry_route]]
  door).

## Machine corroboration

`evidence/main.py` (quick about 0.1 s, full about 3.5 s; exact
integers, deterministic): the state machine against orbit ground
truth with dead-flip checks and the all-integer-t prefix identity;
saturation caps 2, 8, 16, 64, 256, 1024 (j = 1..6) never exceeded
and first attained at lengths 2, 6, 8, 9, 13, 22 exactly;
separation depth == congruence depth on every state pair from
lengths <= 7 (2346 pairs, exhaustive; witnesses never earlier,
always found, max = j); the C1 family and pairwise splits at
exactly v_2(3^{m'-m} - 1) + 1; the C2 assembly executed verbatim at
every one of the 2^{2j-2} targets for j = 3..6; the min-DFA table
above at k = 1..16 by the two independent computations; and two
mutation probes (a dropped-carry machine mutant and an off-by-one
congruence depth are both caught). Inputs used: classical
lifting-the-exponent (verified exactly at the used instances via
ord_{2^j}(3) = 2^{j-2}, 3 <= j <= 8).
