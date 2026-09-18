---
name: theory/g1_tower/L521_lock_pinch_package/_proof
desc: |
  Complete proofs of the lock-pinch package: the window identity by
  one telescoping product, then clauses (a), (b) (both routes), (c),
  (d) with [d1]/[d2], and (e) as short exact-arithmetic
  compositions of the identity, the depth-value lock, and the Phi
  pd-compare. Conventions as in the claim statement.
tags: []
sources: []
created: 2026-07-23T22:05:00Z
updated: 2026-09-18T21:05:00Z
---

# theory/g1_tower/L521_lock_pinch_package/_proof

[[theory/g1_tower/L521_lock_pinch_package/_index|..]]

***

Conventions as in the claim statement: T(x) = (3x+1)/2 for odd x,
x/2 for even; v(x) = v_2(x+1); L3 = log2(3); window [s, s+N] along
a T-orbit of positive integers x_s, ..., x_{s+N}; O = number of odd
steps in [s, s+N); eta~_N = sum over window odd steps of
log2(1 + 1/(3 x_j)); C_s = log2 x_s + 1 - v(x_s);
Phi_pd(x) = x^24 2^(15 v(x)).

## The LOCK

For every positive integer x, 2^{v(x)} divides x + 1 by the
definition v(x) = v_2(x + 1), so 2^{v(x)} <= x + 1, with equality
iff x + 1 is exactly a power of two, i.e. x = 2^{v(x)} - 1.
Equivalently v(x) <= log2(x + 1) <= log2 x + 1 (the last step since
x + 1 <= 2x for x >= 1). In particular C_s >= 0 for every start.

## The IDENTITY

Per step, x_{j+1}/x_j = (3 x_j + 1)/(2 x_j) at an odd step and 1/2
at an even step. Multiplying over the N steps of the window,

x_{s+N}/x_s = 2^{-N} prod_{odd j} (3 x_j + 1)/x_j,

and clearing denominators (multiply through by 2^N prod_{odd j}
3 x_j = 2^N 3^O prod_{odd j} x_j):

x_{s+N} 2^N prod_{odd j}(3 x_j) = x_s 3^O prod_{odd j}(3 x_j + 1).

All quantities are positive integers; the identity is exact. Its
log form, used repeatedly below:

log2 x_{s+N} - log2 x_s = O L3 - N + eta~_N.

## Clause (a): anchored density floor

Assume every odd point of the window is >= B. From the IDENTITY and
x_{s+N} >= 1,

2^N prod(3 x_j) <= x_s 3^O prod(3 x_j + 1),

so 2^N <= x_s 3^O prod(1 + 1/(3 x_j)) <= x_s 3^O (1 + 1/(3B))^O =
x_s ((3B + 1)/B)^O, i.e. B^O 2^N <= x_s (3B + 1)^O. Taking log2 and
dividing by N gives O/N >= (1 - (log2 x_s)/N) / log2((3B+1)/B) =
delta*_B (1 - (log2 x_s)/N). Since (3B+1)/B > 3 strictly,
log2((3B+1)/B) > L3 and delta*_B < 1/L3 strictly for every B, and
(3B+1)/B decreases to 3 as B grows, so eps_B = 1/L3 - delta*_B
decreases to 0. QED (a).

## Clause (b): dip finiteness on divergent orbits

Fix the anchor s and a rational eps > 0. Call N a dip length if
O/N <= 1/L3 - eps for the window [s, s+N].

**Route 1 (the explicit bound).** The IDENTITY's log form with
x_{s+N} >= 1 gives O L3 >= N - log2 x_s - eta~_N. A dip has
O L3 <= N - eps L3 N. Combining, eps L3 N <= log2 x_s + eta~_N, so

N <= (log2 x_s + eta~_N) / (eps L3).

On a divergent orbit eta~_N = O(log N) (consumed: L63(ii) -- the
odd points are eventually large, so the sum of log2(1 + 1/(3 x_j))
over any N-window grows at most logarithmically), so the bound
forces N = O(log N): the dip set is finite. QED.

**Route 2 (from (a) alone; no eta~ input).** Given eps, choose B
with eps_B < eps (possible since eps_B -> 0). A divergent orbit is
unbounded, and unbounded T-orbits diverge (consumed: L29(i)); in
particular only finitely many orbit points are odd and < B. Re-take
the anchor past the last of them, so every window odd point is
>= B. A dip then satisfies, by (a),

delta*_B (1 - (log2 x_s)/N) <= O/N <= 1/L3 - eps,

so 1 - (log2 x_s)/N <= (1/L3 - eps) log2((3B+1)/B), and since
eps > eps_B makes the right side strictly less than 1,

N <= (log2 x_s) / (1 - (1/L3 - eps) log2((3B+1)/B)).

Finitely many dips from the shifted anchor s' = s + m. The
transfer back to the original anchor is an eps shift, not a count
of the windows crossing the shift (every window from s longer than
m crosses it): choose eps' with eps_B < eps' < eps. A dip from s
of length m + N' has at most (1/L3 - eps)(m + N') odd steps, so
its tail [s', s' + N'] has
O'/N' <= 1/L3 - eps + (1/L3 - eps) m/N' <= 1/L3 - eps' once
N' >= (1/L3 - eps) m/(eps - eps'): every long enough dip from s is
an eps'-dip from s', and the display above at eps' in place of
eps (valid since eps' > eps_B, with x_{s'} for the anchor value)
allows finitely many of those; the shorter dips from s are
finitely many outright. QED (b).

**Necessity of the divergence hypothesis.** On a convergent orbit
the tail is the trivial cycle 1 -> 2 -> 1 at odd density 1/2, so
the anchored density tends to 1/2 < 1/L3 and EVERY eps <
1/L3 - 1/2 has an infinite (cofinite) dip set. The committed
witness realizes this concretely: from x_s = 2^20 - 1 the full
250-step prefix is already an eps = 1/10 dip whose minimum odd
point is 1 (the orbit has reached the cycle) -- verified in the
evidence (LP4).

## Clause (c): corollary

Immediate from (b): any tower carrier that presents, from a fixed
anchor on a divergent orbit, density-deficient windows at some
fixed eps > 0 of unbounded length is contradicted -- each such
inventory is finite. What no clause here constrains is depth
divergence at anchored density >= 1/L3 - o(1): the DEEP-TOP face.
QED (c).

## Clause (d): funded-window value floor and the fence

Write k = s + N, v_s = v(x_s), v_k = v(x_k). Phi-funded means
Phi_pd(x_k) >= Phi_pd(x_s), i.e. x_k^24 2^{15 v_k} >=
x_s^24 2^{15 v_s}. The LOCK gives 2^{15 v_k} <= (x_k + 1)^15, so

x_k^24 (x_k + 1)^15 >= x_k^24 2^{15 v_k} >= x_s^24 2^{15 v_s}.

Taking log2 and using log2 x_k <= log2(x_k + 1):
39 log2(x_k + 1) >= 24 log2 x_s + 15 v_s = 24 R_M(x_s) with
R_M = log2 x + (5/8) v, so log2(x_k + 1) >= (8/13) R_M(x_s).

For the drop form, write Delta = log2 x_k - log2 x_s and
Delta v = v_k - v_s. The funding compare in logs is
24 Delta + 15 Delta v >= 0, and the LOCK at the endpoint gives
v_k <= log2 x_k + 1, i.e. Delta v <= Delta + C_s. If Delta < 0 then
24 Delta >= -15 Delta v >= -15 (Delta + C_s), so 39 Delta >=
-15 C_s and Delta >= -(5/13) C_s (and if Delta >= 0 the bound is
trivial). Uniform in N. QED (d).

**[d1].** At a fixed anchor s* that is a pd time of minimal Phi_pd
among the orbit's pd times, every later pd time k has
Phi_pd(x_k) >= Phi_pd(x_{s*}) by minimality, so [s*, k] is funded
and the floor applies at every k. QED [d1].

**[d2].** For a funded window that is also an eps-dip, chain the
drop bound with the IDENTITY's log form:
-(5/13) C_s <= Delta = O L3 - N + eta~_N <= -eps L3 N + eta~_N,
so eps L3 N <= (5/13) C_s + eta~_N and

N <= ((5/13) C_s + eta~_N) / (eps L3).

Reading the same inequality as a price: C_s >= (13/5)(eps L3 N -
eta~_N) -- up to the eta~ term, a funded eps-deficit window of
length N requires ~ (13/5) eps L3 N bits of C_s = log2 x_s + 1 -
v(x_s) banked at its own start. The per-arrival cost is the LOCK
itself: reaching depth v at a checkpoint means x + 1 is divisible
by 2^v, so x >= 2^v - 1 -- the value is banked before the arrival.
QED [d2].

## Clause (e): depth-rate ceiling

The LOCK at the endpoint, 2^{v(x_{s+N})} <= x_{s+N} + 1 <=
2 x_{s+N}, multiplied into the IDENTITY:

2^{v(x_{s+N}) + N} prod(3 x_j) <= 2 x_{s+N} 2^N prod(3 x_j)
= 2 x_s 3^O prod(3 x_j + 1).

Log form: v(x_{s+N}) <= 1 + log2 x_s + O L3 - N + eta~_N; since
v_s >= 0 and O <= N,

Delta v <= C_s + (L3 - 1) N + eta~_N,

and at window density exactly delta (O = delta N) the same display
reads Delta v <= C_s + (delta L3 - 1) N + eta~_N. L3 - 1 < 2/3 is
the certificate 3 L3 < 5, i.e. 3^3 < 2^5. Linear depth growth
Delta v >= rho N at rate rho > 0 forces delta L3 - 1 >= rho - o(1),
i.e. sustained density >= (1 + rho)/L3. The ceiling is additive to
the pd-anchored combinatorial cap 3 Delta v <= 2N: at short N the
C_s term makes this leg weaker; at scale L3 - 1 ~ 0.585 is strictly
tighter than 2/3 ~ 0.667 (display decimals). QED (e).
