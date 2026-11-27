---
name: research/g0_cycles/trace_integrality/cofactor_slices/admission_limits
desc: "Large rational minima, short monomial relations and two-level extrapolation give scoped tests, not universal exclusions of ordinary selectors."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/cofactor_slices/admission_limits

***

The [[research/g0_cycles/trace_integrality/cofactor_slices/_index|ordinary-source sketch]]
retains every A with K<A<2K and D=2^A-3^K>0. The following
author-recorded limits prevent stronger exclusions from being inferred
from a minimum estimate, a finite lattice test or a change of modulus.

## A large minimum does not justify the first positive density

An ordinary source satisfies

```text
delta=A log 2-K log 3=sum_i log(1+1/(3x_i)).
```

Knowing x_i>N gives delta<K/(3N), not delta<log 2 for unbounded K.
The latter inference would need an additional relation such as
K<3N log 2. A minimum bound independent of K does not supply it.

There is a primitive positive rational unit-forcing family witnessing
the omitted dependence. For a prime K>=5, take

```text
A=ceil(K log_2 3)+1,
e_i=floor((i+1)A/K)-floor(iA/K), r=2^(A/K)/3.
```

Then log 2<delta<2 log 2. Every cyclic prefix of length i is at least
iA/K-1. The rational carry at every phase is therefore at least

```text
(1/6)(1+r+...+r^(K-1))/(r^K-1)=1/(6(r-1))>K/24.
```

For the last bound, write r=exp(delta/K), use exp(t)-1<=2t for
0<t<=log 2, and delta<2 log 2. Since K<A<2K and K is prime,
gcd(K,A)=1 and the word is primitive. These minima are unbounded
outside the first positive density. Exact tests at K=17,41,101,1009
give A=28,66,162,1601 and nonunit denominators in every phase.
This refutes the minimum-only inference; an integer-only first-density
theorem is unproved here, not refuted by these rational cycles.

## The exact monomial reshuffle obstruction

In the box B=[0,A) x [0,K), a source walk has points (S_i,i).
Let Lambda_D={(s,t):2^s=3^t modulo D}. If Lambda_D meets B-B only
at zero, evaluation (s,t)->2^s*3^(-t) is injective on B. A common
multiplier taking one source walk's monomial multiset to another walk
must send one source monomial to 1. Its multiplier is that monomial's
inverse; the relation (A,K) converts it into a source rotation.
Injectivity now forces the entire target walk to be that rotation.
This proves the obstruction at its stated injective-box hypothesis.

An independent complete signed-vector enumeration agrees with the
capped relation routine's empty/nonempty decision on all 320
positive-D cells K<=40 with K<A<2K. The list is capped; no exhaustive
list of all relations or infinite lattice tail is inferred from it.
The unbalanced infinite relation problem remains open.

There is also a limited strip bound: if both
N_1=2^s-3^t and N_2=2^(A-s)-3^(K-t) are positive multiples of D,
then D^2<=N_1*N_2<2^A. It excludes this positive-complement strip
when D>2^(A/2), not the opposite-sign cases or additive identities.

## Different moduli do not prohibit every arithmetic construction

A unital reduction Z/D to Z/D' exists exactly when D' divides D.
Reducing the same divisible integer modulo another modulus preserves
only its common divisor with D. This does not constrain every
source-dependent construction of a different integer. An ordinary
source already supplies rho_e/D as an actual integer; D'*(rho_e/D)
is divisible by D' regardless of D'|D. Making such an expression
the carry of a useful literal word is the missing condition.

The determinant-three to determinant-seven five-map return in the
[[research/g0_cycles/trace_integrality/cofactor_slices/envelopes|arithmetic splice construction]]
is a literal warning against the universal exclusion. Even partial
common divisors need not be trivial: gcd(2^31-3^19,2^12-3^7)=23.
A finite absence of full divisibility cannot prohibit all source-based
selection at other counts. An expected count below one is likewise
not an exclusion theorem conditioned on an admitted source.

At a quotient where Y=3 the valid additive identity is
2^s*Y^(t+1)=3*2^s*Y^t. The reverse orientation with an extra factor
three on the left is false, already modulo seven. Ideal generators
describe admission but do not prove every structured use of them
unhelpful.

## Exterior two-level extrapolation raises the original rank

Let e be a primitive positive literal word with positive rational odd
states x, and f_i=e_(i+r) a nonidentity rotation. Suppose the relative
prefix profile has two levels separated by g>0; denote their
indicators by chi_i in {0,1}. For an integer s define

```text
v_i=e_i+s(chi_(i+1)-chi_i)=(1-s/g)e_i+(s/g)f_i,
a0=(2^g-2^s)/(2^g-1), a1=(2^s-1)/(2^g-1),
y_i=(a0*x_i+a1*2^(g*chi_i)*x_(i+r))/2^(s*chi_i).
```

The last formula follows by applying the full cyclic inverse to the
two source forcing vectors; it retains all wraps and source modes.
The two normalized coefficients sum to one at each phase. For s<0
the coefficient of x_i exceeds one at both levels, and the other is
negative. At the unique source maximum this gives y_i>max x.
For s>g the coefficient of the paired state exceeds one, giving the
same conclusion at that state's maximum. Distinct primitive literal
phases have distinct states. Positive target letters and b/D>0 ensure
the target cycle is positive.

Primitive period cannot fall. On cyclic letter vectors,
(1-a)I+aP_r with a=s/g is invertible whenever abs(1-a)!=abs(a):
the sup norm of a kernel vector gives equality of these absolute
values. The operator commutes with every shift, so e and v have the
same periods. Every legal exterior extrapolation, s<0 or s>g, thus
strictly raises original rank. A chain of such operations also does.
This does not exclude another subsequent construction or a different
ordering by minimum.

The rational source e=(1,2,1,2,1,3), b=1 has rank (6,559/59).
Its reflected words (1,2,1,1,1,4) and (1,1,1,2,1,4) start at 185/59
and 149/59, but have ranks (6,967/59) and (6,775/59). Smaller starts
therefore do not supply the required maximum descent. The fixed-source
test examines all legal two-level parameters on the thirteen retained
controls, the ordinary fixed point and this rational fixture. Only
the latter has legal exterior images, four parameterized cases. A
reflection followed by an interior two-level interpolation is also
tested; no reflected word has an interior parameter in this test.
General subsequent nonlinear operations remain outside the obstruction.

The [[research/g0_cycles/trace_integrality/cofactor_slices/evidence/_index|retained exact checks]]
regenerate these limits. None proves a universal no-selector theorem.
The actual-source full-D selection problem remains open.
