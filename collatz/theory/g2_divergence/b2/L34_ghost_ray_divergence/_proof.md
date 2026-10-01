---
name: theory/g2_divergence/b2/L34_ghost_ray_divergence/_proof
title: Proof of L34 (ghost-ray divergence)
desc: |
  Proof of L34 (ghost-ray divergence): monotone divergence of the
  ceil(3d/2) ray, class-A membership at (10, 1, 12) -- Ax2 by branch
  arithmetic, Ax1 by log-sparsity of the ray with the (5/4)^9 >= e^2
  certificate, Ax3 by Lemma M's tight j = 1 form plus the ghost count
  -- the no-go via truth-in-every-member, and the repaired
  u-dependent robustness clause with the (1,1,0) instance at
  (60, 1, 60) and the preserved u = 0^7 1^12 refutation of the
  original uniform form.
tags: []
sources: []
created: 2026-07-23T20:39:18Z
updated: 2026-07-23T20:45:33Z
---

# Proof of L34 (ghost-ray divergence)

***

## Setting

A (2,3) parity system is a tuple S = (X, T, s, pi) with constants
(C0, C1, C2), all >= 1, satisfying the three axioms of
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] (restated here for
self-containment; L32 is the definitional source and the proof of the
derived statistics consumed in part (c)). Writing
count(N) := #{x in X : s(x) <= N}, V_k(x) := (pi(x), pi(Tx), ...,
pi(T^{k-1} x)), and count(w, N) := #{x : s(x) <= N, V_k(x) = w}:

- Ax1 (counting): |count(N) - N| <= C0 N^(1/2) for all N >= 1.
- Ax2 (branch geometry): |s(Tx) - s(x)/2| <= C1 when pi(x) = 0, and
  |s(Tx) - 3 s(x)/2| <= C1 when pi(x) = 1.
- Ax3 (itinerary equidistribution): for all N >= 4, all
  1 <= k <= (1/2) log2(N), and every w in {0,1}^k,
  |count(w, N) - N 2^(-k)| <= C2 N^(1/2).

Class A is the class of (2,3) parity systems. A point x is divergent
when s(T^m x) -> infinity.

**The witness S*.** Let d_0 := 4 and d_{i+1} := ceil(3 d_i / 2), so
the size sequence runs 4, 6, 9, 14, 21, 32, 48, 72, ... Define
S* = (X, T, s, pi) by X := Z_{>=1} disjoint-union G with
G := {g_0, g_1, g_2, ...} a set of fresh points (the ghost ray);
T restricted to Z_{>=1} is the genuine shortcut Collatz map (n/2 for
n even, (3n+1)/2 for n odd) and T(g_i) := g_{i+1}; s restricted to
Z_{>=1} is the identity and s(g_i) := d_i; pi restricted to Z_{>=1}
is parity and pi(g_i) := 1 for all i.

No integer maps into G and no ghost maps into Z_{>=1}: X is a
disjoint union of two T-invariant parts -- the genuine integers, and
one abstract ray whose sizes grow by the odd-branch rule.

Two elementary facts are used repeatedly and certified by exact
rational arithmetic in `evidence/main.py`:

- (E1) 1 / ln(5/4) <= 4.5, equivalently (5/4)^9 >= e^2, checked
  against the rational bound e <= 2.71828183: (5/4)^9 =
  1953125/262144 ~ 7.4506 > 7.3891 ~ (2.71828183)^2.
- (E2) ln N <= 2 N^(1/2) - 2 for all N >= 1 (the function
  2 sqrt(N) - ln N has positive derivative for N > 1 and value 2 at
  N = 1), used only in the weaker forms it implies.

## Part (b): the ghost ray diverges, with constant itinerary

By induction d_i >= 4 for all i: d_0 = 4, and d_{i+1} >= 3 d_i / 2
>= d_i >= 4. Strict growth: d_{i+1} >= 3 d_i / 2 = d_i + d_i / 2 >
d_i. Rate: d_{i+1} >= (3/2) d_i >= (5/4) d_i, so d_m >= 4 (5/4)^m ->
infinity. Since T^m g_i = g_{i+m} and s(g_{i+m}) = d_{i+m}, every
ghost is divergent, strictly monotonically. The itinerary is constant
because pi = 1 on all of G: V_k(g_i) = 1^k for every i and k. QED (b).

## Part (a): S* is a member of A with (C0, C1, C2) = (10, 1, 12)

The constants are generous, not optimized.

**Ax2, C1 = 1.** On Z_{>=1}: even steps are exact (s(Tn) = n/2), odd
steps have |s(Tn) - 3n/2| = |(3n+1)/2 - 3n/2| = 1/2. On G: pi = 1 and
|s(T g_i) - (3/2) s(g_i)| = ceil(3 d_i / 2) - 3 d_i / 2 <= 1/2. All
errors <= 1/2 <= 1.

**Ax1, C0 = 10.** count(N) = #{n in Z_{>=1} : n <= N} +
#{i : d_i <= N} = N + #{i : d_i <= N}. Since d_i >= 4 (5/4)^i, the
condition d_i <= N forces (5/4)^i <= N/4, so by (E1)
#{i : d_i <= N} <= log(N/4)/log(5/4) + 1 <= 4.5 ln N + 1 (empty for
N < 4). By (E2), 4.5 ln N + 1 <= 4.5 (2 N^(1/2) - 2) + 1 <=
9 N^(1/2) for all N >= 1. Hence |count(N) - N| <= 9 N^(1/2) <=
10 N^(1/2). (The same bound #{i : d_i <= N} <= 9 N^(1/2) is reused
below.)

**Ax3, C2 = 12.** Fix k >= 1 and w in {0,1}^k, and split count(w, N)
into the integer part and the ghost part.

Integer part: the genuine shortcut map is the j = 1, b = +1 member of
Level M, so Lemma M
([[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]], whose
tight integer-range form is exactly this) gives
|count_Z(w, N) - N 2^(-k)| <= 2^1 + 1 = 3.

Ghost part: zero unless w = 1^k, in which case it is at most the full
ghost count #{i : d_i <= N} <= 9 N^(1/2) from the Ax1 computation.

Total: |count(w, N) - N 2^(-k)| <= 3 + 9 N^(1/2) <= 12 N^(1/2) for
all N >= 1 -- in particular for every k, which is stronger than the
depth-restricted range Ax3 demands. QED (a).

## Part (c): the no-go

By (a), S* is a member of A; by (b) its divergent set is nonempty --
it contains all of G, an infinite set of divergent points. If a
statement Q holds in every member of A, then Q holds in S*; since
"the divergent set is empty" fails in S*, no set of consequences of
Ax1-Ax3 entails it. In particular the derived statistics of
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] -- density-1
finite stopping time and the almost-everywhere dip below s^0.97 --
hold in S* (they are theorems of the axioms), and they coexist with
divergence exactly as their null-exceptional-set structure permits:
G has zero density (#{i : d_i <= N} = O(log N)), so it sits inside
the density-0 exceptional sets that the density statements never
control. Any proof of "genuine T has no divergent orbits" must
therefore consume an input that genuine T has and S* lacks; Ax1-Ax3
expressibility is structurally insufficient. QED (c).

## Part (d): robustness with u-dependent constants

**Statement discipline.** This part is asserted ONLY in the repaired,
u-dependent form. The original uniform-constants form is false; the
refutation is at the end of this section and preserved as a negative
control in `evidence/main.py`.

Fix a word u in {0,1}^p with a ones and p - a zeros, subject to
3^a > 2^p (expanding). Define the u-driven ghost ray by e_0 := 4 and
e_{t+1} := ceil(m_t e_t), where m_t = 3/2 when the current letter of
u (read cyclically) is 1 and m_t = 1/2 when it is 0; the ghost
parities follow u cyclically as well.

**Divergence.** Ceilings only increase values, so across one full
block of p steps the size multiplies by at least 3^a / 2^p > 1: block
starts satisfy b_{t+1} >= (3^a 2^(-p)) b_t, hence
b_t >= 4 (3^a 2^(-p))^t -> infinity. Within a block, each zero step
at least halves (with ceiling, never below half), so the size never
drops below b_t / 2^(p-a). The ray therefore diverges (its liminf
along block starts goes to infinity and within-block dips are bounded
by the fixed factor 2^(p-a)).

**Counting, and why the constants cannot be uniform.** A ray point of
size <= N can occur only in a block with b_t <= 2^(p-a) N (otherwise
the within-block minimum already exceeds N). By the block-start growth
there are at most log(2^(p-a) N / 4) / log(3^a 2^(-p)) + 1 such
blocks, each contributing at most p points: the ray has at most
p log(2^(p-a) N) / log(3^a 2^(-p)) + p points of size <= N. This is
O_u(log N), with leading constant p / log(3^a 2^(-p)) -- which blows
up as 3^a 2^(-p) -> 1+.

The log order is genuine, not an artifact of the upper bound. Block
starts strictly increase, so each block with b_t <= N contributes a
distinct ghost point of size <= N; and the growth is capped as well
as floored: each ceiling adds less than 1 before meeting at most a
remaining up-multipliers, so b_{t+1} <= (3^a 2^(-p)) b_t + p (3/2)^a,
hence b_t <= (4 + D_u) (3^a 2^(-p))^t with
D_u := p (3/2)^a / (3^a 2^(-p) - 1). That places at least
log(N / (4 + D_u)) / log(3^a 2^(-p)) ghost points at size <= N (for
N >= 4 + D_u): the count is Theta_u(log N), with both constants
blowing up as 3^a 2^(-p) -> 1+.

No constants uniform in u are possible -- for EVERY fixed C0, some
expanding word breaches the C0 N^(1/2) budget at an explicit N. The
witness is the dips of zeros-first words. Take u = 0^(p-a) 1^a
expanding, write r := 3^a 2^(-p) > 1, and let m_t be the block-t
minimum (the value after the zero run; m_0 <= 4 since halvings never
increase). The up run costs at most an additive 1 (induction:
v_{j+1} <= (3 v_j + 1)/2 keeps v_j <= (3/2)^j (m_t + 1) - 1) and the
down run's ceilings at most 1 more, so m_{t+1} <= r (m_t + 1) + 1,
giving m_t <= (4 + K_u) r^t with K_u := (r + 1)/(r - 1). Each block
whose minimum is <= N contributes a distinct ghost point of size
<= N, so at N := ceil(e (4 + K_u)) the ray carries at least
1/log(r) >= 1/(r - 1) ghost points of size <= N, while (for
r - 1 <= 1/4) the budget is C0 N^(1/2) <= C0 (10/(r - 1))^(1/2).
Since log2(3) is irrational, expanding zeros-first words exist with
r - 1 arbitrarily small; any of them with r - 1 < 1/(10 C0^2)
breaches the budget. The counterexample below (u = 0^7 1^12 at
N = 10^4) is the concrete on-record instance against the part-(a)
budget.

Adjoining the u-ray to the genuine map (parities on the ray
follow u, so a ghost's depth-k word is a window of the periodic word
u^infinity; the ghost contribution to any count(w, N) is at most the
full ghost count) gives, by the same three checks as part (a), a
member of A with u-dependent (C0, C2) and C1 = 1.

**The u = (1, 1, 0) instance, explicit constants (60, 1, 60).**
Blocks run e -> e1 -> e2 -> e3 with e1 = ceil(3e/2) >= 3e/2,
e2 = ceil(3 e1 / 2) >= 9e/4, e3 = ceil(e2 / 2) >= 9e/8. Both
intermediate values strictly exceed the block start (e1, e2 > e), and
block starts grow by the factor >= 9/8, so points of size <= N occur
only in blocks whose start is <= N -- at most
log(N/4)/log(9/8) + 1 <= 8.5 ln N + 1 blocks. (The constant: 1 /
ln(9/8) <= 8.5, equivalently (9/8)^17 >= e^2, certified from
e <= 2.71828183 by exact rational comparison -- (9/8)^17 ~ 7.406 >
7.389; machine-checked.) Each block contributes 3 points: at most
25.5 ln N + 3 <= 51 N^(1/2) + 3 ghost points of size <= N, using
(E2). Then: Ax1, |count(N) - N| <= 51 N^(1/2) + 3 <= 60 N^(1/2)
(since 3 <= 9 N^(1/2)); Ax2, per-step errors <= 1/2 exactly as in
part (a); Ax3, the integer part contributes error <= 3 by Lemma M as
in part (a) and the ghost part at most the full ghost count, total
<= 51 N^(1/2) + 6 <= 60 N^(1/2). So the (1,1,0)-ray system is a
member with (C0, C1, C2) = (60, 1, 60), and its ghost orbits diverge
with eventually periodic itinerary (110)^infinity. QED (d).

**Refutation of the original uniform form (preserved).** The earlier
version of this remark claimed the adjoined systems stay members with
constants uniform in u -- e.g. within the (10, 1, 12) budget of part
(a). Counterexample: u = 0^7 1^12, with p = 19, a = 12 and expansion
ratio 3^12 / 2^19 = 531441/524288 ~ 1.0136. Exact computation of the
ray from e_0 = 4 (blocks counted out to the horizon b_t <= 2^7 N,
beyond which no point can dip to <= N) gives 3,689 ray points of size
<= 10^4, while the part-(a) Ax1 budget allows |count(N) - N| <=
10 (10^4)^(1/2) = 1,000. The uniform claim fails already at this
single N; the u-dependent constant p / log(3^a 2^(-p)) ~ 19/0.01354
~ 1,403 per unit of ln N is what the repaired form prices in. The
violation is re-run as a negative control in `evidence/main.py`.

## B-translation

Write B(S*) for the set of x whose orbit never reaches the
trivial-cycle pair {1, 2} of the integer part (shortcut form:
T(1) = 2, T(2) = 1). Every ghost has s-values >= 4 forever (part b),
so G is contained in B(S*), and the inclusion lands in the DIVERGENT
component of B: each g_i has s(T^m g_i) -> infinity. This witness
realizes the divergence component of the bad set inside class A; the
cycle component is realized by the 3n-1 witness of
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]].
Together: no consequence of Ax1-Ax3 excludes either component.

## Honesty notes

- **S* is not an arithmetic system.** G is an abstract ray with fiat
  sizes and parities.
  [[theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]] proves
  that exactly this shape -- divergence with eventually periodic
  refined itinerary -- is impossible in Level-M (integer, 2-adic
  affine) systems. The pair (this claim, L35) is the point: the
  statistics do not see the arithmetic input that kills the shape.
- **Scope of the no-go.** Part (c) kills proofs whose inputs are
  Ax1-Ax3-expressible (Terras/Korec-grade statistics). It says nothing about
  proofs consuming stronger inputs -- Tao-grade log-density boundedness or
  backward-tree ancestor-counting exponents are not derived from Ax1-Ax3 and are
  not verified for S*. The recorded extension program (dormant door
  [[research/g2_divergence/b2/ghost_ray_divergence_l34/doors/ghost_under_stronger_axioms/_index|ghost_under_stronger_axioms]])
  locates the boundary: the ghost survives the full Tao-grade extension
  verbatim, and the ghost shape dies class-wide at the backward-tree grade.
- **The integer part is the genuine map.** Its divergent behavior is
  unknown -- that is the Collatz problem. Parts (b)-(c) rely only on
  the ghost part, which is fully proved; nothing here asserts
  anything about divergence of genuine orbits.
