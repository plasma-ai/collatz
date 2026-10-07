---
name: theory/g2_divergence/b2/L433_tao_grade_axioms/_proof
desc: |
  Proof of L433 (Tao-grade axioms): induction on the word for the
  composition algebra, reduction mod 3^m for stabilization, linearity
  of the fold for beta-scaling and non-unit collapse, one-step drift
  descent for gap totality, Abel summation against Ax1 for the
  log-density bracket, and a mod-3 evaluation of the fold for unit
  support.
tags: []
sources: []
created: 2026-07-23T22:14:27Z
updated: 2026-10-07T20:11:06Z
---

# theory/g2_divergence/b2/L433_tao_grade_axioms/_proof

***

Throughout, S = (X, T, s, pi, theta) is a member of A+ with constants
(C0, C1, C2, C4) and unit offset beta, per the claim statement. All
divisions by powers of 2 are exact in Z_3 (2 is a unit). Words act on
the left: V_k(x) = (pi(x), ..., pi(T^{k-1} x)).

## Conservativity

Ax5 at m = 0 reads: for all N >= 4, 1 <= k <= (1/2) log2 N, w in
{0,1}^k, |count(w, N) - N 2^(-k)| <= C4 N^(1/2) -- Ax3 verbatim with
C2 = C4 (Z/3^0 is the one-point group, so the box condition is empty
and count(w, c, N) = count(w, N)). Hence every (X, T, s, pi, theta)
in A+ has (X, T, s, pi) in A, and every consequence of Ax1-Ax3 holds
in A+ with the same constants.

## (L1) Composition and stabilization

**Composition (C)/(R).** Claim: for every x and k >= 0, writing
w = V_k(x) with a ones at 0-indexed positions i_1 < ... < i_a,

    theta(T^k x) = (3^a theta(x) + R_w(beta)) / 2^k,        (C)
    R_w(beta) = beta * sum_{t=1..a} 3^(a-t) 2^(i_t).        (R)

Induction on k. Base k = 0: theta(x) = (1 * theta(x) + 0)/1, and the
empty word has a = 0, R = 0. Step: assume (C)/(R) for the length-k
prefix, with accumulator (A, R) = (3^a, R_w(beta)).

- If pi(T^k x) = 0: theta(T^{k+1} x) = theta(T^k x)/2 =
  (A theta(x) + R)/2^{k+1}. No new one; A and R are unchanged and the
  exponent rises by one -- matching (R), since no i_t changes and no
  summand is added.
- If pi(T^k x) = 1: theta(T^{k+1} x) = (3 theta(T^k x) + beta)/2 =
  (3 A theta(x) + 3 R + beta 2^k)/2^{k+1}. The one at position k
  enters with coefficient beta 2^k = beta 3^0 2^{i_{a+1}} (it is now
  the LAST one, exponent 3^((a+1)-(a+1)) = 1), and each earlier
  summand beta 3^(a-t) 2^(i_t) gains a factor 3, becoming
  beta 3^((a+1)-t) 2^(i_t) -- exactly (R) for the extended word.

**Stabilization (S).** Suppose a >= m and reduce (C) mod 3^m. The
term 3^a theta(x) vanishes (a >= m). In (R), the t-th summand carries
3^(a-t), which vanishes mod 3^m iff a - t >= m; the survivors are
exactly t > a - m, the last m ones. Substituting t = a - u
(u = 0..m-1) and dividing by the unit 2^k:

    theta_m(T^k x) = beta * sum_{u=0..m-1} 3^u 2^(i_{a-u} - k)
                     mod 3^m.                                (S)

The right side depends only on the positions of the last m ones
relative to the end of the word -- equivalently on the last m
Syracuse gaps -- and not on theta(x) or the earlier word. QED.

## (L1b) Universality and beta-scaling of the offset functionals

For a gap tuple (g_1, ..., g_m) in Z_{>=1}^m, the defining word
u = 1 0^(g_1 - 1) 1 0^(g_2 - 1) ... 1 0^(g_m - 1) has exactly m ones,
so (S) applies with a = m from theta = 0: F_m^beta(g_1..g_m) is the
explicit expression (S), into which no system data enters --
F_m^beta is system-independent. Scaling: in (R), R_u(beta) = beta
R_u(1) (the coefficient of beta is a Z-linear form independent of
beta), and the fold from theta = 0 is R_u(beta) 2^(-k) mod 3^m;
hence F_m^beta = beta F_m^1 pointwise in Z/3^m. QED.

## (L1c) Non-unit collapse

If 3 | beta, then by L1b every value F_m^beta(g) = beta F_m^1(g) lies
in 3 Z/3^m. For m >= 1, a probability distribution P supported on
3 Z/3^m gives the complement (2/3 of the group, uniform mass 2/3)
probability 0, so TV(P, Unif(Z/3^m)) >= |P(3 Z/3^m) - 1/3| = 2/3 >=
1/3; at m = 0 the group Z/3^0 is trivial and the distance is 0. (The claim
states the floor 1/3; the support argument in fact gives 2/3 for the
collapsed case. The 1/3 floor is the form the downstream
non-uniformity corrections quote, where it is also the exact value of
the unit-supported laws' mod-3 skew.) QED.

## (L2) Syracuse-gap totality above the drift floor

Suppose the orbit of x visits {pi = 1} only finitely often: past some
time n_0, every step has pi = 0, so Ax2 gives
s(T^{n+1} x) <= s(T^n x)/2 + C1 for all n >= n_0. Whenever
s(T^n x) >= 2 C1 + 2, we get s(T^n x)/2 + C1 <= s(T^n x) - 1 (the
inequality s/2 + C1 <= s - 1 is equivalent to s >= 2 C1 + 2), so the
size strictly decreases. A Z_{>=1}-valued sequence cannot strictly
decrease forever, so some s(T^n x) <= 2 C1 + 1, and
inf_n s(T^n x) <= 2 C1 + 1. Contrapositive: any x with
inf_n s(T^n x) > 2 C1 + 1 takes infinitely many odd steps, so its
decomposition into Syracuse blocks (maximal runs 1 0^(g-1)) is an
infinite, well-defined gap sequence. QED.

## (L3) Log density is well defined

Write count(n) := #{x : s(x) <= n} and e_n := count(n) - n, so
|e_n| <= C0 n^(1/2) (Ax1). Abel summation with count(0) = 0:

    logcount(N) = sum_{x : s(x) <= N} 1/s(x)
                = sum_{n=1..N-1} count(n) (1/n - 1/(n+1)) + count(N)/N
                = sum_{n=1..N-1} count(n)/(n(n+1)) + count(N)/N.

Insert count(n) = n + e_n. The main term is
sum_{n=1..N-1} 1/(n+1) = H_N - 1 in [ln N - 1, ln N] (using
0 < H_N - ln N <= 1). The error term is bounded by
sum_{n>=1} C0 n^(1/2)/(n(n+1)) <= C0 sum_{n>=1} n^(-3/2) <= 3 C0
(since sum n^(-3/2) <= 1 + int_1^infty t^(-3/2) dt = 3). The boundary
term count(N)/N = 1 + e_N/N lies in [1 - C0, 1 + C0]. Summing the
three brackets: logcount(N) - ln N in [-4 C0, 4 C0 + 1].

Consequences: logcount(N)/ln N -> 1, so the log density of X exists
and equals 1. If A has finite total log measure
L := sum_{x in A} 1/s(x) < infinity, then the partial sums are <= L
and (1/ln N) sum_{x in A, s(x) <= N} 1/s(x) <= L/ln N -> 0: A has
log density 0. QED.

## (L5) Unit support

Let a >= 1 and reduce (C) mod 3: 3^a theta(x) == 0, and in (R) only
the t = a summand survives (all others carry a positive power of 3),
leaving R_w(beta) == beta 2^(i_a) mod 3. Hence
theta(T^k x) == beta 2^(i_a - k) mod 3, a unit times a power of the
unit 2 -- a unit of Z_3. For the one-step form: after an odd step,
theta(Tx) = (3 theta(x) + beta)/2 == beta 2^(-1) mod 3,
deterministically (independent of theta(x)). QED.

## Remarks

- L1's algebra consumes only Ax4; L2 only Ax2; L3 only Ax1; L5 only
  Ax4 and the unit clause. Ax5 is consumed by no derived lemma on
  this page -- it exists to feed the restart step of the Tao
  mechanism (see the consumption-map claim), and its m = 0 case is
  Ax3.
- The exactness of Ax4 is what makes (S) an identity rather than an
  approximation: any additive slack in the phase equation would
  accumulate through the fold and destroy the last-m-blocks
  stabilization that defines the offset functionals.
