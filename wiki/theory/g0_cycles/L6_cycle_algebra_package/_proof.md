---
name: theory/g0_cycles/L6_cycle_algebra_package/_proof
desc: |
  Proof of L6: all seven parts of the cycle algebra package,
  re-derived in the exact rational form machine code consumes, with
  the bridge minimality-transfer step done in full.
tags: []
sources: []
created: 2026-07-23T17:15:00Z
updated: 2026-10-07T20:11:06Z
---

# theory/g0_cycles/L6_cycle_algebra_package/_proof

[[theory/g0_cycles/L6_cycle_algebra_package/_index|..]]

***

## Conventions

- **Shortcut map, generalized sign.** For d in {+1, −1}, on the set
  Q_odd of rationals with odd denominator (in lowest terms):
  T_d(x) = x/2 if x is even, (3x + d)/2 if x is odd, where the parity
  of x = p/q (q odd, gcd(p, q) = 1) is the parity of p. This agrees
  with 2-adic parity, since odd q is a 2-adic unit with q ≡ 1 mod 2.
  d = +1 is the Collatz shortcut map T; d = −1 is the 3x−1 cousin.
- **Charter map.** C_d(x) = x/2 if x even, 3x + d if x odd. The
  target conjecture quantifies over C_{+1} on the positive integers.
- **Parity vector.** s = (s_0, ..., s_{n−1}) in {0, 1}^n, applied in
  order; k := weight(s) = number of ones. The *s-driven* map applies
  branch s_j at step j regardless of actual parity; the genuine map
  is *parity-driven*. Rotation: (σs)_j = s_{j+1 mod n}.
- **Negation symmetry.** T_{−d}(−x) = −T_d(x) (odd x: (3(−x) − d)/2 =
  −(3x + d)/2; the even branch is linear). So d = −1 cycles on
  positives are exactly d = +1 cycles on negatives, negated. The
  known nontrivial integer cycles of T_{+1} pass through −1, −5, −17
  (periods 1, 3, 11); their d = −1 mirrors pass through 1, 5, 17.

## (i) Composition formula

For any s in {0, 1}^n and x_0 in Q_odd, the s-driven iterates satisfy
2^n x_n = 3^k x_0 + d·rho(s), with rho(s) = sum over j with s_j = 1
of 3^{a_j} 2^j and a_j = #{i > j : s_i = 1}.

*Proof.* Induction on n. n = 0: 2^0 x_0 = 3^0 x_0 + 0. Assume the
formula after n steps for the prefix (s_0, ..., s_{n−1}); one more
step s_n gives x_{n+1} = (3^{s_n} x_n + s_n d)/2, so 2^{n+1} x_{n+1}
= 3^{s_n} (2^n x_n) + s_n d 2^n = 3^{s_n} 3^{k'} x_0 +
d [3^{s_n} rho' + s_n 2^n], with k', rho' for the prefix. The first
term is 3^k x_0 for the extended vector. In the bracket, each prefix
summand 3^{a_j} 2^j gains the factor 3^{s_n}, matching the new a_j
(position n is now counted iff s_n = 1); the new term s_n 2^n has
exponent a_n = 0 = #{i > n}. ∎

## (ii) Cycle equation and unique fixed point

For n ≥ 1 the s-driven n-step map is affine with linear coefficient
3^k / 2^n ≠ 1 (2^n = 3^k forces n = k = 0), so it has exactly one
fixed point in Q: x_0(s, d) := d·rho(s) / (2^n − 3^k).

*Proof.* Set x_n = x_0 in (i) and solve; uniqueness is the affine map
having slope ≠ 1. ∎

## (iii) Realization: every parity vector is realized

For every s in {0, 1}^n and d in {+1, −1}, the point x_0(s, d) lies
in Q_odd, and its genuine parity-driven T_d-orbit has parity vector
exactly s and returns to x_0 after n steps. In particular EVERY
parity vector is realized by a rational T_d-cycle.

*Proof.* (a) 2^n − 3^k is odd, so x_0(s, d) is in Q_odd; the same
holds for every rotation: x_0(σ^j s, d) is in Q_odd.

(b) Let x_1 be the s-driven image of x_0(s, d). Driving x_1 by σs for
n steps retraces the same affine steps cyclically, so it returns to
x_1; by the uniqueness in (ii) applied to σs, x_1 = x_0(σs, d).
Inductively the j-th s-driven iterate equals x_0(σ^j s, d), which
lies in Q_odd by (a).

(c) An s-driven step out of x = p/q in Q_odd lands in Q_odd only when
the branch matches x's parity: if s_j = 0 the image is p/(2q), in
Q_odd iff p is even; if s_j = 1 the image is (3p + dq)/(2q), whose
numerator 3p + dq ≡ p + q ≡ p + 1 (mod 2) is odd iff p is even, so
the image is in Q_odd iff p is odd. By (b) every iterate IS in Q_odd,
so the driven branch matches the true parity at every step: the
parity-driven orbit follows s. ∎

## (iv) Integer cycles

The cycle of (iii) is integral iff (2^n − 3^k) divides rho(s) — then
all its elements are integers, being the T_d-iterates of the integer
x_0(s, d), and T_d maps integers to integers —
and conversely every integer T_d-cycle arises as x_0(s, d) from its
own parity vector, by the uniqueness in (ii). Fixtures: s = (1, 0),
d = +1 gives 1; the −1, −5, −17 cycles and their d = −1 mirrors
through 1, 5, 17 all reproduce their start values;
rho(s_{−17}) = 17·(3^7 − 2^11), the −17 cycle having 3^k > 2^n —
the sign that makes negatives work.

## (v) Product form and pinch

Let a T_{+1}-cycle of positive integers have n steps, k odd steps,
minimum element x_min. Then 2^n = prod over odd steps (3 + 1/x_j),
and 3^k < 2^n ≤ (3 + 1/x_min)^k (k ≥ 1), with right-hand equality iff
every odd-step element equals 1, i.e. the orbit is the trivial cycle
1 → 2 → 1 traversed n/2 times (s a cyclic rotation of repeated
(1, 0)-blocks; the minimal-period case is n = 2, k = 1 with 4 ≤ 4 —
the framework admits non-minimal periods, e.g. s = (1, 0, 1, 0) with
2^4 = (3 + 1)^2, so equality does not force k = 1).

*Proof.* The cycle product of x_{j+1}/x_j is 1; each even step
contributes 1/2 exactly, each odd step ((3x_j + 1)/2)/x_j =
(3 + 1/x_j)/2. Rearranging the 2^{−n} factor gives the product form.
Positivity of every x_j makes each factor > 3; x_j ≥ x_min ≥ 1 bounds
each factor by 3 + 1/x_min, with equality in the product iff every
odd element equals x_min — and then x_min = 1: all odd elements equal
to a common x means each odd step returns (3x + 1)/2^a = x, a the
number of halvings from that odd element to the next (the odd step's
own included), so x | 1, forcing x = 1 (and a = 2). ∎

For a T_{+1}-cycle of negative integers every element is ≤ −1, so
3 + 1/x_j lies in [2, 3) and 2^n < 3^k. By the negation symmetry this
is the cousin pinch: positive T_{−1}-cycles satisfy 2^n < 3^k
(fixture: the 17-cycle has (n, k) = (11, 7), 2^11 = 2048 < 2187 =
3^7). Any exclusion mechanism whose inequality would ALSO contradict
2^n < 3^k data on the cousin side proves too much and is refuted.

## (vi) Exact verification-floor dead test

Floor hypothesis H(V): every positive integer ≤ V contains 1 in its
T_{+1}-orbit. Claim: under H(V), there is no nontrivial positive
integer T_{+1}-cycle with n steps and k odd steps whenever
(3V + 1)^k ≤ V^k 2^n (exact integers). Moreover deadness at (n, k)
implies deadness at (n', k) for all n' ≥ n, and every n < n_min(k) :=
min{n : 2^n > 3^k} is dead unconditionally (part (v)'s left
inequality), so the single test at (n_min(k), k) decides the whole
column k.

*Proof.* A nontrivial cycle does not contain 1 (the cycle through 1
is 1 → 2 → 1, the trivial one). If some element were ≤ V, its orbit —
forever inside the cycle — would never reach 1, contradicting H(V);
hence x_min > V, so 1/x_min < 1/V and by (v)
2^n ≤ (3 + 1/x_min)^k < (3 + 1/V)^k = (3V + 1)^k / V^k, i.e.
V^k 2^n < (3V + 1)^k. Contrapositive: (3V + 1)^k ≤ V^k 2^n kills the
cycle. Monotonicity in n is 2^{n'} ≥ 2^n. ∎

Log form (the certified fast path): dead iff
n ≥ k·log_2(3 + 1/V) = k·(θ + log_2(1 + 1/(3V))), θ = log_2 3. The
transcendental right side is replaced by the certified rational upper
bound θ_hi + 1/(3V·ln2_lo) (from ln(1 + t) ≤ t), so "interval-dead"
implies dead; ambiguous cases fall back to the exact integer test
verbatim. Certified bounds on θ come from the shared enclosure; the
ln 2 lower bound from the exact series ln 2 = sum 1/(i 2^i).

## (vii) C ↔ T bridge

Contracting each odd step x → 3x + d → (3x + d)/2 (the value 3x + d
is even since x is odd) is a bijection between C_d-cycles and
T_d-cycles on nonzero integers. A C-cycle with K odd and E even
elements (length N = K + E) corresponds to a T-cycle with k = K odd
steps and n = E total steps, so N = n + k and K = k. Element sets:
T-elements = C-elements minus the K intermediates {3x + d : x an odd
element}. For POSITIVE cycles the minimum element is the same on both
sides (the min is odd — an even min would halve to a smaller
element — and every intermediate 3x + d exceeds x, so removing
intermediates cannot change the min). For NEGATIVE cycles the C-min
can be an intermediate and the two mins differ: in the −17 cycle the
T-min is −136 but the C-min is 3·(−91) + 1 = −272. Published bounds
must be routed through N = n + k with the map named before
comparison.

*Proof.* Forward: in a C-cycle every odd element is immediately
followed by its even successor 3x + d, whose own successor is
(3x + d)/2; replacing each such pair by the single T-odd-step and
keeping the remaining even steps verbatim yields a valid T-orbit
through the non-intermediate elements, closing where the C-cycle
closes. Backward: expand each T-odd-step by inserting 3x + d. The two
constructions are mutually inverse. Step counts: each of the K odd
C-steps merges with the even C-step out of its intermediate, giving K
odd T-steps and consuming K of the E even C-steps; the remaining
E − K even C-steps survive verbatim, so n = K + (E − K) = E and
N = K + E = n + k.

Minimality transfers both ways. Expansion direction: suppose the
expansion of a minimal-period T-cycle visited some value twice. The
surviving elements are pairwise distinct (they are the T-cycle's own
elements, distinct by minimality), and two inserted intermediates
3x + d = 3x' + d force x = x'; so the only possible collision is
between an inserted intermediate 3x + d and a surviving element z.
But then, applying T to both descriptions of that value: the
colliding value z = 3x + d is even (x is odd), so T(z) = z/2 =
(3x + d)/2 = T(x), and z ≠ x since z is even while x is odd. T
restricted to a cycle is a cyclic permutation, hence injective, and
T(z) = T(x) with z ≠ x is a contradiction. So the
expansion visits pairwise-distinct values and is a minimal-period
C-cycle, and N = n + k never counts a repeated traversal. Contraction
direction: the T-elements are a subset of the C-elements, so a
minimal (pairwise-distinct) C-cycle contracts to a pairwise-distinct,
hence minimal, T-cycle. Trivial maps to trivial: {1, 4, 2} ↔ {1, 2}.
∎

*Provenance note.* In the prior development of this package, the
minimality-transfer argument above was the one step whose text was
supplied by the verifying party after the verification pin (author
and sole checker coinciding for that step). The argument here is
re-derived from scratch; the collision case analysis (surviving
vs. inserted, parity separation of z and x, injectivity of T on a
cycle) is written out in full precisely because this step carries
that history.

## Master corollary (what the dead-test sweep certifies)

Under H(V): a nontrivial positive C_{+1}-cycle with K odd elements
and length N exists only if (3V + 1)^K > V^K 2^{N−K}. Writing
n = N − K for the T-length: n < n_min(K) is unconditionally dead, and
whenever K·eps_V < 1 (eps_V := log_2(1 + 1/(3V)); this holds for all
K < 1/eps_V ≈ 6.1·10^20 at V = 2^68) at most n = n_min(K) can pass
the pinch — the margin at n_min(K) + 1 exceeds 1 > K·eps_V — so the
single dead test at (n_min(K), K) decides the whole column K. The
evidence sweep applies this test to every K ≤ 10^5 (10^4 in quick mode)
and finds NO live K at either floor (V = 2^68 and 2^71).
