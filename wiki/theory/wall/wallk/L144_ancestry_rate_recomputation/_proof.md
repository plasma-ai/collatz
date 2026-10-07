---
name: theory/wall/wallk/L144_ancestry_rate_recomputation/_proof
desc: |
  Proof of L144: the table derivation from the congruence
  definition, the two certificate lemmas (Collatz-Wielandt floor
  for the concave min-system, selection ceiling for the adversarial
  lift), and the reduction of clauses (i)-(iv) to finite
  exact-rational checks carried by the evidence.
tags: []
sources: []
created: 2026-07-23T21:40:00Z
updated: 2026-10-07T20:38:15Z
---

# theory/wall/wallk/L144_ancestry_rate_recomputation/_proof

[[theory/wall/wallk/L144_ancestry_rate_recomputation/_index|..]]

***

Notation as on the claim page: units U_k = (Z/3^k)^*, E-edge
a -> 2a mod 3^k, live set and lift trios as defined there,
F(u)(a) = u(2a) + [a live] min over the lift trio of u, and
rho*(k, eps) = max { rho : exists u > 0 with F(u) >= rho u }.

**Tables.** Fix k >= 2 and eps. Doubling preserves units, so the
E-edge is total on U_k. For the O-edge: an odd 3n+eps ancestor of a
label reduces, on the unit tower mod 3^k, to the congruence
2a == eps (mod 3) on the parent -- equivalently a == 2 eps (mod 3)
since 2 is its own inverse mod 3 -- with the ancestor label
determined mod 3^(k-1) as c = (2a - eps)/3 and free in its mod-3^k
lift. Two degenerate escapes are excluded by the format: if
3 | c the ancestor is a non-unit and its subtree leaves the unit
tower, so the format drops the edge (the unit clause); otherwise
all three lifts c + t 3^(k-1) (t = 0, 1, 2) are units, so the trio
is well-defined and the adversary's min ranges over exactly three
unit labels. Everything in this paragraph is a finite congruence
computation at each (k, eps); the evidence re-derives the tables
from these definitions per sign and checks, at k = 3, eps = +1,
that the live set is {2, 8, 11, 17, 20, 26} with determined
classes (1, 5, 7, 2, 4, 8) mod 9, that the six lift trios
partition U_3 (18 units), and that the unit clause bites exactly
on {5, 14, 23}.

**Lemma 1 (floor certificate).** F is monotone (u <= v
componentwise implies F(u) <= F(v)), positively homogeneous
(F(t u) = t F(u) for t > 0), and concave in u (each component is a
sum of a coordinate and a min of coordinates). If u > 0 and
F(u) >= r u componentwise, then rho* >= r.

*Proof.* The pair (u, r) is itself a witness in the defining
maximum: rho* is the supremum of rates r admitting a positive
feasible vector, and u is one. (Nothing more is needed: the
defining set is nonempty -- u == 1 gives F(u) >= u since every
label has an E-edge -- and bounded above by Lemma 2, so the supremum
is finite; every clause reads rho* only through the bounds of Lemmas
1 and 2, which hold for the supremum.) QED

**Lemma 2 (selection ceiling).** Let sigma pick one lift from the
trio of every live label, and let M_sigma be the nonnegative
integer matrix of the resulting linear system, (M_sigma u)(a) =
u(2a) + [a live] u(sigma(a)). If v > 0 and M_sigma v <= r v
componentwise, then rho* <= r. Moreover every selection sigma
satisfies Perron(M_sigma) >= rho*.

*Proof.* For any u > 0 feasible at rate rho, the min over the trio
is <= the selected component, so M_sigma u >= F(u) >= rho u; by
Collatz-Wielandt for the nonnegative matrix M_sigma (which by the
same inequality has spectral radius >= rho whenever a positive
u with M_sigma u >= rho u exists), rho <= Perron(M_sigma). Taking
the supremum over feasible rates: rho* <= Perron(M_sigma) -- this
is the "moreover". For the ceiling: v > 0 with M_sigma v <= r v
gives Perron(M_sigma) <= r (Collatz-Wielandt upper form), hence
rho* <= r. QED

**Reduction of (i)-(ii).** For each (k, eps), k = 2..5, the
evidence produces a candidate direction by float value iteration
(floats produce candidates only), rationalizes it, and certifies:
a floor r_lo with F(u) >= r_lo u checked in exact rationals
(Lemma 1: rho* >= r_lo), and a ceiling r_hi from the active
selection at the candidate direction with M_sigma v <= r_hi v
checked in exact rationals (Lemma 2: rho* <= r_hi). Pinning on the
10^-9 grid (integer floor of 10^9 r_lo, integer ceiling of
10^9 r_hi) gives the bracket integers of clause (i); the check
that both signs produce the SAME integers at every level is a
per-level integer comparison of independently derived pins. The
gamma_3 bracket (ii) is the pair of integer power comparisons on
the pinned grid rationals: (L/10^9)^10000 > 2^3868 certifies
gamma_3 > 0.3868 and (H/10^9)^10000 < 2^3869 certifies
gamma_3 < 0.3869, both pure bigint arithmetic.

**Reduction of (iii).** Strict rise is the integer comparison
pin_hi(k) < pin_lo(k + 1) on the certified pins, which forces
rho*(k) <= pin_hi(k)/10^9 < pin_lo(k+1)/10^9 <= rho*(k + 1). The
7/16 comparison is the single bigint check rho_hi(5)^16 < 2^7 with
rho_hi(5) the pinned upper rational at k = 5: it certifies
gamma_5 < 7/16, and with the strict rise, every computed level
sits below the line. (No claim about the k -> infinity limit is
made; the increments' decay is displayed data.)

**Reduction of (iv).** The lower half is Lemma 2's "moreover":
every one of the 729 selections at level 3 has
Perron(M_sigma) >= rho*(3, eps), no computation needed; the
adversarial minimum is attained at the certified bracket because
the ceiling certificate of (i) exhibits a selection with
Perron(M_sigma) <= pin_hi. The upper half is one more pair of
exact certificates: for the friendliest selection (found by float
sweep, certified exactly), a positive rational v with
M_sigma v >= r_lo v (Collatz-Wielandt lower form for a nonnegative
irreducible matrix) and a positive rational v' with
M_sigma v' <= r_hi v' bracket its Perron root two-sidedly, and the
power comparisons rho_lo^10000 > 2^4612 and rho_hi^10000 < 2^4614
certify its exponent in (0.4612, 0.4614). The calibration sentence
(adversary worth about 0.074, ladder gain about 0.020) is the
arithmetic of the certified exponent brackets: the adversary's worth
is at least 0.4612 - 0.3869 = 0.0743 and the level-3-to-5 ladder
gain is at most 0.4069 - 0.3868 = 0.0201 (the evidence checks this
in integer ten-thousandths of exponent, 4612 - 3869 > 4069 - 3868,
with the k = 5 bracket from the power comparisons rho_lo(5)^10000 >
2^4068 and rho_hi(5)^10000 < 2^4069).

**Why the per-sign pins are data, not the equality theorem.** The
pipeline never maps one sign onto the other: tables, candidate
directions, certificates, and pins are derived per sign from the
congruence definitions alone, and the negation gauge appears only
as one structural CHECK on the finished tables (the image of the
(-1)-live set under a -> -a mod 27 equals the (+1)-live set). That
the pinned integers then agree per level is therefore an
independent confirmation of the exact equality
rho*(k, +1) = rho*(k, -1) -- whose proof, for all k >= 2 at once,
is the gauge-transport theorem of
[[theory/wall/wallk/L182_engine_gauge_transport/_index|L182]].
