---
name: theory/g0_cycles/L575_corner_deviation_gap_fence/_proof
desc: |
  Proof of L575: the letter and run laws from L45's drop identity,
  the exact first-carry identity, the closed-form element bound
  after m deviations, the corner caps by integer comparison, the
  design fence, and the record of the superseded iterated bound.
tags: []
sources: []
created: 2026-07-29T13:37:02Z
updated: 2026-10-07T20:26:45Z
---

# theory/g0_cycles/L575_corner_deviation_gap_fence/_proof

[[theory/g0_cycles/L575_corner_deviation_gap_fence/_index|..]]

***

Candidate proof, in the statement's notation. Throughout, x_1 = n is the cycle
minimum, x_{i+1} = (3 x_i + 1)/2^{a_i} the odd orbit, and the word is
the orbit's own letter sequence -- the observation the whole fence
rests on.

## 1. The letter and run laws

For odd x: x = 4k+3 gives 3x+1 = 2(6k+5), so v_2(3x+1) = 1; x = 4k+1
gives 3x+1 = 4(3k+1), so v_2(3x+1) >= 2. Hence a_i = 1 iff
x_i == 3 (mod 4). If v_2(x+1) = k >= 2, write x = 2^k m - 1 (m odd):
(3x+1)/2 = 3*2^{k-1} m - 1, so the letter is 1 and the successor has
v_2(.+1) = k-1; induction down to v_2(.+1) = 1, where x == 1 (mod 4)
and the letter is >= 2. So exactly k-1 letters equal to 1 precede the
next deviation. These are [[theory/wall/foundations/L45_depth2_reentry_forcing/_index|L45]]'s
drop identity (t(n) = v_2(n+1); t >= 2 steps are the v = 1 spine
steps) read in word-position form. Consequently s_1 = v_2(n+1), and
s_{m+1} - s_m = v_2(x_{s_m + 1} + 1) for every m >= 1.

The conditional cell form is separate from the unconditional orbit
law. At a cell (K,A), let t=v_2(n+1) and suppose explicitly that
t<A. Since n is odd, the two terms in

    n Delta - 3^K = n 2^A - (n+1)3^K

have distinct 2-adic valuations A and t. Their difference therefore
has valuation t, proving
v_2(n Delta - 3^K)=v_2(n+1). Equivalently, the required valuation
condition is 2^A not dividing n+1. The size inequality n+1<2^A is a
convenient sufficient condition, not a logically equivalent one.
(This is the bridge between the fence and the floor-adic mechanism of
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369]]: the "2-adic decoder"
of a window integer is the Syracuse orbit itself.)

## 2. The exact first carry

With no deviation before level t = s_1, the partial sums are
c_j = j, so the carry after t steps is exactly
rho_t = sum_{j=0}^{t-1} 3^{t-1-j} 2^j = 3^t - 2^t, giving

    x_{t+1} = (3^t n + 3^t - 2^t) / 2^{t + d_t} = (3^t (n+1) - 2^t) / 2^{t + d_t}

with d_t = a_t - 1 >= 1; d_t = 1 is the weakest case.

## 3. The element bound after m deviations

Write c_j = j + d_j with d_j the accumulated excess (nondecreasing,
d_{s_m} >= m after m deviations, total d at the cut). Then

    rho_s = sum_{j<s} 3^{s-1-j} 2^{c_j} <= 2^d sum_{j<s} 3^{s-1-j} 2^j
          = 2^d (3^s - 2^s),

so

    x_{s+1} = (3^s n + rho_s) / 2^{s+d}
            <= 3^s n / 2^{s+d} + (3^s - 2^s)/2^s
            <  3^s (n + 2^m) / 2^{s+m}        (using d >= m).

## 4. The corner caps, by integer comparison

A gap of size k demands 2^k | (x+1), hence 2^k <= x + 1. At the
corner, t_0 < n <= X* and X* + 1 < 2^74 < 2^A. Thus the conditional
cell translation applies.

- **s_1 <= 72, with equality pinning one integer:**
  2^73 = 9444732965739290427392 < t_0 < X* < 2^74 =
  18889465931478580854784, so the window of integers [t_0+1, X*] is a
  strict sub-octave. Suppose v_2(n+1) = 73. Then n+1 = u*2^73 with u
  odd; u = 1 gives n+1 = 2^73 < t_0+1, and u >= 3 gives n+1 >=
  3*2^73 = 28334198897217871282176 > X*+1 — both contradict
  n in [t_0+1, X*], and v_2(n+1) > 73 is worse. If v_2(n+1) = 72 then
  n+1 = u*2^72 with u odd and u*2^72 in [t_0+2, X*+1], which forces
  u = 3, i.e. n = 3*2^72 - 1 = 14167099448608935641087. The window
  floor t_0 < n is load-bearing here (without it, n+1 = 2^73 is
  admissible and s_1 = 73 survives); the same arithmetic in census
  language is the return_time_census_path CLOSE brick's h >= 73
  emptiness, the in-tree co-discovery.

- **s_2 given s_1 = t:** from step 2,
  2^{s_2 - t} <= x_{t+1} + 1 <= (3^t (X*+1) + 2^t)/2^{t+1}, i.e.
  2^{s_2 + 1} <= 3^t (X*+1) + 2^t. The cap is maximized at t = 26
  among t <= 26, where it equals 114
  (2^115 <= 3^26 (X*+1) + 2^26 < 2^116);
  over all t <= 72 it is maximized at t = 72, where it equals 186.
  Reaching s_2 >= 150 needs 2^{151} <= 3^t (X*+1) + 2^t, i.e.
  t >= 49.
- **Comb spacing:** for a word with m = 2 deviations below its comb
  (L573's shape: levels t, then r = s_2, then the comb r + jh), the
  gap cap at s = r <= 114 from step 3 is
  2^{h + r + 2} <= 3^r (X* + 4) + 2^{r+2}, maximized at r = 114,
  where h <= 138. With t in [2,26], r in [max(16, t+2), 114]
  (2397 pairs) and h in [2,138] (137 values), at most
  2397 * 137 = 328389 sparse-comb triples are candidate-relevant --
  an over-count by construction (the per-(t, r) caps are below the
  uniform ones), which is the safe direction for a vacuity claim.

Combining step 3 with 2^k<=x+1 gives the exact necessary comparison

    2^{s_{m+1}+m}
      < 3^{s_m}(X*+2^m)+2^{s_m+m}.

This is the design fence stated in (iii). The tempting shorter
expression with log_2(X*) alone drops the positive 2^m and +1 terms
and is not used. The evidence certifies every displayed numerical cap
by the exact integer comparison, never by a float.

## 5. The design fence

If a family's stated level pattern violates any cap in (i)-(ii), then
no candidate word (min-rotation word of a hypothetical corner cycle
with minimum in the window) has that pattern, by steps 1-4: the
pattern demands a gap larger than the orbit element at that point can
supply. The family may still contain astronomically many WORDS -- the
caps constrain candidates, not words -- which is exactly why a word
count is not a progress metric on this ground.

## The superseded iterated bound (kept as an obstruction record)

A tempting "simpler" cap iterates all-ascent steps
b <- (3b+1)/2 for s_m - 1 steps and divides by 2^m once at the end.
That quantity is NOT an upper bound on x_{s_m + 1}: dividing late
loses the undivided +1 carries -- for c > 1,
step(x/c) - step(x)/c = (1 - 1/c)/2 > 0, so the true orbit (which
divides early, at the deviations) runs strictly above the estimate.
Witness (evidence leg 2): n = 3, s = 6, m = 5 -- the true element is
1, the "bound" is 940/1024. At the corner the iterated form yields
h <= 137 and 325992 relevant triples: an under-cap that would claim
vacuity the tree has not proved. The closed form of step 3 is the
rigorous one; its caps (114 / 186 / 49 / 138 / 328389) are the
constants of record.
