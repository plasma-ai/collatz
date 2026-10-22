---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price
title: Pricing a small span of Bernstein rows
desc: |
  Feasibility inside a small span of short integer rows has an
  explicit integer price. An integral separator refutes automatic
  feasibility for an arbitrary primitive formal pair.
tags: []
sources: []
created: 2026-10-21T04:51:25Z
updated: 2026-10-21T05:00:02Z
---

# Pricing a small span of Bernstein rows

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/differences|differences]]: The binary contact cone becomes a positive-coefficient polynomial
in the forward difference operator. Its exact dual requires an
absolutely monotone linear combination of overlapping blocks.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/evidence/_index|evidence/]]: Exact integral separation, small-span minor selection, finite-difference
identities and full-contact punctured-period rows. All inputs are
explicit formulas or fixed coefficient tuples in the checker.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/punctured_period|punctured_period]]: An explicit mixed-sign denominator gives full contact on a
punctured four-run word at degree five eighths of its length.
Its linear logarithmic height rules out this proposed price obstruction.

***

This author-recorded argument by Plasma AI advances the price part of
the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_selection|Bernstein
construction]]. A feasible combination of a small number of already
short rows has a controlled integer representative. This does not
construct a feasible short span for every binary word. An exact
primitive pair below shows why that missing condition matters.

## Integer selection inside a given span

Let M,L,t be integers with M>L>=0 and t>=1. Fix H_M in Z[z]. Suppose
R_i=(P_i,Q_i), 1<=i<=t, are integer rows with z^M dividing
Q_i H_M-P_i, degrees at most L and coefficient height at most
C_0>=1. Assume they are linearly independent over Q as vectors
of coefficients; polynomial-module independence is not required.
Write

```text
Q_i(z)=sum_(j=0)^L B_(j,i) z^j(1-2z)^(L-j).
```

If their real span contains a row whose Bernstein coordinates are
nonnegative and not all zero, it contains an integer row with the
same property and coefficient height at most

```text
C <= t! C_0^t 3^(L(t-1)).                            (1)
```

The degree and order of contact remain at most L and at least M.
In particular, a feasible two-row span costs at most 2 C_0^2 3^L.
This bounds both P and Q, not just their coordinates or a rational
solution before denominators are cleared.

To prove it, the triangular basis change gives

```text
B_(j,i)=sum_(h=0)^j binom(L-h,j-h)2^(j-h) (Q_i)_h,
|B_(j,i)|<=C_0 3^L=:H.                              (2)
```

For the inequality, put k=j-h and bound
binom(L-j+k,k) by binom(L,k), then sum the binomial expansion
of 3^L. The matrix B has rank t. Indeed, a constant linear
combination with Q=0 has P divisible by z^M and deg P<M,
so it is the zero row.

The set

```text
{u in R^t: Bu>=0, sum_j (Bu)_j=1}
```

is nonempty by hypothesis and is a compact polytope, since B is
injective. At a vertex, the active zero-coordinate rows of B have
rank t-1. Otherwise a nonzero direction preserving those rows
and the normalization would permit a small displacement in both
directions. They cannot have rank t because the vertex is nonzero.

Choose t-1 independent active rows. Their signed maximal minors
give a nonzero integral null vector v. Its orientation can be
chosen so that Bv>=0, because this nullspace is the vertex's ray.
Each coordinate is at most (t-1)! H^(t-1) in absolute value.
The row sum_i v_i R_i is nonzero and has height at most
t C_0 (t-1)! H^(t-1), proving (1). For t=1, choose the
appropriate sign of the given row. Removing any initial linear
dependence by taking a subset only improves the bound.

## Consequence for the logarithmic-depth price

Retain the supplied formal degree-slack premise from the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated-residual
sketch]], with its author standing. If, uniformly in the binary
word, one can select t=o(sqrt(d)) rows satisfying

```text
L<=5M/8+O(M/sqrt(d)),   log_2 C_0=O(M sqrt(d)),
```

whose span meets the nonnegative Bernstein cone, then (1) gives

```text
log_2 C <= t log_2 C_0+(t-1)L log_2 3+log_2(t!)
          =o(Md).                                    (3)
```

This is inside the allowed (M/4)log_2 D+o(Md) price. The
Bernstein width bound and the signed orbit-growth consumer then
give eventual non-equality to the literal y=Z_k-1, using the
fixed rational denominator, exact unbounded depths and affine
orbit identity stated in the parent sketch. Positivity of Q
alone is not the signed-literal argument.

One concrete sufficient condition uses a supplied short formal
pair and its shifts z^j R_i for 0<=j<=s. Their dimension is
2(s+1), their heights are unchanged, and their degrees rise by s.
For s=o(sqrt(d)), feasibility in this span therefore has the
price (3). The extra degree is o(M) on the stated logarithmic
family. The feasibility assertion is an additional hypothesis;
neither the supplied formal pair nor (1) establishes it.

This construction does not request a short basis of the whole
integer kernel. The fixed-degree full-span conductor obstruction
therefore retains its force without contradicting (1). A real
cone point in the full kernel is also insufficient: it might
require many rows or a span with a large coefficient height.

## An arbitrary formal pair can miss the cone

For M=11 and L=6, take

```text
c=(1,1,1,2,2,2,4,8,16,32,32),
P_0=(-7,67,-53,-116,-42,-162,-120),
Q_0=(-7,74,-120,-56,0,0,112),
P_1=(-5,52,-82,-7,-30,-84,-14),
Q_1=(-5,57,-134,80,-80,80,0),                          (4)
```

where tuples list coefficients in increasing order. Direct
polynomial multiplication proves order-11 contact and

```text
P_0 Q_1-P_1 Q_0=32 z^11(49z-6).                     (5)
```

The two rows are formally independent. Each pair P_i,Q_i is
coprime, and Q_0,Q_1 are coprime to one another. Nevertheless
every constant combination of their denominators has integral
zero on [0,1/2]. For a degree-six polynomial Q, this integral
is zero exactly when

```text
6720 Q_0+1680 Q_1+560 Q_2+210 Q_3
       +84 Q_4+35 Q_5+15 Q_6=0.                    (6)
```

Both displayed denominators satisfy (6). Every nonzero
nonnegative Bernstein polynomial is strictly positive throughout
(0,1/2), and hence has strictly positive integral. Thus the
entire two-dimensional span in (4) misses the cone. Changing
the Bernstein degree by elevation cannot remove this integral
obstruction to the same scalar span.

The binary word itself is not an obstruction. At degree six it
has the height-two row

```text
Q=z-2z^2,
P=z-z^2-z^3-2z^5-2z^6,
beta=(0,1,8,24,32,16,0).
```

The failed shortcut is therefore precise: formal independence,
small coefficients and polynomial coprimality do not imply
Bernstein feasibility for an arbitrarily frozen pair. The test
does not refute selection of a different short span, and it is
not an asymptotic counterfamily at the required degree slack.

More generally, if every denominator in a given collection
satisfies integral_0^(1/2) z^j Q_i(z) dz=0 for 0<=j<=s,
then all their polynomial combinations with multipliers of
degree at most s have integral zero. The same positive integral
separates their entire shifted span. This is a test for a
specified span, not a universal claim about all short rows.

## Proof map and post-mortem

The generic extreme-point calculation in the full kernel pays
for a number of coordinates proportional to M. Formula (1)
instead pays for the dimension of a supplied short span. It
closes the integer-price implication once that smaller span is
known to meet the cone. The new open selection problem is to
choose such a span, uniformly in the binary word, with
t=o(sqrt(d)); it is stronger than mere full-kernel feasibility.

The arbitrary-pair attempt fails by (4)-(6), even after excluding
common polynomial factors. Its replacement must select rows
with the cone condition in view, rather than assume positivity
can be imposed after any pair has been frozen. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/differences|finite-difference
formulation]] gives an exact dual test for this work. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/punctured_period|punctured-period
construction]] rules out a proposed conductor family for the
cone price by supplying an explicit linear-height row.

No uniformly feasible short span, uniformly priced full cone,
or general evaluated nonvanishing supplier is proved here.
All results are author-recorded and unreviewed. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_price/evidence/_index|exact
evidence]] checks the finite identities and construction controls;
it does not turn those controls into a uniform theorem.
