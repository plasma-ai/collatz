---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/projected_error
title: Exact separation and the collinear projected error
desc: |
  Contracting removal of common evaluation zeros keeps a finite list
  integral and priced. Its two projected evaluation functionals either
  separate every literal value or give one exact scalar to bound.
  Uniform control of the binary collinear branch remains open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Exact separation and the collinear projected error

This construction by Plasma AI is author-recorded. It uses the same
finite list and literal integer as the [span consumer](_index.md).
It does not assert that a field-level division or a real relation
has an affordable integer lift. The only divisions performed below
are on individual integral rows whose two evaluations vanish exactly.

## Remove zero evaluated rows at their actual price

The input list must contain a nonzero row. At the prescribed local
scales the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|normalized
integer-cube construction]] supplies one at exp(O(M)) coefficient
height, so H can be chosen to include it within the stated budget.
For the whole-plateau choice H_0=2^M, the full-span dimension bound
is positive eventually. No conclusion about an empty span is used.

Let R(z)=Dz-x, with gcd(D,x)=1 and 0<x<D/4. If an integer
contact pair T=(P,Q) has P(q)=Q(q)=0 at q=x/D, Gauss's
lemma gives T/R in Z[z]^2. Define

```text
T_new=zT/R.
```

Its degree is at most the original cap, and its contact with H_M
is at least the original M. In fact the formal contact with that
finite polynomial rises by one, but no extra literal precision from
an unknown continuation is used. If the original coefficient height
is C, descending division, coefficient by coefficient, gives

```text
height(T_new)<=C/(D-x).                            (1)
```

For a coordinate T=R tau the recursion is
D tau_(j-1)=T_j+x tau_j, with zero endpoint terms. Taking the
largest absolute coefficient proves (1). Multiplication by z
does not change that bound. The common R multiplicity decreases by
one because q!=0. At most L repetitions on a nonzero row leave
a pair with nonzero evaluated vector.

Keep the original finite generators and adjoin these stripped rows.
Their prices are no larger than the original generator bound. The
new span still contains every original affordable row and is still
generated at the same inflated height. Independent denominator
columns may be selected for computing the projections. A nonzero
contact pair cannot have Q identically zero, since deg P<M.

This operation does not remove an evaluation root from a determinant
of two nonzero collinear rows. Such a removal requires a relation;
neither its integer coefficient price nor its divided row is free.

## Two functionals, rather than only one angle

Use normalized denominator coordinates v_j=2^(-j)Q_j and let U
be the real space of those vectors for the augmented paid span.
For the orthogonal projection Pi onto U put

```text
J=H_M(q),
e_j=(2q)^j,
f_j=(2q)^j sum_(t=0)^(L-j)c_t q^t,
p=Pi e,       h=Pi(J e-f).                          (2)
```

Contact determines P=(QH_M)_(<=L), so for every v in U,

```text
Q(q)=e dot v=p dot v,
P(q)=f dot v=(Jp-h) dot v,
Q(q)J-P(q)=h dot v.                                 (3)
```

All quantities in (2) are rational and use only the actual finite
word. They can be computed with the same exact Gram system as the
complete width certificate. In particular this construction adds no
rational-coefficient clearing to the integer generators.

The literal functional vanishes on this span exactly when

```text
[y_k+(1-u)J]p=(1-u)h.                               (4)
```

There are three possibilities after the integral stripping step.

- If p=0 and h!=0, one original or adjoined generator has Q(q)=0
  and P(q)!=0. Its literal integer is nonzero for every y_k.
- If p and h are independent, no scalar y_k satisfies (4).
  Equivalently, Delta=(p dot p)(h dot h)-(p dot h)^2 is positive.
  Two evaluated generator pairs are independent; at least one of
  their literal integers is nonzero for every hypothetical seed.
- Otherwise p!=0 and h=rho_k p, with the exact rational scalar
  rho_k=(p dot h)/(p dot p). Every nonzero evaluated row has the
  same comparison value

```text
xi_k=(1-u)(rho_k-J).                                (5)
```

The omitted case p=h=0 cannot remain: every adjoined stripped row
has a nonzero evaluated vector. The independence and collinearity
tests are exact, not comparisons against a floating-point tolerance.
In the last branch rho_k=J-P(q)/Q(q) for any row with Q(q)!=0.
It is therefore independent of the chosen inner product and
coordinate normalization in this branch.

Every generator, including each adjoined row, is covered by the
small-integer argument of the owning page. The first two cases
therefore contradict rationality on any cofinal sequence of local
windows. In the third, rationality requires y_k=xi_k. Exact signed
growth then gives the necessary bound

```text
c_nu 2^E_k<=|xi_k|<=2+|rho_k|.                     (6)
```

It is sufficient to supply either a direct-separation case cofinally,
or a cofinal collinear sequence on which

```text
2^E_k/(2+|rho_k|) -> infinity.                       (7)
```

An infinite limsup also suffices. For example a uniform bound
|rho_k|<=C 2^(theta k), for a fixed theta<1, would prove (7).
The usual quantifiers allow the selected cofinal sequence to depend
on the arbitrary binary word; the height bounds must apply on that
same sequence. The constants in (6) depend only on the hypothetical
fixed seed, not on the selected index.

## Why actual error can help

The finite-tail inequality of the owning page, applied to the
normalized projected direction, proves in the collinear branch

```text
|rho_k| gamma_k<=r^M/(1-r).                         (8)
```

Thus the weakened width criterion implies the projected-error
criterion. The converse is not required. In particular a common
factor making all evaluations small cancels from rho_k, whereas
it can make the width of a supplied span arbitrarily small.

There is an exact control at the same asymptotic height scales.
On the constant binary word c_j=1 take s=floor(M/4)>=1 and

```text
T=(Dz-x)^s+1,       P=T,       Q=(1-z)T.
```

This integral pair has contact at every order and degree s+1<=L
eventually. Its height is at most 2(D+x)^s+2, so its logarithmic
price is at most (M/4)log_2 D+O(M). Also T(q)=1 and

```text
|Q(q)|/N(Q)<=[1-q]/[(3/2)((D/2+x)^s-1)],
rho_k=H_M(q)-1/(1-q)=-q^M/(1-q).                   (9)
```

For the norm inequality evaluate Q at -1/2 and use
N(Q)>=|Q(-1/2)|. On the one-dimensional span the width equals
|Q(q)|/N(Q). At M=ceil(16k/d), its logarithm is at most
-4k log_2 3+o(k). Since E_k<3k and log_2(r^(-M))=o(k),
even the weakened width expression tends to zero on this supplied
span. Yet (9) satisfies (7), and its literal comparison is bounded.

This is a distinction between consumers, not a full-affordable-span
counterexample: the same constant word has the cheap row (1,1-z),
which is included in the complete affordable span and has large width.
No new word class or universal width obstruction is inferred. The
control explains why exact collinearity and actual error are useful
inputs before demanding a lower angle estimate or paying a factor
removal.

## The whole-plateau application uses integer weights

For the separate
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/_index|whole-plateau
construction]], keep

```text
M=2^n, k=M-1, d=n+6, r_0=ceil(7M/d), L=M-r_0-1.
```

Its complete reduced-prefix generators have integer weight height
at most 2^(3M/2+O(log M)), inside its literal cap 2^(4M).
For Q_j=2^e_j W_j, with e_j the exponents defined there, use
the actual weight vectors W as coordinates and replace (2) by

```text
e'_j=2^e_j q^j,
f'_j=2^e_j q^j sum_(t=0)^(L-j)c_t q^t.
```

Equations (3)-(7) follow by the same finite identities. The whole
plateau's weighted root division proves membership and contracts
the weight height by D-2x, so the augmentation stays inside this
same weight budget. Its literal divisibility and size bound already
force annihilation of all these rows. Exact signed growth has
E_k>=M-1; consequently |rho_k|<=C2^(theta M), with theta<1,
would suffice in the collinear branch.

This is a paid bounded-comparison alternative to repeated determinant
root removal. It does not prove that alternative occurs. In particular,
polynomial module rank two can coexist with evaluated rank one; a small
index degree gives no bound on rho_k. No local coefficient budget is
transplanted to the weight lattice, and no real zero relation is divided
as if it were an affordable integer row. The whole-plateau selector,
its mixed-modulus model supply, and nonlimiting profiles remain open.

## Supplier attempt and next discrimination

The first attempted estimate charged large projected losses to new
common denominator valuations. The [binary control](binary_border_loss.md)
refutes it even for complete lattices with tiny bases. The reduced basis
and its valuation flag do not control the rotation of the evaluation
direction. Enlarging that finite census cannot prove the missing bound.

The successor uses the exact projected pair before estimating losses.
Its difficult branch consists only of actual, completely covered,
priced binary spans with Delta=0 and p!=0. The concrete estimate to
attempt is (7), or a paid additional row whose evaluated pair leaves
that line. Ordered binary contact must supply this estimate or row;
generic reduced-basis lengths and the full-module defect do not.
There is no proof yet that the scalar is subexponential, and a large
value on one chosen pair does not identify this full-span branch.

The [finite evidence](evidence/_index.md) tests the exact projections,
all three cases, the contracting integer and weight divisions, and the
masked constant control. It also reconstructs the full affordable
periodic span at M=128, L=80, H=3^192: the certified proper span
has dimension 33 and every evaluated pair lies on its bounded periodic
model. This tests the scalar alternative on an actual complete span,
but supplies no classification of arbitrary binary spans. Neither a
large ratio on a selected pair nor the masked proper-span example
refutes the supplier. No external approximation theorem or independent
verification is claimed.
