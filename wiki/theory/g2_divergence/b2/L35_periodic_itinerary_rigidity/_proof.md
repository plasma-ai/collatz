---
name: theory/g2_divergence/b2/L35_periodic_itinerary_rigidity/_proof
title: Proof of L35 (periodic itinerary rigidity)
desc: |
  Proof of L35: a repeated refined-itinerary block composes to one
  fixed affine map (3^a x + R)/2^p; the case 3^a < 2^p contracts to
  a bounded (hence eventually periodic) orbit, the case 3^a > 2^p
  is killed by the 2-adic valuation dropping by p per block unless
  the orbit sits at the odd-denominator fixed point, and
  3^a = 2^p is impossible by parity.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T20:32:27Z
---

# Proof of L35 (periodic itinerary rigidity)

***

Throughout, T_b is a Level-M system with modulus 2^j, odd offsets
b(r), and (WD), as on
[[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]]; the
nondegeneracy hypothesis (Nd) is never used. v2 denotes the 2-adic
valuation, extended to nonzero rationals by
v2(u/v) = v2(u) - v2(v).

## Part (i)

Suppose rho_m(n) is eventually periodic: there are m0 >= 0 and p >= 1
with rho_{m+p} = rho_m for all m >= m0.

**Step 1 (the block map is one fixed affine map).** For m >= m0, the
one-step map applied at time m is determined by rho_m alone: the
parity of T_b^m(n) is rho_m mod 2 (since j >= 1), and on odd steps the
offset used is b(rho_m mod 2^j) = b(rho_m) (offsets read residues mod
2^j, which rho_m carries). Hence the composite over any full period
starting at a time m0 + t p (t >= 0) is the SAME affine map each time.
Composing the p one-step maps (each x -> x/2 or x -> (3x + b)/2)
yields

F(x) = (3^a x + R) / 2^p,

where a is the number of odd steps among rho_{m0}, ..., rho_{m0+p-1}
and R is an integer: by induction on composition, substituting
(3^{a1} x + R1)/2^{q1} into y -> (3^{a2} y + R2)/2^{q2} yields
numerator 3^{a1+a2} x + (3^{a2} R1 + 2^{q1} R2), an integer
combination of integers. The denominator is exactly 2^p because every
step of a Level-M system divides by 2 exactly once.

Set y_t := T_b^{m0 + t p}(n), so y_{t+1} = F(y_t), with every y_t in
Z_{>=1} by (WD).

**Step 2 (case 3^a < 2^p: contraction).** Then
y_{t+1} <= (3^a / 2^p) y_t + |R| for all t, so
limsup_t y_t <= |R| / (1 - 3^a/2^p) < infinity: the subsequence (y_t)
is bounded. Between block boundaries the orbit is controlled by y_t:
each of the at most p intermediate steps multiplies by at most 3/2 and
adds at most max_r |b(r)|/2, so the whole orbit is bounded. A bounded
orbit in Z_{>=1} takes finitely many values, so some value repeats:
T_b^{m'}(n) = T_b^{m''}(n) with m' < m''; since T_b is a deterministic
map, the orbit is periodic from m' on.

**Step 3 (case 3^a > 2^p: 2-adic rigidity).** Let
D := 3^a - 2^p >= 1. Since 3^a is odd and 2^p is even (p >= 1), D is
odd. The fixed point of F is c := -R/D (solve c = (3^a c + R)/2^p,
i.e. c (2^p - 3^a) = R). For every t:

y_{t+1} - c = (3^a / 2^p)(y_t - c).

Suppose first that y_t != c for all t. Write
y_t - c = (D y_t + R)/D. Since D is odd and D y_t + R is a nonzero
integer, v2(y_t - c) = v2(D y_t + R) >= 0 for every t. But the
recursion gives v2(y_{t+1} - c) = v2(y_t - c) + v2(3^a) - v2(2^p)
= v2(y_t - c) - p, so v2(y_t - c) = v2(y_0 - c) - t p -> -infinity:
contradiction with v2 >= 0 at any t > v2(D y_0 + R)/p. Hence y_t = c
for some t. Then y is constantly c from time t on (F fixes c), c is a
positive integer (it equals y_t), and the orbit is eventually periodic
-- from time m0 + t p it cycles through c's block of at most p values.

**Step 4 (case 3^a = 2^p).** Impossible: p >= 1 makes the right side
even, while 3^a is odd (including a = 0, where 1 != 2^p). Cases 2-4
are exhaustive. QED (i).

## Part (ii)

A divergent orbit is unbounded, hence not eventually periodic; by the
contrapositive of (i), its refined itinerary is not eventually
periodic. For j = 1 the refined itinerary IS the parity sequence, so a
divergent orbit of the genuine shortcut map or of the 3n-1 system must
have an aperiodic parity sequence. QED (ii).

## Part (iii)

[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]] (ghost-ray
divergence, the class-A member whose abstract ray realizes exactly the
shape excluded here) part (b) exhibits a member of class A with
a divergent orbit of constant
itinerary 1^infinity; part (ii) here -- which is (Nd)-free -- shows no
Level-M member has one. Lemma M
([[theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index|L33]]) places
the (Nd)-members of Level M, including every j = 1 member, inside
class A, and the statistics of
[[theory/g2_divergence/b2/L32_class_a_statistics/_index|L32]] are theorems of
class A, so those members carry them. The separating input is
therefore not statistical. Inspecting the proof of (i), it invokes,
beyond arbitrary-member structure, exactly: integrality of orbit
values, affinity of the branch maps with multiplier powers of 3 and
integer offsets, exact division by 2 at every step, and oddness of
D = 3^a - 2^p. That package -- 2-adic affine integrality -- is what
class A lacks and Level M has. QED (iii).
