---
name: research/g0_cycles/nonone_returns/commutator_sources/local_limits
desc: "Exact unequal-tail failures, thin divisibility, residue limits and a two-conductor relaxation locate the remaining native-word condition."
tags: []
sources: []
created: 2026-10-30T03:35:48Z
updated: 2026-10-30T03:35:48Z
---

# research/g0_cycles/nonone_returns/commutator_sources/local_limits

***

## Exact unequal-tail first test

In exponent notation fix

```text
P=2222222211221, Q=1221122222222,
u0=2^23, v0=3^13, D0=rho(P)-rho(Q).
```

Let tau,sigma be actual equal-count paired tails, with counts (h,t).
The complete cyclic source is P tau Q sigma; the tail choices below
make its boundary parsing paired, even though P and Q alone are factors.
Set u=2^(23+t),v=3^(13+h), Delta=rho(tau)-rho(sigma),
b=A(Q_<12), C=(rho(P_<12)-rho(Q_<12))/2^b and H=3^12 D0/2^b.
The actual final-cut carry obeys

```text
M=C-H/(u0*2^t/3^h+v0)-3^12*u0*Delta/[2^b*(u+v)].
```

The retained term F=2*3^12*rho(tau) is positive and strictly smaller
than the actual next half numerator. The paid upper bound differs from
M by the exact positive amount

```text
2*3^(h+12)/u + 4*rho(Q_<12)/u0.
```

The domain uses (r,z)=(13,16),(35,43), base labels 0^z2^(3r),
and every move of one label 2 across j=1,...,z-1 zeros in either tail.
It also appends the same label suffix (12)^3 and exchanges each of its
five adjacent pairs in either tail. Every changed-context commutator
and every native phase of all 134 complete sources is checked.

Ten sources meet the actual crossing, seed-at-least-one and positive-M
guards at the selected cut. All ten have paid bound below five.
There are **57 failures** of the unguarded paid-bound-below-five
extension, retained in the reproducible output. The 13-bit residue
comparison and exact N_sigma-(u+v)R=2^13 J relation use the same source.
This finite domain is not ordinary all-word coverage. In particular,
[[theory/g0_cycles/L8651_tall_guarded_paired_sources/_index|other guarded rational sources have M>5 at arbitrary fixed minimum]].

## A thin all-parameter divisibility exclusion

For r>=1 consider the two exponent factors

```text
x=2^(4r) (1122)^(r-1) 11,
y=(1122)^r 2^(4r-2).
```

They have common length ell=8r-2 and sum E=14r-4 and form a strict
positive-debt excursion. These displayed powers repeat exponent letters.
Put q=3^(4r). Direct geometric sums give

```text
17G=10(2^(8r)-q)(q-2^(6r)),       G=rho(x)-rho(y).
```

In a positive integer solution 3^ell L0+2^E N=G, reduction modulo
q/9 forces q/9 to divide 17N+160. But for r>=2,

```text
0<17N+160<160q/64^r+160<q/9.
```

The last inequality holds at r=2 by integer arithmetic and its two
ratios decrease thereafter. For r=1 the equation is
729L0+1024N=1750 and its only possible positive N is one, giving
no integer L0. Thus this entire thin family is excluded even in the
raw lattice sense. The evidence reconstructs parameters 1 through 80.

The argument isolates the fixed number 160 because two runs are fixed.
Arbitrary changing words have many contextual terms; no analogous
divisor and coefficient bound is supplied. A bounded number of terms
in G does not license an S-unit finiteness theorem with unrestricted
integer coefficients L0,N. This is not an all-word exclusion.

## A residue-limit warning

For exponent factors x=2122(1122)^n1 and y=1122(1122)^n2,

```text
ell=4n+5, E=6n+8,
G=202(81^(n+1)-64^(n+1))/17.
```

Their native initial residue R=G*3^(-ell) modulo 2^(E+1)
satisfies 51R=202 modulo 2^(6n+7). This follows directly from the
displayed G after the 64^(n+1) term vanishes at that precision.
Hence these residues converge 2-adically to 202/51, whose denominator
has a factor 17. The first two residues are 142 and 10766. Thirty-one
exact values are checked. A power-of-three-denominator assertion for
all paired limit families is false; a special statement about every
eventual global minimizer is not decided by this example. No uniform
height or residue-separation theorem follows from this calculation.

## Sharp numerator intervals still admit unrealizable integers

The [[theory/g0_cycles/L8649_paired_unit_transport/_index|positive transport theorem]]
gives sharp fixed-count bounds between label words 2^r1^epsilon0^p
and 0^p1^epsilon2^r, where r=floor(S/2), epsilon=S mod 2 and
p=n-r-epsilon. Every fixed-count numerator has the same residue
modulo 126. These necessary conditions do not impose native realization.

For n=23,S=30, half counts (k,a)=(76,122), put u=2^122,v=3^76,
delta=u-v,sigma=u+v and take ordinary X=73,Y=199. Define

```text
r_alpha=uY-vX,       r_beta=uX-vY.
```

Both values lie between the sharp extreme numerators for 0^8 2^15
and 2^15 0^8 and have the required common residue modulo 126.
Both X,Y are 1 modulo 18, and Y-X=126=2 modulo 4. Exactly

```text
r_alpha+r_beta=delta(X+Y),
r_alpha-r_beta=sigma(Y-X),
v*r_alpha+u*r_beta=(u^2-v^2)X,
v*r_beta+u*r_alpha=(u^2-v^2)Y.
```

Thus the interval, elementary congruence and both conductor equations
hold on the same positive integer inputs. The actual native exponents
from 73 begin 2,1,1,3,1, violating the paired block boundary at row two;
those from 199 begin 1,1,2,2,3, violating it at row five. This is a
counterexample only to the relaxation, not an ordinary cyclic source.

The [[theory/g0_cycles/L8650_native_transfer_interpolation/_index|native interpolation counterexample]]
tests the stronger immediate repair, keeping actual native paths for
both endpoints and all candidate intermediate words. It fails too.
What remains unproved is an estimate that exploits the single closed
ordinary source, not merely simultaneous formal conductor admission.
