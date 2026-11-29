---
name: theory/spine_potential/L27_schema_v1_impossibility/_proof
desc: |
  Proof of L27 (schema v1 impossibility): the trailing-ones
  mechanism (D1)-(D3), the two-part theorem (pointwise increase for
  every alpha, emptiness at alpha = 1), the real-alpha addendum, and
  the scope remarks (calibration, 2-adic reading, search redirect,
  mirror refutation).
tags: []
sources: []
created: 2026-07-23T12:35:00Z
updated: 2026-11-29T03:56:33Z
---

# theory/spine_potential/L27_schema_v1_impossibility/_proof

[[theory/spine_potential/L27_schema_v1_impossibility/_index|..]]

***

Conventions as in
[[theory/spine_potential/L25_reaching_one_equivalence/_index|L25]] and
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26]]; (B1), (B2) and
(C1)-(C5) refer to the block algebra and certificate conditions on
[[theory/spine_potential/L26_schema_v1_reduction/_proof|L26's proof page]]. For
odd n let t(n) denote the number of trailing 1-bits of n, so t(n) >= m
iff n = 2^m - 1 mod 2^{m+1} or higher -- equivalently n = -1 mod 2^m.
Throughout, v(n) = v2(3n + 1) is the block valuation of odd n.

## The trailing-ones mechanism

**(D1) Dichotomy.** For odd n: t(n) >= 2 iff n = 3 mod 4 iff v(n) = 1;
and t(n) = 1 iff n = 1 mod 4 iff v(n) >= 2.

*Proof.* The last two bits of n are 11 exactly when n = 3 mod 4. If
n = 3 mod 4 then 3n + 1 = 2 mod 4, so v(n) = 1; if n = 1 mod 4 then
3n + 1 = 0 mod 4, so v(n) >= 2. QED.

**(D2) Exact drop.** If odd n has t(n) = m >= 2, then v(n) = 1 and
t(Syr(n)) = m - 1 exactly.

*Proof.* t(n) = m means n = (2^m - 1) + 2^{m+1} u for some u >= 0. Then
3n + 1 = 2 * (3 * 2^{m-1} - 1 + 3 * 2^m u), and the second factor is odd
because m >= 2 makes 3 * 2^{m-1} even. So v(n) = 1 and
Syr(n) = 3 * 2^{m-1} - 1 + 3 * 2^m u = (2^{m-1} - 1) + 2^m (1 + 3u). The
bits of 2^{m-1} - 1 are ones in positions 0..m-2 and zero in position
m-1, and the remaining term only affects positions >= m; hence
t(Syr(n)) = m - 1 exactly. QED.

**(D3) Chains.** If t(n) = m >= 2, then the first m - 1 blocks of n all
have valuation 1, and t(Syr^i(n)) = m - i for i <= m - 1. Consequently,
for every d >= 2 the class -1 mod 2^d has determined window valuations
(1, 1, ..., 1) (d - 1 ones), and by (B2), over any L <= m - 1 blocks,
Syr^L(n) = (3^L n + rho_L) / 2^L with rho_L = 3^L - 2^L, so
Syr^L(n) / n > (3/2)^L.

*Proof.* Iterate (D2); the window claim for the class follows from (B1)
since every member n of -1 mod 2^d has t(n) >= d. With all v_i = 1 we
have s_{i-1} = i - 1, so rho_L = sum_{i=1..L} 3^{L-i} 2^{i-1} =
3^L - 2^L by the geometric sum; positivity of rho_L gives the ratio
bound. QED.

(All of (D1)-(D3) are machine-cross-checked by `evidence/main.py`:
dichotomy and exact drop exhaustively, chains and the affine form
symbolically.)

## The theorem

**Theorem.** Fix any rational alpha > 0, any tau >= 0, any gauge
gamma: odd residues mod 2^tau -> Q_{>0}, and any margin q < 1, and put
Phi(n) = n^alpha * gamma(n mod 2^tau).

(i) *Pointwise/amortized failure.* For every window length L >= 1 and
every odd n with t(n) >= L + max(tau, 1): Phi(Syr^L(n)) > Phi(n). Such n
exist in every class -1 mod 2^d beyond every threshold.

(ii) *No certificate.* No schema-v1 certificate (conditions (C1)-(C4) of
L26) exists whose potential is Phi with alpha = 1 -- for ANY finite
adaptive partition ("adaptive" means precisely a finite class list
satisfying (C1), depths free per class; history-dependent window
selection is NOT part of schema v1 and is not claimed killed -- the
straddle remark of
[[theory/spine_potential/L28_excursion_obstruction_105/_index|L28]] shows it
genuinely survives), any per-class
window lengths, any bounded-depth gauge, any margin. Degenerate depths
d <= 1 offer no loophole: the lone depth-1 class (1, 1) has zero
determined blocks, so (C2) fails directly.

**Proof.**

(i) Let m = t(n) >= L + max(tau, 1). By (D3) the first L blocks of n
have valuation 1 and Syr^L(n)/n > (3/2)^L > 1. Both endpoints have long
trailing-ones runs: t(n) = m >= tau, and by (D3)
t(Syr^L(n)) = m - L >= max(tau, 1) >= tau; any integer x with
t(x) >= tau satisfies x = -1 mod 2^tau, so for tau >= 1 both n and
Syr^L(n) are congruent to -1 mod 2^tau and the gauge factors are EQUAL;
for tau = 0 the gauge is constant. Hence
Phi(Syr^L(n))/Phi(n) = (Syr^L(n)/n)^alpha > 1. Integers with t(n) = m in
-1 mod 2^d exist beyond every bound whenever m >= d (e.g.
n = 2^m - 1 + 2^{m+1} u for any u >= 0).

(ii) Suppose a certificate satisfies (C1)-(C3). Its partition is finite;
let d* be its maximum class depth. By completeness (C1) some class
c = (r, d, L) contains n0 = 2^{d*+1} - 1, which has t(n0) = d* + 1 > d;
its residue then satisfies r = -1 mod 2^d. By (D3) the class's
determined window is all-ones, so s = L and, with (B2),
rho = 3^L - 2^L. The obligation coefficient of (C4) is
K = q * g_start * 2^L - 3^L * g_end. By (C3), d >= tau and d - L >= tau;
since r = -1 mod 2^d, the start residue mod 2^tau is -1; the endpoint
residue is -1 mod 2^{d-L} (iterate (B1) as in (D3)), hence -1 mod 2^tau
as well. So g_start = g_end = gamma(-1 mod 2^tau) > 0 and
K = gamma(-1 mod 2^tau) * (q * 2^L - 3^L) < 0 because
q < 1 < (3/2)^L. Condition (C4) fails. QED.

**Remark (real alpha).** The theorem is stated with rational alpha as
exact-arithmetic discipline (every machine-checked instance uses rational
data), but part (i) holds verbatim for EVERY real alpha > 0: the proof
derives Syr^L(n)/n > 1 with the gauge factors exactly equal, and for real
x > 1, alpha > 0 one has x^alpha = exp(alpha * log x) > 1. No other step
of (i) reads alpha. Part (ii) concerns alpha = 1 only, the potential form
pinned by L26's schema definition. This closes the gap between
exact-arithmetic discipline (rational) and the statement's "every
alpha > 0" (the intended scope); the machine checks remain rational-alpha
instances, as they must be.

## Scope, novelty, and consequences

- **What is killed, exactly.** Every potential of the form "size times a
  bounded-depth 2-adic local correction", under every finite
  adaptive-class certificate with per-class amortization windows of any
  lengths. This subsumes: pure size Phi = n (tau = 0), all weightings
  n^alpha, and all corrections that read only finitely many low bits of
  n. The kill is not "a search found nothing" -- the obligation set is
  infeasible, with the all-ones classes as the uniform witness family.
- **A shorter route to (ii).** A finite partition (C1) cannot satisfy (C2)
  at all: the class of -1/3 mod 2^D, D the largest depth, has no
  determined block. So no certificate exists whatever the gauge, the
  windows or the margin, and the same holds of any richer space that
  keeps (C1) and (C2). The graded review of L26 records the observation
  ([[theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_2/_index|L26's evidence/verify/refutation_review_2/]]).
  The proof of (ii) above does not use it: it fails (C4) on the all-ones
  classes, and part (i) is independent of it.
- **Calibration corollary.** At uniform shortcut depth k the same wall
  appears classically as the ascent classes with 3^a > 2^k (the residue
  classes mod 2^k whose determined windows multiply by more than they
  divide). The theorem strengthens that observation to adaptive
  partitions, amortized windows, and gauges: no rebalancing by depth,
  window length, or bounded-depth correction escapes the all-ones
  family.
- **The 2-adic reading.** T(-1) = -1 in Z_2: the all-ones point
  -1 = ...111 is a FIXED point of T, and the killer classes -1 mod 2^d
  are exactly its integer shadows to depth d. A bounded-depth gauge
  cannot see the approach to -1; the size ratio along the shadow is
  (3/2)^L. In invariant-set language: every finite-depth certificate is
  blind on a neighborhood of the unique negative fixed point of T in
  Z_2, and the integers shadowing it defeat the certificate.
  Divergence-candidate orbits must repeatedly re-enter small
  neighborhoods of -1 (high odd-density windows require long all-ones
  runs in the CURRENT iterate's low bits) -- the obstruction and the
  target are the same germ.
- **Search redirect.** Any viable certificate space must price UNBOUNDED
  trailing-ones statistics. The minimal escape is Phi(n) = n * theta^{t(n)} with
  theta > 3/(2q): by (D2) every v = 1 block then contracts Phi by the factor
  (3/2)(1 + 1/(3n)) / theta, which is < q for all n above the explicit threshold
  where 1 + 1/(3n) < 2 q theta / 3 (a proper rational bound since 2 q
  theta / 3 > 1). The open front moves entirely to v >= 2 blocks: their size
  factor is 3/2^v (< 1) but they can land on a target with LARGE t (recharging
  theta^t). The next obligation family is exactly: which classes feed large-t
  targets, at what density-of-occurrence along a single orbit -- a parametric
  (t-indexed) family of finite checks. A successor schema must admit such
  parametric families; by (ii), no flat finite schema can work. See
  [[research/spine_potential/schema_v1_impossibility_l27/doors/unbounded_statistic_gauges/_index|the
  unbounded-statistic door]].
- **Cousin status.** This is an impossibility theorem proved directly
  for the (3, +1) system; impossibility claims carry no cousin-filter
  obligation (only positive certificates do). The MIRROR candidate for
  3n-1 (gauge theta^{v2(n-1)}) is refuted mechanically around the 3n-1
  Syracuse cycle (5, 7) at every theta (see `evidence/main.py`, mirror
  leg): the two cycle steps demand theta > 7/5 and theta < 7/5
  simultaneously. Consequence for the positive program: any proof of
  decrease for the Collatz theta-gauge MUST use (3, +1)-specific
  structure -- an argument pattern valid verbatim under the mirror
  substitution would prove a false statement.
- **Audit self-check.** All statements are pointwise over explicit
  residue classes; no density claims; the proof never assumes any orbit
  converges or diverges; (D1)-(D3) are elementary 2-adic digit
  computations, machine-cross-checked; the theorem's scope is stated
  exactly (it does NOT kill unbounded-statistic gauges, lexicographic
  potentials beyond discretized size, or non-size-anchored potentials).
