---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect
title: One finite defect in a periodic binary window
desc: |
  A finite binary change preserves the eventual model's localized
  ideal but can create nonzero modular roots in a shorter proper row.
tags: []
sources: []
created: 2026-10-20T21:31:09Z
updated: 2026-10-20T21:31:09Z
---

# One finite defect in a periodic binary window

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/finite_defect/evidence/_index|evidence/]]: Reconstruct one proper binary row with a nonzero modular root,
check an explicit smaller row, and test periodic recentering.

***

This author-recorded diagnostic by Plasma AI tests whether
the arithmetic cancellation seen in a periodic two-run
model persists after an actual finite binary change.
It concerns the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|uniform
evaluated-residual link]].

## The exact deformation

Let the base binary choices have period p, with h ones per
period. Its coefficient series is A/B, where

```text
B=1-2^h z^p,   A=sum_(i<p)c_i z^i.
```

Change just the choice at index j, without repeating that
change in later periods. Set t=2^(1-2b_j), so t is 2 or 1/2,
and C_j=sum_(i<=j)c_i z^i. The new infinite series is exactly

```text
H'=t A/B+(1-t)C_j,
A'=t A+(1-t)C_j B.                                (1)
```

In Z[1/2][z], (A',B)=(A,B). This follows by subtracting
(1-t)C_j B and then multiplying by the unit t^(-1).
Consequently the eventual periodic model has the same
common-root ideal at odd primes. Its numerator degree,
however, can grow to j+p. This can exceed the allowed
degree. The identity does not transfer the odd-prime
classification to a different short contact row.

## Actual nonzero-root controls

[[theory/g1_tower/L762_binary_nonzero_root_control/_index|L762]]
uses M=64, p=24, h=11 and changes only b_32 from one to
zero. Its unique primitive proper row of degrees (31,32)
has a common root 12 modulo 17. The constant coefficient
of Q is 4 modulo 17, so this is not a common zero at the
origin. At the actual parameters d=21,a=31, the point
q=2^a/3^d hits that root. The common homogeneous divisor
away from 2 and 3 is exactly 17.

Thus any monomial certificate UP+VQ=m z^s must retain
the factor 17 in m. The remedy of selecting a proper row
does not make every odd resultant factor removable by
inverting z. This refutes that precise candidate, not a
height bound on the remaining factor.

The evidence also retains a smaller explicit control with
M=32,p=12,h=5 and the sole change b_12=0. One primitive
row has degrees (16,15), resultant of absolute value
2^99 13^32 43 and modular gcd z+26 over F_43. The actual
point at d=46,a=70 is 17 modulo 43, and the homogeneous
gcd is exactly 43. Its full coefficient vectors are in
the evidence code. Both examples are fixed short-contact
tests; neither imposes a cost near the allowed growing
window price.

## Post-mortem and surviving alternative

The attempted extension of the removable-root example
fails at the distinction between the eventual model and
the selected short row. Equation (1) preserves the former
ideal but does not control the latter. The proper-row
control makes this distinction exact. A new argument must
bound actual surviving factors or use another literal exit;
it cannot assume that all odd roots occur at zero.

This failure does not make the altered word a bad literal
case. The proper control has positive quotient at its
actual point and passes the relative real-error test.
The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/width_and_depth/_index|depth
certificate]] can therefore apply without eliminating the
factor 17. A uniform arithmetic-or-literal alternative
remains credible but unproved.

## A priced construction for this test family

[[theory/g1_tower/L763_single_defect_window_exit/_index|L763]]
provides a different row for every one-defect window,
without retaining its short proper row. Take
p=M-floor(5M/8). One side of the changed bit supplies
K>=ceil(M/2) coefficients of an unchanged periodic series.
The selected offset t is at most floor(M/2). In the
selected phase its row is

```text
P=sum_(i<p)e_i z^i,   Q=1-2^h z^p,
deg(P,Q)=p,   height(P,Q)<=2^p.
```

It has order K at the recentered literal seed, not order
M at the original one. Its candidate value is strictly
between -2 and -1. Equality with a literal seed of exact
depth d would force that seed's reduced denominator to
exceed 2^d, excluding every seed whose denominator divides
a fixed b once 2^d>=b. The row also
passes the relative test, with eta>2^(K-3).

The contact loss fits the longer-window interface. Under
the supplied plateau normalization, take

```text
k=2^n,   d=n+6,   M=ceil(16k/d),
a=floor(d log_2 3)-2,   D=3^d.
```

For the seed at k+t, the supplied height estimate is
H(y_(k+t))<=C_nu 2^(3(k+t)+2). The cleared row has
valuation at least aK and absolute size at most

```text
2 H(y_(k+t)) (p+1) 2^p D^(p+1).
```

Since K-p>=M/8-1, t<=M/2 and a>=log_2 D-3,
the difference between the valuation and this logarithmic
size bound is at least

```text
(M/8)log_2 D-3k-O(M+d+log M)
    =(2 log_2 3-3)k-o(k)>0                         (2)
```

eventually. The constants are uniform in the defect's
position and the binary period word, with dependence on
the fixed original seed only through C_nu and b.
The containing interval fits inside the depth plateau
eventually, so recentering keeps its depth and evaluation
point. The L824 fixed-denominator, symbolic-height and
family-membership fragments retain their accepted tier-1 scope.
The local recurrence and row-construction interfaces on the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|editable
sketch]] remain author-recorded. The construction certifies this
single-defect subclass under those premises at tier 0.

An arbitrary choice word need not have a periodic segment
of this length. With two arbitrary defect positions the
largest untouched segment is only guaranteed to have
length M/3; that can be smaller than p. Thus this split
argument alone supplies no uniform replacement. The
one-defect construction is a positive control for the
arithmetic-or-literal alternative, not the target supplier.

## Standing

The exact finite control L762 and the construction L763
are tier 0. The general single-defect identity is elementary
algebra. No full-span claim, uniform correction estimate,
or exclusion of all binary choice words is asserted.
