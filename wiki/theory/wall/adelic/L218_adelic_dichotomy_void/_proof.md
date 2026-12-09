---
name: theory/wall/adelic/L218_adelic_dichotomy_void/_proof
desc: |
  Proof of L218 (adelic dichotomy + certified void): the cycle
  equation with sign anchor, the exact 2-adic pinning (word class
  and parity word of xi_w), the 3-adic endpoint pinning, then
  Theorem-level dichotomy by the divisibility M | S_w - rhat_w
  Delta and one term-size split; the LTE ruler closes the local
  layer in closed form.
tags: []
sources: []
created: 2026-07-23T22:30:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/wall/adelic/L218_adelic_dichotomy_void/_proof

[[theory/wall/adelic/L218_adelic_dichotomy_void/_index|..]]

***

Notation as on the claim page: pointed word s_0 = 0 < ... < s_{K-1}
<= N - 1 at the cell (K, N); S_w = sum_{i<K} 3^{K-1-i} 2^{s_i};
Delta = 2^N - 3^K != 0; xi_w = S_w/Delta; M = 2^N 3^K;
B = 2^{N-K} 3^K / |Delta|.

**Step 0 (cycle equation).** Let x_0 lie in Q with odd denominator
and follow the word w for N steps (x_{t+1} = (3 x_t + 1)/2 at odd
positions t in {s_i}, x_{t+1} = x_t/2 else). Induction on the steps:
an odd step at position s_i contributes the additive term +1/2,
multiplied by 3 once for each later odd step and by 1/2 once for
each later step, i.e. 3^{K-1-i} 2^{s_i} / 2^N in total. Hence

    x_N = (3^K x_0 + S_w) / 2^N.                                 (1)

In particular x_N = x_0 (a formal N-cycle) iff x_0 (2^N - 3^K) =
S_w, i.e. iff x_0 = xi_w. Moreover:

(a) 1 <= S_w and S_w < 2^{N-K} 3^K, strictly: the positions are
strictly increasing with s_{K-1} <= N - 1, so s_i <= N - K + i and
S_w <= sum_i 3^{K-1-i} 2^{N-K+i} = 2^{N-K} (3^K - 2^K) <
2^{N-K} 3^K.

(b) S_w is odd (the i = 0 term is 3^{K-1} 2^0, odd; every other term
is even) and coprime to 3 (the i = K-1 term is 2^{s_{K-1}}, coprime
to 3; every other term is divisible by 3). Delta is odd (even minus
odd, N >= 1) and coprime to 3.

(c) sign(xi_w) = sign(Delta), since S_w > 0: positive cycle values
need 2^N > 3^K; negative values — the 3n-1 twin's cycles under the
negation conjugacy — need 2^N < 3^K.

Consequently (unit valuations) any integer solution x = xi_w has
v2(x) = v3(x) = 0: from S_w = x Delta with v2(S_w) = v3(S_w) =
v2(Delta) = v3(Delta) = 0. The arithmetic of the cycle equation
lives entirely at the archimedean place and the wild places.

**Step 1 (2-adic pinning).** Extend T to Z_2 (both branches are
2-adically continuous). For x != y in Z_2 with v2(x - y) = j >= 1:
x and y share parity, and one step gives T(x) - T(y) = 3(x - y)/2 or
(x - y)/2 — either way the valuation drops by exactly one (3 is a
unit). Iterating: the parities of the orbits agree at steps
0, ..., j-1 and differ at step j. Hence for all x != y in Z_2

    v2(x - y) = (parity-word agreement length of x and y),      (2)

the 2-adic isometry of the parity-word map (Bernstein–Lagarias; the
halo law of [[theory/wall/adelic/L219_halo_law/_index|L219]] is its
packaged form, and (2) is the special case of that law along its own
proof). Two consequences for the pointed word w:

(i) The set of x in Z_2 whose first N parities spell w is exactly
one residue class mod 2^N. Existence and uniqueness of the class by
an affine bit-by-bit lift: with T^t(x) = (3^{kappa(t)} x + C_t)/2^t
(where kappa(t) counts odd positions below t and C_{t+1} = 3 C_t +
2^t at odd positions, C_{t+1} = C_t else, ending at C_N = S_w), the
parity requirement at step t is one linear congruence on the t-th
bit with odd leading unit 3^{kappa(t)} — exactly one lift per bit. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

(ii) xi_w lies in Z_2, its parity word is exactly w^infinity, and

    xi_w == S_w Delta^{-1}   (mod 2^N).                          (3)

For (ii): the nested classes of w, w w, w w w, ... intersect in a
single point z of Z_2 with parity word w^infinity; T^N(z) has the
same word, so by injectivity of the word map (isometry (2)) T^N(z) =
z; by (1) the unique fixed point of x -> (3^K x + S_w)/2^N in Q_2 is
S_w/Delta, so z = xi_w; its N-truncation is its class, giving (3).

**Step 2 (3-adic pinning).** Let y, y' in Z_3 both formally follow
the branches of w (parity plays no role in Z_3). Differences
propagate through (1) with the x_0-coefficient 3^K/2^N:
y_N - y'_N = 3^K (y - y')/2^N, so v3(y_N - y'_N) = K + v3(y - y')
(2 is a 3-adic unit) — the word forgets the start 3-adically at rate
exactly 3^{-K} — and reading (1) mod 3^K with the 3^K y_0 term dead:

    y_N == S_w 2^{-N}   (mod 3^K)   for EVERY start y in Z_3.    (4)

For a cycle (y_N = y_0 = xi_w) this equals xi_w == S_w Delta^{-1}
(mod 3^K), since Delta == 2^N (mod 3^K).

**Step 3 (the dichotomy).** r_w = CRT of the two right-hand classes
of (3) and (4) in [0, M); rhat_w its balanced lift. Set

    A := S_w - rhat_w Delta  (an integer).

By (3), xi_w == rhat_w (mod 2^N), and Delta is a 2-adic unit, so
v2(A) = v2(Delta (xi_w - rhat_w)) = v2(xi_w - rhat_w) >= N. By (4)
and Delta == 2^N (mod 3^K), likewise v3(A) >= K. Hence M | A.

If |rhat_w| <= B: |A| <= S_w + |rhat_w| |Delta| < 2^{N-K} 3^K +
2^{N-K} 3^K = 2^{N-K+1} 3^K <= M, strict throughout by Step 0(a)
and K >= 1. An integer multiple of M smaller than M in absolute
value is zero: A = 0, so xi_w = rhat_w is an integer, nonzero (S_w
>= 1), of sign sign(Delta) by Step 0(c); its orbit follows w and
closes in N steps by Step 1(ii) + (1). Conversely every T-cycle on
Z \ {0} with K odd steps among N steps, read from an odd element x,
satisfies x = xi_w for its pointed word (by (1)); then |x| =
S_w/|Delta| < B by Step 0(a), and x == rhat_w (mod M) with both in
(-M/2, M/2] (B <= M/2 always), so rhat_w = x.

If A != 0: |A| >= M, so |xi_w - rhat_w| = |A|/|Delta| >= M/|Delta|,
and |rhat_w| >= |A|/|Delta| - |xi_w| >= (M - S_w)/|Delta| >
(M - 2^{N-K} 3^K)/|Delta| = (2^K - 1) 2^{N-K} 3^K/|Delta| =
(2^K - 1) B, using Step 0(a) again. In this branch no cycle has
word w: a cycle would force A = 0 by the converse just proved.

The two branches are exclusive and exhaustive (A = 0 iff |rhat_w|
<= B, by the two displays), which is the dichotomy; and since every
word lands either at |rhat_w| <= B or at |rhat_w| > (2^K - 1) B,
the interval (B, (2^K - 1) B) contains no |rhat_w| at all — the
certified void of relative width 2^K - 1. At K = 1 the interval is
empty (width factor 2^1 - 1 = 1) and the void assertion is vacuous;
the dichotomy itself is unaffected. QED (i), (ii).

**Step 4 (the places, exactly).** Clause (iii) is a reading of the
proof. The 2-adic and 3-adic inputs are the identities (3) and (4):
the FULL local expansions of xi_w at 2 and at 3 are word-determined
— not estimated — and together they realize the modulus M = 2^N 3^K,
the largest modulus the two S-unit primes can furnish at exponents
(K, N). The archimedean place enters exactly once, in Step 0(a)'s
term-size bound S_w < 2^{N-K} 3^K — a term-counting inequality with
no transcendence content. No lower bound on |Lambda| = |N ln 2 -
K ln 3|, of any strength, is consumed anywhere: the frame never
needs Lambda bounded below. QED (iii).

**The LTE ruler (closed-form local layer).** What makes (3) and (4)
identities available in closed form: v2(3^n - 1) = 1 for n odd and
v2(n) + 2 for n even; v2(3^n + 1) = 2 for n odd and 1 for n even;
v3(2^n - 1) = 1 + v3(n) for n even and 0 for n odd (proofs: mod 8,
3^n lies in {3, 1}; factor 3^{2u} - 1 = (3^u - 1)(3^u + 1) and
induct; the v3 case from 2^n == (-1)^n mod 3 and 4^u - 1). These
give ord_{2^k}(3) = 2^{k-2} for k >= 3 and <3> = {units == 1, 3
mod 8}: the discrete-logarithm structure at 2 and 3 is completely
explicit for this family, which is why no 2-adic or 3-adic
linear-forms bound is ever needed here.

**Word repulsion (corollary, as on the claim page).** Two distinct
cycles at the same (K, N), min-pointed with minima x != x': both
are integers whose parity words are their min-pointed cycle words,
so by the isometry (2), v2(x - x') is the agreement length of those
words; and 2^{v2(x - x')} <= |x - x'| <= 2 max(|x|, |x'|) bounds the
agreement by log2(2 max(|x|, |x'|)). QED.
