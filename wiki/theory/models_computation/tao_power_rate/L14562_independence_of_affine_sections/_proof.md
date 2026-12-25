---
name: theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_proof
desc: |
  Find one rational input with just one image reaching zero.
  Its count stays bounded while the other counts grow at least
  linearly. Comparing pair distances after this prefix forces a
  singleton split. Count balanced relations on each split.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients (1976), p. 395, Theorem 4.1, (4.1)"
created: 2026-12-24T09:48:43Z
updated: 2026-12-24T09:48:43Z
---

# theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_proof

***

For [[theory/models_computation/tao_power_rate/L14562_independence_of_affine_sections/_index|L14562]]
consider distinct integer affine maps of the stated form.
First we work only with finite prefixes and the fair metric.

## The largest preimage of zero

Extend $T$ to rationals of odd denominator by the parity of
the reduced numerator. For $b\ge1$, the largest rational of
reduced denominator $3^b$ reaching zero is

$$
                     -r_b=-1+(2/3)^b .
$$

Indeed a nonzero integer never reaches zero, and every odd
step before the first integer cancels exactly one factor of
three. In reverse we use the odd inverse $y\mapsto(2y-1)/3$
exactly $b$ times with doublings between or around them.
The intermediate values are nonpositive, so removing doublings
can only increase the result. The odd inverses alone give
$-r_b$ with the stated denominator.

For all sufficiently large integers $D>\max_i a_i$, the values

$$
 h_i=\frac{I_i+r_{D-a_i}}{3^{a_i}}
     =\frac{I_i+1}{3^{a_i}}-\frac{(2/3)^D}{2^{a_i}}
$$

are distinct. As functions of $(2/3)^D$ the lines are distinct,
so there are only finitely many ties to avoid. Relabel so
$h_1$ is least and set $x=-h_1$. Its denominator is $3^D$.
Each $\alpha_i(x)$ has denominator $3^{D-a_i}$. The first image
is $-r_{D-a_1}$, the others strictly exceed the largest
preimages of zero of their respective denominators.

## A split isolating one map

Take the low $m$ bits of $x$, using the inverse of its odd
denominator modulo $2^m$. These bits give the same first $m$
parities as the rational input on all paths. For large $m$ the
first adjusted count $H_1(m)$ is $D$. Every other image reaches
a nonzero integer $z_i$ in fixed time $t_i$. A nonzero numerator
cannot be halved indefinitely and each odd step cancels a
factor three until the image is integral. In $m-t_i$ further
steps let $k_i$ count the odd departures. Then

$$
      1\le |T^{m-t_i}z_i|\le |z_i|\,2^{2k_i-(m-t_i)},
      \qquad H_i(m)=D+k_i\ge m/2-O(1).
$$

The remaining maps of [[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]] have exponents $O(m)$ and
intercepts $2^{O(m)}$ in absolute value. The same intercept
bound holds on writing one as an affine function of the other
with nonnegative exponent. The estimate in Section 1 of the
proof of [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]] therefore gives

$$
            0\le d_{ij}^{(m)}-|H_i(m)-H_j(m)|\ll\sqrt m .
$$

Choose $j>1$ minimizing $H_j$ among the remaining counts. Apply
the split formula of L14561 to the remaining maps, grouping
duplicate indices together. The weight separating 1 from $j$
is at least $m/2-O(1)$. The weight of those splits also
separating $i$ from $j$, for fixed $i\ne1,j$, is

$$
     (d_{1j}^{(m)}+d_{ij}^{(m)}-d_{1i}^{(m)})/2=O(\sqrt m).
$$

Indeed the corresponding expression for the absolute count
differences is zero, by the choice of $j$. For large $m$
there is positive weight left on the split isolating 1.
Append a prefix giving this split. This proves attainability.

Expanding the split formula gives the expression for $Q(c)$
in the statement. For nonzero $c$ of sum zero remove the
indices with zero coefficients. The smaller family still
has at least two maps and gives the same quadratic form on
the remaining coefficients. Its singleton split contributes
strictly positively.

## Counting the failures of an identity

From now on use the finite-place rational Subspace Theorem as
in the test formula of L14561. At two distinct values $z,z'$
split at $A$ the polynomial combination is $S_A(n)(z-z')$
if $z$ is on $A$. Omit the finitely many roots of all nonzero
$S_A$. The test for two values giving such a split has the
claimed coefficient by L14561. Three or more values contribute
a lower order term. Some attainable split has $S_A\ne0$:
take any nonzero vector of coefficients of a common power of
$n$ in the $P_i$ and use strict positivity of $Q$. For $V>0$
we also have $\kappa>0$. For the second moment use the test
given by the square of the linear form, scaled to be at most
one on a bounded cube containing the range and extended by
zero outside it. Use $\mathbb E(Z-Z')^2=2V$.

Clear denominators in a proposed identity to get
$P_0(n)+\sum_i P_i(n)f(\alpha_i(n))=0$. If $V>0$, choose
two distinct values of positive density. Such values exist
because the limiting law is a probability on the countable
label set pushed forward under $f$. For either value $z$,
all sections in this fixed relation equal $z$ on a set of the
same positive density.
Indeed include the identity among the maps and test for
disagreement, whose probability tends to zero. Thus
$P_0+z\sum_i P_i$ vanishes infinitely often for each $z$,
even after removing the allowed exceptional set. This gives
$P_0=\sum_i P_i=0$ as polynomial identities. The support
asymptotic forces all $P_i$ to vanish.

For $V=0$ choose a positive integer $b$ above all defects
and prime to three. For each $y=3n+b$, $n\ge1$, the modulus
one case of [[theory/models_computation/tao_power_rate/L14134_first_visits_in_growing_residue_classes/_index|L14134]] gives a positive lower density of
starts reaching $y$ while staying above $y$ before the visit.
Use $\alpha=\epsilon=1/2$, $u_1=-1$, $u_2=1$, $K=0$, $j=0$,
$q=1$ and no primes. On these starts the mark is $f(y)$.
Thus $f(y)=d(f)$, its limiting mean, since the mean squared
deviation tends to zero. This gives a relation with one.

## Invariants and visits

Each meeting component has positive density by [[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901]].
Thus every bounded nonconstant invariant has positive variance.
For any unbounded nonconstant real invariant use its arctangent
to detect equalities and positive-density values. At two values
of the original invariant the support calculation is unchanged.
Three or more values have negligible frequency by the test for
that event on arctangents. No moment inference is needed.

By [[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]] the starts visiting five and those visiting 32
each have positive density. These two sets are disjoint by the
orbits from five and 32, so the visit indicator for five has
positive variance. The indicator of reaching one is invariant
and takes the value one at one. It is constant exactly when
all positive starts reach one. In this case any two sections
agree eventually. Otherwise independence rules out an identity.
