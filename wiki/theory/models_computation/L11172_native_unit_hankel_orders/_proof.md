---
name: theory/models_computation/L11172_native_unit_hankel_orders/_proof
title: "Native unit orders: proof"
desc: "An elementary finite-field Hankel argument and ordinary block integrality give cofinal units and balanced degrees."
tags: []
sources: []
created: 2026-10-29T06:00:00Z
updated: 2026-10-29T06:00:00Z
---

# Native unit orders: proof

Definitions and the complete module are as in [[theory/models_computation/L11171_native_source_modules/_index|L11171]].

## Rationality and periodicity

For an integer native path, rationality of sum_j x_j*X^j implies eventual
periodicity. Here is an elementary proof that avoids an unproved rational
recurrence claim modulo 2.

The rational vector space spanned by all shifted sequences
v_k=(x_(k+j))_(j>=0) is finite-dimensional. Choose finitely many coordinate
evaluations making its map into Q^r injective. All v_k have integer
coordinates there. Their Z-span is therefore a subgroup of Z^r, hence a
finitely generated free lattice. Shift sends this lattice to itself.
In an integral lattice basis it is an integer matrix; evaluation at the
zeroth coordinate is also an integer functional. Reducing the lattice
modulo 2 gives a finite deterministic system. Consequently e_k is eventually
periodic. This does not assume that a rational recurrence's denominators
are odd.

If a parity block of length h and s odd letters repeats forever from
index J, put z_k=x_(J+k*h). These are the actual integer checkpoint
endpoints, and they satisfy

```text
2^h*z_(k+1)=a^s*z_k+B
```

with the same B. Their integer differences satisfy
2^h*(z_(k+2)-z_(k+1))=a^s*(z_(k+1)-z_k). Since a is odd, the first
difference is divisible by 2^(rh) for every r. It is zero. Thus the whole
native path is eventually periodic. The converse, periodic implies rational,
is immediate.

The odd-normalized state series is rational only on eventually periodic
native paths as well. If it is rational, then

```text
(2-X)*sum_(j>=0)y_(j+1)*X^j=x0+sum_(j>=0)f_j*X^j
```

makes the correction series rational. A nonperiodic integer path has
infinitely many odd letters: otherwise unlimited exact halving forces the
eventual state 0. An eventual rational recurrence of length r for f_j cannot
have r consecutive zeros, since that would force an all-zero tail. Normalize
each r-window by its first nonzero entry. All later nonzero entries in that
window are successive powers 1,a^(-1),...,a^(-(r-1)); there are finitely many
normalized windows. The homogeneous recurrence determines the next
normalized window, so they eventually repeat. Their zero/nonzero pattern,
which is the native parity, is eventually periodic. Apply the preceding
integer-difference argument. Conversely an eventually periodic native path
has y_(j+h)=a^(-s)*y_j on its tail, hence a rational normalized state series.

This argument is at one unchanged ordinary source. It would not work for
arbitrary rational endpoints with growing two-denominators or for a family
of finite realizers. It uses neither a density statement nor source averaging.

## Cofinal unit orders

The normal-order selection can be strengthened: a hypothetical divergent
ordinary source has cofinally many orders with Delta_n odd in Z_(2).
This applies to both full native state representations, because
y_j=x_j/a^o_j is congruent to x_j modulo 2.

Here is the required field argument explicitly. For a sequence a_i over
any field, put H_r=(a_(i+j))_(0<=i,j<r). Suppose r is the last order
with det H_r nonzero. Solve

```text
a_(i+r)=sum_(j<r)c_j*a_(i+j), 0<=i<r,
b_i=a_(i+r)-sum_(j<r)c_j*a_(i+j).
```

If s>=r is the first index with b_s nonzero, in H_(s+1) replace each
column k, from k=s down to r, by itself minus sum_(j<r)c_j times
column k-r+j. Right-to-left order keeps every subtracted column original.
The upper-right block is zero, and the lower-right block is anti-triangular
with anti-diagonal b_s. The determinant is
plus or minus det(H_r)*b_s^(s-r+1), which is nonzero, a contradiction.
Thus the recurrence holds forever. If there is no nonzero order, a first
nonzero a_t would give a nonzero anti-triangular H_(t+1), also impossible.

Over F2, the resulting recurrence has finitely many length-r states and
therefore an eventually periodic coefficient sequence. Consequently a
non-eventually-periodic binary sequence has cofinally many leading Hankel
determinants equal to 1. Apply this to the literal shifted parity sequence
e_(j+1). Eventual periodicity of that parity would force eventual native
periodicity by the full integer block-difference argument above, contradicting divergence. Reducing either native
state Hankel matrix modulo 2 now proves the assertion.


## Balanced module degrees

Apply this to S(X)=sum_(j>=0)z_(j+1)*X^j on a hypothetical nonperiodic
positive native path. At unbounded n,

```text
Delta_n=det(z_(i+j+1))_(0<=i,j<n) != 0.
```

Take M=2n-1. Any source-zero row(A,P) of degree at most n-1 would give
Q=(x0*A+P)/(X-2) of degree at most n-2 and
A*S+Q=0 modulo X^M. The n equations in degrees n-1 through 2n-2 are,
after reversing columns, Delta_n times the coefficients of A. Hence A=0,
then P=0. Both reduced basis degrees in(N2) must therefore equal n;
the useful remainder has degree d<=n-1 and precision2n-2.

Cofinal normality and useful-value existence are thus proved for this full
native bridge, for both representations. They do not give a useful price.
The parity argument above makes these orders cofinal units for both representations. It gives no adjacent-unit or price assertion.

A deterministic positive integer orbit is nonperiodic exactly when it tends
to infinity: failure to tend to infinity revisits a bounded state and hence
enters a cycle. This uses one infinite ordinary path, not moving finite lifts.
The signed and quinary control cycles have eventually periodic parity, so
the cofinal-unit conclusion has no premise there.
