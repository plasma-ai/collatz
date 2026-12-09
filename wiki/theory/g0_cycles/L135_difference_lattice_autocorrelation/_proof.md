---
name: theory/g0_cycles/L135_difference_lattice_autocorrelation/_proof
desc: |
  Proof of L135: the prefix isometry and cycle autocorrelation
  dictionary (A) from the cylinder bijection, the run-start
  congruence separation with exact bookkeeping (B) from the run
  condition, and the separation-route window crossing (C) from
  L3's minimum bound and Simons--de Weger Lemma 12.
tags: []
sources: []
created: 2026-07-23T16:30:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g0_cycles/L135_difference_lattice_autocorrelation/_proof

[[theory/g0_cycles/L135_difference_lattice_autocorrelation/_index|..]]

***

Conventions as on [the claim page](_index.md): shortcut map T, both
signs; period n, K odd elements, m maximal odd runs with starts z_i
and lengths k_i; m_k, k*, k_max, x_min, x_max, A, Lambda as defined
there; the all-odd fixed point -1 is excluded from run-start
statements (v_2(z + 1) is undefined at z = -1).

## Part A -- the difference lattice is the word autocorrelation

**Lemma A.** (i) For distinct odd integers x, x' (any sign),
v_2(x - x') equals the length of the longest common prefix of the
forward parity words of x and x' under T. (ii) For a T-cycle of
period n: all n elements are pairwise distinct mod 2^n; for odd
elements, v_2(y_i - y_j) equals the agreement length A_ij of the two
rotations of the cyclic parity word w that start at positions i and
j (periodic extensions compared to first mismatch); and every
A_ij <= n - 1.

*Proof.* (i) The cylinder bijection (L118, part A): the first N
parities of the T-orbit of x depend on x through x mod 2^N only, and
the assignment residue-to-word is a bijection at every depth N. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) So
the parity words of x and x' agree to length N if and only if
x = x' (mod 2^N); the largest such N is exactly v_2(x - x').

(ii) The forward parity word of the cycle element at position i is
the i-th rotation of w extended n-periodically. Suppose two elements
agreed mod 2^n. By the cylinder bijection their words agree to
length n; both words are n-periodic, so agreement on one full period
forces agreement at every length; by (i) applied at every depth,
v_2 of their difference exceeds every N, so the elements are equal
-- contradicting distinctness of positions within one traversal of a
cycle of period n (an earlier repeat would shorten the period).
Hence all n elements are distinct mod 2^n. For odd elements the
common-prefix length of the two rotations is A_ij, so (i) gives
v_2(y_i - y_j) = A_ij; and A_ij = n would force agreement mod 2^n,
so A_ij <= n - 1. Periodicity alone carries the argument -- no
Fine--Wilf input. QED.

Reading: the 2-adic metric structure of the cycle-element set --
equivalently of the root set of the cycle polynomial
P(X) = prod_j (X - y_j) -- is exactly the rotation-autocorrelation
profile of the parity word. In particular
v_2(disc P) = 2 sum_{i<j} A_ij is word data, while |disc P| is
window (Archimedean) data.

## Part B -- run-start congruence separation

**Lemma B.** In any T-cycle, both signs, -1 excluded:

(i) Each run start satisfies v_2(z_i + 1) = k_i exactly. Hence for
every k >= 1 the starts of all runs of length >= k lie in the single
congruence class -1 mod 2^k; in particular
v_2(z_i - z_j) >= min(k_i, k_j) for every pair, and
(m_k - 1) * 2^k <= max_i z_i - min_i z_i <= x_max - x_min.

(ii) (Bookkeeping.) K = sum_{k >= 1} m_k <= m*k* + (k_max - k*).

(iii) (Sharpness.) The -17 cousin cycle (period 11, K = 7, run
lengths (4, 3), m = 2, k* = 3, k_max = 4) attains (ii) with
equality: 7 = 2*3 + (4 - 3). Its run starts -17 and -41 are both
-1 mod 8 and 24 apart, so (i) is tight there too:
(m_3 - 1)*2^3 = 8 <= 24.

*Proof.* (i) The run condition (L116, part A): for odd z != -1,
v_2(z + 1) = k if and only if the T-orbit of z opens with exactly k
odd values. (Mechanism: for odd z with v_2(z + 1) = k >= 2,
T(z) + 1 = (3z + 3)/2 = 3(z + 1)/2, so T(z) is odd with
v_2(T(z) + 1) = k - 1; at k = 1, 3z + 1 = 3(z + 1) - 2 has
2-valuation >= 2, so T(z) is even -- the trailing-ones count
decrements to zero and the run ends.) In a CYCLIC word every 1-run
is followed by a 0-run inside the word, so the run length read from
the word is the full opening odd count: v_2(z_i + 1) = k_i exactly
-- the truncation ambiguity of orbit segments (where a run may be
cut by the segment end) does not arise. If k_i >= k then
z_i = -1 (mod 2^k); distinct members of one class mod 2^k differ by
at least 2^k, and m_k of them span at least (m_k - 1)*2^k. Run
starts are cycle elements, so their span is at most x_max - x_min.

(ii) Double count: K = sum_i k_i = sum_{k >= 1} m_k. Split at k*:
for k <= k*, m_k <= m, so sum_{k <= k*} m_k <= m*k*; for k > k*,
m_k <= 1 by maximality of k*, and m_k = 0 for k > k_max, so
sum_{k > k*} m_k <= k_max - k*.

(iii) Finite verification; the -17 cycle's parity word is
1111 0 111 000 (n = 11), and the arithmetic is checked exactly in
`evidence/main.py`. QED.

Integrality content, checked first: (i) is a congruence statement
about INTEGER cycle elements and is invisible to the real
relaxation -- the real tower witnesses of L5, the real relaxation
barrier, place run starts at arbitrary real positions with no
separation. Part B is exactly a statement the reals cannot satisfy;
the mechanism genuinely spends the integrality budget.

## Part C -- the window crossing by the separation route

**Corollary C.** Every nontrivial positive T-cycle with least
element x_min >= 3.3e4 -- in particular any cycle above a published
verification floor (SdW's X_0 = 5*2^60, Barina's 2^68/2^71) --
satisfies, under Simons--de Weger Lemma 12 at printed strength: the
bound K <= m*(log_2 A + 14.3*log_2 K + c_3) + 1 holds, where
c_3 := 13.3*(0.46057/ln 2) - log_2 3 and 7.25 < c_3 < 7.26
(two-sided certification in `evidence/main.py`). The floor
hypothesis is carried explicitly, exactly as in the minima-spread
ceiling L116, part B: x_min >= 3.3e4 is the budget-absorption
threshold at which Lemma 12 enters at printed strength (L116's
evidence certifies absorption at 3.3e4 and failure at 3.0e4);
floor-free the same chain yields only
c_3_free = 13.3 - log_2 3 = 11.715..., per L116's c*_free
discipline.

*Proof.* Write W := log_2 A + log_2 x_min = log_2 x_max. If
k* >= 1 then m_{k*} >= 2, so by Lemma B(i)
2^{k*} <= x_max - x_min < x_max = A * x_min, giving k* <= W; for
k* = 0 the bound holds too, since W >= 0 on the positive side
(x_min >= 1). The longest run's start z satisfies
2^{k_max} <= z + 1 <= x_max + 1 <= 2*x_max, so k_max <= W + 1. By
Lemma B(ii), K <= m*k* + (k_max - k*) = (m - 1)*k* + k_max <=
(m - 1)*W + W + 1 = m*W + 1.

It remains to bound log_2 x_min. L3 gives x_min < K/(3*Lambda) for
a nontrivial positive T-cycle, and Simons--de Weger Lemma 12 at
printed strength -- admitted by the hypothesis x_min >= 3.3e4 --
gives Lambda > e^{-13.3*(0.46057 + ln K)}. Hence
log_2 x_min < log_2 K - log_2 3 + 13.3*(0.46057 + ln K)/ln 2 =
14.3*log_2 K + c_3, using 13.3*(ln K)/ln 2 = 13.3*log_2 K and
collecting constants into c_3. So W < log_2 A + 14.3*log_2 K + c_3
and K <= m*W + 1 gives the claim. QED.

## Remarks

1. **Same wall, second mechanism.** Corollary C is the ceiling shape
   of L116 rederived through congruence separation instead of the
   Simons--de Weger Lemma 6/7 one-step-height chaining; it consumes
   the same two external inputs (L3's minimum bound and Lemma 12) at
   the same strength, and nothing else. Since the minima spread R
   satisfies R <= A, the L116 ceiling applied to any ascent bound is
   never weaker than C; the value of C is triangulation, not
   strength. C is not proposed as a standalone exclusion
   improvement.
2. **Scope.** A and B hold for all integer T-cycles as stated, both
   signs, -1 excluded from run-start statements; B(i)'s per-start
   reading also holds for maximal odd runs strictly interior to any
   orbit segment. C is scoped to nontrivial positive T-cycles with
   x_min >= 3.3e4, the explicit floor admitting Lemma 12 at printed
   strength. The machine checks are
   illustrations of realizability, not the proof.
3. **Cousin log.** A is sign-uniform and an identity -- it excludes
   nothing, so there is no proves-too-much risk. B is sign-uniform
   (the congruence argument is sign-free) and the -17 cycle
   SATURATES the bookkeeping. C is positive-side scoped (positivity
   enters at width < A*x_min, at W >= 0, and through Lambda > 0 in
   Lemma 12); the cousin cycles are out of its scope by statement.
   No part proves too much.
4. **External input honesty.** Lemma 12 (Simons--de Weger,
   "Theoretical and computational bounds for m-cycles of the 3n+1
   problem") enters at printed strength as literature; its constant
   pair (13.3, 0.46057) is consumed verbatim, and only the derived
   constant c_3 is certified here, by exact two-sided enclosure.
