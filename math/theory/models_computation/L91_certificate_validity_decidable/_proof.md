---
name: theory/models_computation/L91_certificate_validity_decidable/_proof
title: Proof of L91 (certificate-family validity decidable)
desc: |
  Proof of L91 (certificate validity decidable): tie impossibility
  by parity, part (i)'s Nerode argument (the zero-run threshold
  t(a) is unbounded by exact Bernoulli, and distinct t values give
  separating suffixes), the cycle-reduction theorem by minimality
  (violation iff a short accepting path violates or a trimmed
  cycle expands), and the exact polynomial procedure: short-path
  DP, layered Bellman-Ford with cross-multiplied bigint
  comparisons, and fail-closed pumped-witness extraction.
tags: []
sources: []
created: 2026-07-23T17:14:29Z
updated: 2026-07-23T17:14:29Z
---

# Proof of L91 (certificate-family validity decidable)

***

Setting. Fix an odd m >= 3. A **certificate word** is a nonempty
parity word p in {0, 1}^+ (LSB-first, 1 = odd step), with a_p the
number of 1s and |p| the length; p is **valid** iff m^{a_p} < 2^{|p|}
(the dip inequality). The empty word is excluded from every validity
quantifier: m^0 < 2^0 fails and the empty word is not a certificate.
A **regular family** is an NFA L over {0, 1}; L is **valid** iff
every nonempty word it accepts is valid. Everything below is about
abstract words and integer inequalities — no orbit semantics enters
any argument.

Throughout, ties are impossible: m^a = 2^n forces (a, n) = (0, 0),
since m odd makes m^a odd while 2^n is even for n >= 1, and m^a = 1
forces a = 0. (This is the unique-factorization input, used in both
parts.)

## Part (i): the valid-word language is not regular

For a >= 1 define t(a) as the unique t >= 0 with 2^{a + t - 1} <=
m^a < 2^{a + t}; equivalently, appending t(a) zeros to 1^a produces
the first valid word in 1^a 0^*. This is an exact integer
characterization; no logarithms are needed.

**t is unbounded.** Fix s >= 0. By definition, t(a) <= s iff
m^a < 2^{a + s}. In exact rational form (m/2)^a >= (3/2)^a >=
1 + a/2 — Bernoulli's inequality, provable by induction with integer
cross-multiplication: 2 m^a >= 2 * 3^a >= (2 + a) 2^a. So
m^a < 2^{a + s} forces 1 + a/2 < 2^s, i.e. a < 2 (2^s - 1). Hence
t(a) > s for all a >= 2 (2^s - 1); s was arbitrary, so t(a) tends to
infinity and takes infinitely many distinct values.

**Nerode separation.** Suppose t(a) < t(a'). Take the suffix
w = 0^{t(a)}: the word 1^a 0^{t(a)} is valid (definition of t(a)),
while 1^{a'} 0^{t(a)} is violating, since t(a) <= t(a') - 1 gives
2^{a' + t(a)} <= 2^{a' + t(a') - 1} <= m^{a'}. So 1^a and 1^{a'} are
Nerode-inequivalent for the valid-word language whenever
t(a) != t(a'). Since t takes infinitely many values, that language
has infinitely many Nerode classes: it is not regular. Regularity is
preserved by complement, so the violating set
V_m = {p : m^{a_p} >= 2^{|p|}} is not regular either.

Consequence: no closure one-liner ("intersect L with the violating
set, test emptiness") can decide family validity — the violating set
is not a regular object to intersect with. QED (i)

## Part (ii): the cycle-reduction theorem

Trim the NFA to its reachable-and-co-reachable states (q states;
every state lies on some accepting path). A path or cycle w carries
the pair (a_w, n_w) = (ones, length) and the exact **ratio**
r(w) = m^{a_w} / 2^{n_w}, a positive rational. Ratios are
multiplicative under concatenation: r(uv) = r(u) r(v). A word is
violating iff nonempty and r >= 1. A cycle c has n_c >= 1, so
r_c != 1 by tie impossibility: every cycle is strictly contracting
(r_c < 1) or strictly expanding (r_c > 1, a **positive cycle**).

**Theorem.** L accepts a violating word iff (a) some accepting path
of length 1 <= n < q violates (m^a >= 2^n), or (b) some cycle c of
the trimmed NFA satisfies m^{a_c} > 2^{n_c}.

**(a) => violation** is immediate.

**(b) => violation.** Let c be a positive cycle through state s.
Trimming supplies an entry path e (initial to s) and an exit path x
(s to accepting); both may be empty as words. For every t >= 0 the
word w_t = e c^t x is accepted, and r(w_t) = r(e x) r_c^t. Since
r_c > 1 is an exact rational p/q' with p > q' >= 1, the power
r_c^t >= 1 + t (p - q')/q' grows without bound while r(e x) > 0 is
fixed; hence some explicit finite t gives r(w_t) >= 1 (the
implementation finds the minimal such t by exact multiplication).
If e and x are both empty, take t >= 1, so the witness is nonempty
(a cycle word is nonempty). Violation exhibited.

**Violation => (a) or (b).** Let w be a violating word of minimal
length, with accepting path P. If |w| < q we are in case (a)
(|w| >= 1 since w is nonempty). Otherwise P visits at least q + 1
state-occurrences, so some state repeats: P = e c x with c a
nonempty cycle. If r_c > 1, case (b). If r_c < 1: the word e x is
accepted, with r(e x) = r(w) / r_c > r(w) >= 1. If e x is nonempty
it is a shorter violating word, contradicting minimality; if e x is
empty then w = c is itself a single cycle with r_c = r(w) >= 1,
forcing r_c > 1 (no ties) — contradicting r_c < 1. Either way
r_c < 1 is impossible, so case (b) holds. QED

(The same analysis shows that when no length-< q violation exists,
the minimal violating word can be taken in the pumped form e c^t x;
the procedure's witness matches the proof's witness.)

## The decision procedure (exact, polynomial in q)

1. **Trim** to reachable-and-co-reachable states (two BFS passes).
   Empty result: L accepts nothing (an empty-word-only NFA trims
   to a single co-reachable state, nonempty, and is decided VALID
   by the later steps finding no cycles and no short paths): VALID
   vacuously.
2. **Short paths, case (a).** DP over layers 1 <= n < q of pairs
   (state, ones) with parent pointers; at every accepting state test
   m^{ones} >= 2^n. At most q^2 pairs per layer (ones <= length
   < q): polynomial, exact; on a hit, the parent chain is the
   witness.
3. **Positive cycle, case (b).** Order walk values (A, N) by
   A log2(m) - N, compared EXACTLY via the cross-multiplied bigint
   test: (A1, N1) > (A2, N2) iff m^{A1} 2^{N2} > m^{A2} 2^{N1} — the
   only comparisons ever made. Let D_k[v] be the best value over
   walks of exactly k edges from the initial states (computed in
   layers with parent pointers, k <= q + 1), and dist_k = the
   running best over walks of at most k edges (the Bellman-Ford
   iterate: dist_{k+1} is the edge-relaxation of dist_k). If
   dist_{q+1} = dist_q everywhere — no D_{q+1}[v] beats every
   D_k[v], k <= q — the relaxation map has reached a fixed point,
   hence is stable forever; a reachable positive cycle would pump
   dist at its states beyond every bound, so none exists: with (a)
   already excluded, VALID. Otherwise some walk of exactly q + 1
   edges beats every walk of at most q edges to its endpoint.
   Splicing a cycle out of a walk divides its ratio by r_cycle, so
   if every cycle on that walk were contracting, removing them all
   would leave a simple walk (at most q edges) with strictly larger
   value — contradiction. Hence the walk contains a positive cycle:
   the procedure reconstructs the walk from the layer parents,
   splices out contracting cycles until a positive cycle surfaces,
   RE-VERIFIES it exactly (m^{a_c} > 2^{n_c}; the implementation
   raises rather than emit an unverified cycle), completes it with a
   BFS exit path to an accepting state, and pumps it into a witness
   e c^t x that is itself re-verified (accepted; nonempty;
   m^a >= 2^n) before the INVALID verdict ships.

Every arithmetic operation is on exact integers (Python bigints); no
floating point anywhere. An independent cross-check from a different
algorithm family — exhaustive simple-cycle enumeration, sound because
cycle values add, so a positive cycle exists iff a positive SIMPLE
cycle exists — re-decides every fuzz instance in the machine evidence
(see [evidence/main.py](evidence/main.py)).
