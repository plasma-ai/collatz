---
name: research/wall/adelic/halo_law_l219/doors/o2_wild_prime_analog
desc: |
  Open door: is there any wild-prime analog of the halo law — a
  rule computing v_p of the cycle-equation quantities from word
  statistics at a prime p >= 5? No rule reading only the run
  multiset exists for p <= 59: killed at p = 5 by an explicit
  same-cell pair with identical run multisets and different v_5,
  and machine-verified to fail for every wild prime p <= 59. Open
  beyond 59 and for statistics finer than the run multiset; the
  isometry mechanism explains the expectation but proves nothing.
tags: []
sources: []
status: open
created: 2026-07-23T22:40:00Z
updated: 2026-10-07T22:36:31Z
---

# research/wall/adelic/halo_law_l219/doors/o2_wild_prime_analog

[[research/wall/adelic/halo_law_l219/doors/_index|..]]

***

**The question.** The halo law computes v2 of the cycle-equation
discrepancy from the parity word alone. Integrality of a candidate
cycle value lives at the wild primes — the p >= 5 dividing Delta —
so the door is: does ANY analogous law exist at a wild prime? Is
v_p of the word sum a function of word statistics (run lengths,
block structure, any shift-invariant local data)?

**What is refuted.** In the pointed one-twin coordinates of
[[theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218]] (word sum
S_w = sum_{i<K} 3^{K-1-i} 2^{s_i} at a cell (K, N)), no rule
computing v_p(S_w) from the run multiset of the word — the multiset
of maximal constant runs with their lengths — can exist:

- At p = 5 the counterexample is exact and minimal-cell: at
  (K, N) = (4, 7) the pointed words s = (0, 1, 4, 5) and
  s = (0, 1, 3, 4) have identical run multisets, yet S_w = 125 = 5^3
  versus S_w = 85 = 5 * 17 — v_5 is 3 against 1.
- The same failure is machine-verified for every one of the fifteen
  wild primes p <= 59: for each, a same-cell pair of pointed words
  with identical run multisets and different v_p(S_w) exists already
  within K <= 8, N <= 2K + 1 (the evidence leg re-derives a witness
  pair for each prime from scratch).

**The mechanism, and why it proves nothing beyond.** The three local
behaviors of the branch maps x -> x/2, x -> (3x + d)/2 are exhausted
by: at p = 2, the branch choice IS the local data (parity), and the
maps encode the word — the halo law; at p = 3, the odd branch
contracts (the composite over a word with k ones carries the factor
3^k), and the map forgets the start — endpoint pinning; at p >= 5,
both 2 and 3 are p-adic units, so every branch map is an ISOMETRY of
Q_p and the branch choice is exogenous to Q_p — neutral: the
dynamics neither encode the word nor forget the start, and there is
no local handle for a word-to-valuation dictionary. This mechanism
explains the counterexamples heuristically, but it is not a proof
for any prime: the refutation above is by witness, prime by prime,
and stops at 59.

**What remains open.** A law at some wild prime p > 59 — or a proof
that none exists at any wild prime, from the isometry/exogeneity
mechanism made rigorous — would settle the door. A positive law of
any strength would be a new lever on the wild-place obstruction
terrain cataloged on
[[theory/wall/adelic/L221_deep_agreement_rigidity/_index|L221]]'s open
door; a negative theorem would wall this door and sharpen that
frontier's honesty. Statistics finer than the run multiset are not
refuted by the witnesses here and are part of the open question.
