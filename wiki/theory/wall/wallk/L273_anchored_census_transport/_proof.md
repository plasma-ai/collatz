---
name: theory/wall/wallk/L273_anchored_census_transport/_proof
desc: |
  Proof of L273 (anchored-census transport): Lemma T by induction on
  depth, Lemma N by negating the step identity, Fact W by the unique
  involution of the cyclic unit group, the transport theorem by one
  congruence move at the anchor letter plus Lemma N on the suffix,
  the blindness corollary by atom-wise rewriting, the exhibit proofs
  (entry-letter parity in one line), and the exact subgroup fence
  with the q = 7 emptiness.
tags: []
sources: []
created: 2026-07-23T22:10:00Z
updated: 2026-10-07T19:28:35Z
---

# theory/wall/wallk/L273_anchored_census_transport/_proof

[[theory/wall/wallk/L273_anchored_census_transport/_index|..]]

***

Notation as on the claim page: walk-order backward steps
v_j = (2^(f_j) v_{j-1} - c)/3 from v_0 = 1, letters f_j >= 1, depth
r, D_m = ord_{3^m}(2) = 2*3^(m-1) (the exact order of
[[theory/wall/wallk/L223_ola1_face_identification/_index|L223]] (III)).

**Lemma T (residue determination).** Integrality of a depth-m
backward c-chain from odd v >= 1 with letters (g_1, ..., g_m)
depends only on (v mod 3^m, letters mod D_m); positivity is free.

*Proof.* Induction on m. Step 1 requires 3 | 2^(g_1) v - c, i.e.
2^(g_1) v == c mod 3 -- a function of (v mod 3, g_1 mod 2), and
2 | D_m. When the step is integral, the successor value
v' = (2^(g_1) v - c)/3 is determined mod 3^(m-1) by v mod 3^m and
2^(g_1) mod 3^m, hence by g_1 mod D_m; apply the inductive
hypothesis at depth m - 1, noting D_(m-1) | D_m. Positivity is
free: for c = -1, 2^g v + 1 > 0 trivially; for c = +1,
2^g v - 1 >= 2 - 1 > 0; and an integral quotient of an odd
numerator by 3 is odd. QED.

**Lemma N (negation conjugation).** (g_1, ..., g_m) is c-realizable
from the residue v mod 3^m iff it is (-c)-realizable from
-v mod 3^m -- letter-identical.

*Proof.* Negate the step identity: v' = (2^g v - c)/3 iff
-v' = (2^g (-v) - (-c))/3. Divisibility by 3 is preserved under
negation of the numerator, and successor residues negate; induct
along the word. (Realizability from a residue class is well-defined
by Lemma T.) QED.

**Fact W (the half-order involution).** 2^(3^(r-1)) == -1 mod 3^r.

*Proof.* The unit group mod 3^r is cyclic and ord_{3^r}(2) = D_r =
2*3^(r-1) (L223 (III)), so 2 generates the full unit group. The
element x = 2^(3^(r-1)) satisfies x^2 = 2^(D_r) = 1 and x != 1
(else ord(2) would divide 3^(r-1), contradicting D_r even). The
unique involution of a cyclic group is -1. QED.

**Transport theorem.** tau_r : (f_1, f_2, ..., f_r) ->
(f_1 + 3^(r-1), f_2, ..., f_r) is a bijection from realized c = +1
depth-r INTO-1 letter-pattern classes mod D_r onto realized c = -1
classes, and an involution on classes.

*Proof.* Write s = 3^(r-1), so 2^s == -1 mod 3^r (Fact W). Read the
shift from the c side to the -c side, from the common anchor
v_0 = 1. Step-1 integrality transports: 2^(f_1 + s) == -2^(f_1)
mod 3^r (Fact W), so 2^(f_1 + s) + c == -(2^(f_1) - c) mod 3^r; in
particular 3 divides 2^(f_1 + s) - (-c) iff 3 divides
2^(f_1) - c -- the shifted first step is (-c)-integral from the
anchor iff the original was c-integral. The shifted first value
satisfies v_1' = (2^(f_1 + s) + c)/3 == -(2^(f_1) - c)/3 = -v_1
mod 3^(r-1): both numerators are divisible by 3 and congruent
mod 3^r up to sign, so the congruence divides through to modulus
3^(r-1). The suffix
(f_2, ..., f_r) is (-c)-realizable from v_1' mod 3^(r-1) iff
c-realizable from -v_1' == v_1 mod 3^(r-1) (Lemma N at depth
r - 1), which is the original suffix condition. Lemma T converts
both ends between residue classes and integer realization, so tau_r
maps realized +1 classes into realized -1 classes and conversely
(the same argument read from the -1 side); applying tau_r twice
shifts f_1 by 2*3^(r-1) = D_r, the identity on classes -- tau_r is
an involution, hence a bijection. QED.

**Blindness corollary (transport sense).** An uncoupled read
factors as F(g, h): g consumes only cylinder letter-pattern atoms
and budgets mod D_r; h consumes only value residues at fixed moduli
3^k, 2^k; no leaf joins the two on a rung label. Rewrite every
g-atom through tau (the theorem: realized pattern classes
correspond bijectively, budgets mod D_r shift by the known constant
3^(r-1) at the anchor position) and every h-atom through
nu : v -> -v (Lemma N: value residues negate, letter-identically).
Every atom of the rewritten certificate holds on the mirror map's
tables iff the original atom held on the source tables, and the
outer F is untouched, so the transported certificate is sound iff
the original was -- equal soundness, same conclusion schema. A
sign-variant orbit statement is one whose truth differs between the
maps; a certificate schema that transports with equal soundness
cannot prove one. What is NOT proved (and is false): that uncoupled
reads take equal raw values on the two tables. A membership read
such as "is the anchor-letter class even?" is uncoupled by the leaf
test and sign-variant; it is a gauge-fixing read -- it evaluates
the transport gauge itself -- and its sign-content is exactly
exhibit E2 (equivalently E0), stated openly on the claim page. QED.

**Exhibits.**

- **E0.** The depth-1 backward step from the anchor is
  3u = 2^e - c with u odd positive; the minimum letter is e = 2 at
  c = +1 (2^2 - 1 = 3) and e = 1 at c = -1 (2^1 + 1 = 3), i.e.
  s = v_2(3 + c) -- an integer budget, not a residue mod D_1.
- **E2 (entry-letter parity, one line).** 3u = 2^(e_u) - c forces
  2^(e_u) == c mod 3; since 2 has order 2 mod 3, e_u is even iff
  c = +1. Hence any single ledger entry (u, e_u) is a one-bit sign
  read, and no relabeling preserves entry letters. The window
  cardinalities and loop-admitting sets on the claim page are
  exact finite enumerations (evidence-checked); the majority flip
  across the three windows rules out any single height-matched
  relabeling of the two ledgers.
- **E1, E2'.** The slack profiles and spine increment profiles are
  exact census data at their stated windows (evidence-checked,
  both signs). Their role in the claim is structural: by the
  theorem, order-pure data cannot split by sign, so the profile
  split proves the frontier read min_u [e_u + B_u(r)] (the
  frontier law, [[theory/wall/wallk/L262_slack_frontier_law/_index|L262]]) is not
  order-pure; it carries an r-index, so it is not value-pure at
  fixed modulus; it is the min-of-sums JOIN of the two legs, and
  the join is where transport fails. E2' sharpens this: even with
  rung labels abstracted, the spine tables' increment-profile
  multisets differ across signs, so the coupling lives inside
  B_u itself, not in the labeling.

**Fence (exact boundary).** The tau-leg used exactly one algebraic
fact: -1 in <2> mod 3^r (Fact W). For general odd q the condition
"-1 in <2> mod q^r" is decidable and splits the odd q: TRUE at
q = 3, 5, 11, 13 (where the argument would carry over with the
shift the half-order power; that general-q theorem is not proved
here and stays on the general_q_transport door); FALSE at q = 7
(ord_7(2) = 3 is odd, so <2> mod 7 = {1, 2, 4} omits -1) and q = 15.
The failure is not an artifact of the method: at (q, c) = (7, -1)
the depth-1 INTO-1 grammar is empty -- 2^f == -1 mod 7 has no
solution -- while (7, +1)'s is not (2^f == 1 mod 7 at f = 3), so
order-pure data is already sign-variant at q = 7 and no transport of
any kind can identify the two signs' order data there. Where the
condition holds, the wall stands (order data is sign-blind); where
it fails, the wall thins. QED.
