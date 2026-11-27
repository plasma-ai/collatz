---
name: research/g0_cycles/trace_integrality/source_arithmetic/limits
desc: "Determinant-sharing and height-image counterexamples, together with the exact source-conditioned implications still missing."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/trace_integrality/source_arithmetic/limits

***

## Coprime counts do not localize target determinants

Let D=2^A-3^K and Delta=2^a-3^t. The proposed implication that coprime
source counts force every fully source-supported target into the source
cell is false as cell arithmetic:

```text
(K,A)=(7,13), gcd(K,A)=1, D=6005;
(t,a)=(3,5), Delta=5 divides D, t<K;
N=abs(t*A-a*K)=4=lcm(ord_5(2),ord_5(3)).
```

This is a counterexample to the determinant claim, not an ordinary cycle.
In particular proper-window constructions remain open at coprime totals.

The correct full-power relation is, for g=gcd(D,Delta),

```text
g | gcd(2^N-1,3^N-1),
Delta | D implies lambda(Delta) | N,
lambda(d)=lcm(ord_d(2),ord_d(3)).
```

To prove the first relation, eliminate either unit from 2^A=3^K and
2^a=3^t modulo g. If gcd(t,a)=1, the second implication is an equivalence:
under lambda|N the unit z=2^A*3^(-K) modulo Delta obeys z^t=z^a=1;
Bezout gives z=1. For noncoprime target counts only z^gcd(t,a)=1 follows.
The converse fails at target (6,10), Delta=295, lambda=116 and source
(61,121), where N=116 but D mod 295=64. Primitive target words may
have noncoprime totals, so this exception cannot be discarded.

The finite order check uses 320 target cells with 2<=t<=40 and
3^t<2^a<4^t, paired with every coprime source cell t<K<=80 and
3^K<2^A<4^K. It checks 226408 pairs, 196 full-sharing cases and four
nonprimitive-target false positives for the converse. This supplies
pruning, not a prohibition on arguments using ordered integer values.

## An enclosing interval need not contain an attained carry

For a feasible height profile r and target word v_i=e_i+r_i-r_(i+1),
the exact phase formula is

```text
rho_(rotation i of v)=2^r_i * sum_j w_(i,j)*2^(-r_j).
```

Omitting the leading 2^r_i gives a false upper bound at arbitrary phases.
For example

```text
e=(1,1,2,2,2,2), D=295, rho_e=1105, b=59, E=5;
x=(221,361,571,443,347,275), R=(1,0,0,0,0,1);
r=(1,0,0,0,0,0), v=(2,1,2,2,2,1), rho_v=1967>1105.
```

The rational target still has smaller maximum. At a source maximum
r_i=0, so anchoring there repairs the upper carry bound. Individual
phase carries need not decrease.

This source has three nonzero feasible profiles with carries
977,1711,1967. Their enclosing interval contains 99 odd multiples of
E=5 and one of D=295, but none is attained. The 3x-1 cycle through 17
has thirteen nonzero feasible profiles, interval [2219,7265], eighteen
odd multiples of 139 and no hit. A size interval therefore cannot
replace the actual image of the coupled height map.

The complete small-source census has no nontrivial ordinary source:
every word is scaled by its minimal positive forcing b=D/gcd(D,rho).
The bin gcd(D,b)=1 is empty because here b divides D and that bin
would require b=1. A descriptive success rate or zero full-D hits in
these controls supplies no ordinary-source independence theorem.

## The single-low-phase height obstruction and its repair

If an ordinary nontrivial source had exactly one x_j<M/2, its successor
would be high, giving M<=3*x_j+1<4*x_j. Thus R_j=1 and all other
height caps are zero. The only nonzero feasible profile changes F(0)
by -w_j/2, a unit modulo D. Here D>1: for K>=2,A>=3, D=1 is excluded
modulo eight. That profile cannot be a second full-D zero.

This is a conditional obstruction, not an exhibited ordinary source.
[[theory/g0_cycles/L2640_integer_gap_source_bound/_index|The integer-gap
exclusion]] rules out that source shape, and indeed every q<=4. For
q>=5 the height supplier still needs a new attainable zero or a
different descent. The controls with b=233 and b=499 have exactly
one nonzero height profile and no nonfixed proper-window return;
their changed forcing is essential to their survival.

## Further extrapolations that fail or remain unproved

The rational ratio-two content-one result does not extend to ratio four.
The word (1,2,1,3,1,2,2,1,3,2,1,2,3) has (K,A)=(13,24),
D=15182893, gcd(D,rho)=1669 and maximum/minimum=28373/7955<4.
This exact witness rejects a small-content extrapolation; it does not
establish unbounded content. The ordinary small-forcing numerator order
in [[theory/g0_cycles/L2643_bounded_lift_rank_rotation/_index|the bounded
lift theorem]] is the stronger structural input.

The residual Q in the two-letter construction need not be a prime power;
Q=35 with order twelve is an actual control. Q=15 is impossible because
Q is coprime to three. The H=30,Q=331 control prevents extrapolating
the finite coprime H<=29 exclusion to all gaps.

Failure of a sufficient zero-sum threshold is not a no-supplier theorem.
Neither lattice identities nor finite nonadmissions prove that additional
ordinary source relations cannot exist. Fixed-total carries need not be
uniform and rotated words are dependent. No probability bound or
conditional independence is used in these arguments.

The remaining proper-window link is unknown: the complete interval
extension does not force one nonfixed dyadic closing value. Replacing the
criterion by another modulus or discarding targets above the source
maximum would leave the gap unresolved or change original rank. A repair
must use the ordinary additive one to couple the boundary equations, or
provide another literal source-conditioned target construction.
