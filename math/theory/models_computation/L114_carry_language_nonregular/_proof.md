---
name: theory/models_computation/L114_carry_language_nonregular/_proof
desc: |
  Proof of L114 (carry language non-regular): the sign-frame
  reduction eliminating b, the suffix acceptance threshold e(u) and
  its prepend recursion, the endpoint orbit with strictly
  increasing m-power denominators, the constructive carry-density
  pullback with geometric termination, and the Myhill-Nerode
  assembly giving arbitrarily large fooling families — infinite
  Nerode index at every rig and every fixed C >= 1.
tags: []
sources: []
created: 2026-07-23T17:20:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L114_carry_language_nonregular/_proof

[[theory/models_computation/L114_carry_language_nonregular/_index|..]]

***

Throughout, fix a rig (m, b): m an odd prime in {3, 5}, b = +-1.
Words are over the LSB-first parity alphabet {0, 1}; the carry data
of a word is rho_0 = 0 and, on letter i (0-indexed), rho_{i+1} =
rho_i for letter 0 and rho_{i+1} = m rho_i + b 2^i for letter 1.
Every rho_i is an integer on every word (induction: both letter
maps preserve integrality from rho_0 = 0). For an integer C >= 1,

W^(C) = { p in {0,1}^* : |rho_i(p)| <= C 2^i for all i <= |p| }.

**Theorem.** For every such rig and every fixed integer C >= 1, the
language W^(C) is not regular: its Myhill-Nerode right-congruence
has infinite index.

The proof is self-contained (steps 1-5 below), uses no automaton
construction, and covers all four rigs at once: step 1 eliminates b
before any analysis. The lemmas hold for any odd prime m >= 3.

## 1. Sign frame: b is eliminated

Define the s-walk of a word by s_0 = 0 and

s' = s/2 on letter 0, s' = (m s + 1)/2 on letter 1.

**Lemma 1.** rho_i(p) = b 2^i s_i(p) for every word p and every i.

*Proof.* Set r_i = rho_i / 2^i; the carry recurrence becomes
r' = r/2 (letter 0) and r' = (m r + b)/2 (letter 1). Substitute
s = b r (using b^2 = 1): b (m r + b)/2 = (m (b r) + 1)/2, which is
the s-walk law; the letter-0 law is linear. Induction from
s_0 = r_0 = 0. QED

Hence |rho_i| <= C 2^i iff |s_i| <= C: membership in W^(C) is
decided by the b-independent s-walk, so **W^(C) is the identical
language for b = +1 and b = -1** at each m. (This is the
language-level negation-pairing identity; it is re-proved here to
keep the page self-contained.) Everything below is stated in the
s-frame, with no b.

## 2. Nonnegativity and the acceptance threshold

**Lemma 2.** Every s-walk value from any start s_0 >= 0 is >= 0:
s >= 0 gives s/2 >= 0 and (m s + 1)/2 >= 1/2. QED

So a word is in W^(C) iff its s-walk from 0 stays in [0, C]; the
lower bound -C is never active.

**Lemma 3 (suffix threshold).** Fix a word u of length n and run
the s-walk of u from a rational start s_0. The value at position i
is the affine image (m^{h_i} s_0 + sigma_i(u)) / 2^i, where h_i is
the ones-count of the first i letters and sigma_i(u) >= 0 is a
constant of u (induction on i; the slope m^{h_i} / 2^i is
positive). Each constraint |value_i| <= C is therefore an interval
condition on s_0 and their intersection is an interval. Define the
acceptance threshold

e(u) = min over i <= n of (C 2^i - sigma_i(u)) / m^{h_i}

(the i = 0 term gives e(u) <= C). By Lemma 2 the lower constraints
are inactive for s_0 >= 0, so:

for s_0 >= 0: the s-walk of u from s_0 stays in [-C, C]
iff s_0 <= e(u). (*)

e(u) obeys the prepend recursion (the first-step constraint joined
with the pulled-back inner window):

e(0u) = min(C, 2 e(u)), e(1u) = (2 min(C, e(u)) - 1)/m.

Since e(u) <= C always and (2C - 1)/m <= C for m >= 3, the inner
clamp in the letter-1 law is never strict below C, and every value
used in step 3 lies in (0, 1] subset of (0, C], so no clamp is
active there.

## 3. Endpoint orbit: infinitely many distinct thresholds

Generate suffix words by prepending letters, tracking e by the
recursion of Lemma 3, starting from the empty word (e = C):

- PRELUDE: while e > 1, prepend letter 1 (e <- (2e - 1)/m). Each
  step decreases e by (e(m - 2) + 1)/m >= (m - 1)/m and keeps
  e > 0, so the prelude is finite and ends with e in (0, 1].
- CANONICAL STEP, repeated forever: prepend letter 0 (e <- 2e)
  until e lies in (1/2, 1] — the doubling count k is unique, since
  a value in (0, 1/2] doubles into (1/2, 1] exactly once — then
  prepend letter 1: from e in (1/2, 1], 2e - 1 lies in (0, 1], so
  the new value (2e - 1)/m lies in (0, 1/m].

**Lemma 4 (exact denominators).** Write each post-prelude letter-1
output in lowest terms. If a value is N / m^t with t >= 1 and
gcd(N, m) = 1, the next letter-1 output is
(2^{k+1} N - m^t) / m^{t+1}, again in lowest terms with exponent
exactly t + 1: m is an odd prime dividing neither 2^{k+1} nor N,
hence not 2^{k+1} N - m^t. If a value is the integer 1 (the only
positive integer <= 1; it occurs only as a prelude boundary), the
next output is 1/m, exponent 1. So from the first canonical step
onward the exponents strictly increase, and the orbit produces
infinitely many pairwise-distinct values in (0, 1], each with
reduced denominator an exact m-power m^t (t >= 1) and the
exponents pairwise distinct — the exponent at the i-th
post-prelude step need not equal i, since the prelude can exit at
an exponent above 1. Each orbit value is
e(u_t) for the explicit word u_t read off the prepend trace, and
all intermediate recursion values are <= C, so the recursion
computes e exactly for them. QED

## 4. Carry density: constructive pullback

Reachable carries are the s-walk values from s_0 = 0; they are
dyadic rationals.

**Lemma 5.** For every open interval (lo, hi) with
0 < lo < hi <= 1 there is a word x, constructed explicitly, whose
s-walk stays in [0, 1] (hence x is in W^(C) for every C >= 1) and
whose final carry lies in (lo, hi).

*Proof.* Pull (lo, hi) back through the forward maps, maintaining
an open interval inside (0, 1]:

- if hi <= 1/2: replace by (2 lo, 2 hi), record letter 0;
- if lo >= 1/2: replace by ((2 lo - 1)/m, (2 hi - 1)/m), record
  letter 1;
- if lo < 1/2 < hi: STOP.

The three cases are exhaustive (at lo = 1/2 the second case fires;
a later STOP needs only hi > 1/2 with lo < 1/2). On STOP, the value
1/2 — the image of 0 under the letter-1 map — lies in the current
interval, so the word x consisting of letter 1 followed by the
recorded letters in reverse order walks 0 -> 1/2 -> ... into the
original (lo, hi), each intermediate value lying in the
corresponding pulled-back interval inside (0, 1]. Termination: a
letter-0 pullback doubles the interval length; a letter-1 pullback
multiplies it by 2/m and lands in (0, 1/m], after which at least
ceil(log2(m/2)) letter-0 pullbacks must precede the next letter-1
pullback, so each letter-1 cycle multiplies the length by at least
2^{ceil(log2(m/2))} * 2/m — 4/3 for m = 3, 8/5 for m = 5 — and a
doublings-only tail grows geometrically. Lengths are bounded by 1,
so after O(log(1/(hi - lo))) steps the length exceeds 1/2 and STOP
fires. QED

## 5. Myhill-Nerode assembly

Fix the rig and C >= 1, and let n >= 2. Take the first n
post-prelude orbit values of step 3 sorted strictly descending,
eps_1 > eps_2 > ... > eps_n, with realizing suffix words u_1, ...,
u_n. By Lemma 5 pick, for i = 1..n-1, a live prefix x_i with final
carry c_i in the open gap (eps_{i+1}, eps_i). (The gaps are
nonempty open intervals inside (0, 1], so the choice is always
possible; picking carries in OPEN gaps makes ties with endpoints
impossible by construction — and indeed impossible at all, since
carries are dyadic while the eps values have reduced denominator
m^t >= m, and no rational strictly between 0 and 1 reduces to both
a 2-power and an m-power denominator.)

For any pair i < j, the suffix u_{i+1} separates x_i from x_j:

- x_i u_{i+1} is NOT in W^(C): x_i is live with carry
  c_i > eps_{i+1} = e(u_{i+1}), so by (*) the walk leaves [-C, C]
  inside the suffix;
- x_j u_{i+1} IS in W^(C): c_j < eps_j <= eps_{i+1}, so (*)
  accepts, and the prefix x_j is live by construction.

Hence x_1, ..., x_{n-1} are pairwise Nerode-inequivalent for
W^(C). n was arbitrary, so the Nerode right-congruence of W^(C)
has infinite index, and by Myhill-Nerode W^(C) is not regular. QED

**Quantification form (normative).** The theorem is a Pi_1-style
negative uniformity statement: for every DFA A there is a word on
which A and W^(C) disagree. The mechanism covers the whole
infinite family — step 3 by induction on the orbit, step 4 by a
terminating construction for every gap. Shipped certificate chains
(24 classes per (rig, C) cell with complete separation matrices)
instantiate the mechanism at n = 25 and are corroboration, NOT the
proof: no uniform claim rests on finite verification.

## 6. Encoding fidelity

W^(C) is a language of abstract parity words; no integer base-2
encoding, padding, or canonicity convention is involved (in
contrast with the D_k descent automata of
[[theory/models_computation/L20_dk_exactly_regular/_index|L20]] and L129,
which read canonical encodings of integers). The bridge to T-orbit
arithmetic is exact: (i) every rho_i is an integer on every word;
(ii) by Terras coding exactness, each word w of length k is the
exact parity prefix of one full residue class mod 2^k, and every n
in that class satisfies T^i(n) = (m^{a_i} n + rho_i(w)) / 2^i for
i <= k with the same carries. Hence w in W^(C) iff every
(equivalently, one) n in the class satisfies
|T^i(n) - (m^{a_i}/2^i) n| <= C for all i <= k: membership in
W^(C) is literally a T-orbit statement about integers, uniform
over the class, and the theorem asserts non-regularity of a
genuine orbit-carry language, not of an encoding artifact.

## 7. Sign-blindness

The proof consumes the sign of b nowhere: step 1 eliminates b
before any analysis, and W^(C) is the identical language for
b = +-1. The theorem therefore holds verbatim at (3, -1) and
(5, -1), and is a structure fact about the carry layer on the
decidability frontier — not progress toward convergence for any
particular map. The (5, +1) instantiation confirms
multiplier-genericity: the same mechanism runs with different
constants (orbit 1/5, 3/25, 23/125, ... with denominators 5^t;
density cycle factor 8/5).
