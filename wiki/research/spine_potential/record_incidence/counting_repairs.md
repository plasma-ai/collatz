---
name: research/spine_potential/record_incidence/counting_repairs
title: "Exact refinement and endpoint repairs"
desc: "Actual affine source classes, swap cubes and finite failures of unit or separate translated charges."
tags: []
sources: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Exact refinement and endpoint repairs

***

At a prefix, represent all sources by y=r+dq and its endpoint by h+aq,
with a odd. For a next branch of denominator D=2 or 8, let its required
residue be c=0 or 7. Then choose

$$q_0\equiv(c-h)a^{-1}\pmod D,$$

replace r by r+dq_0 and d by dD, and propagate the affine endpoint. This
is an exact refinement by literal branch congruences. At depth 2t, keep
only representatives with $F^t(y)\le X$. Earlier inequalities can prune
necessary failures but cannot replace that leaf test. The separate replay
implements this progression refinement; the other implementation composes
the affine coefficients and solves their final congruence.

## Letter-count strata

For length n and B count b, every word has the same

```text
a=3^(n+b), d=2^(n+2b), F_W(y)=(a y+b_W)/d.
```

Its positive representatives are one residue class r_W modulo d, with
r_W in {1,...,d}. The binomial(n,b) residue classes are distinct because
the literal deterministic map cannot give one source two words of length n.
Let C_(n,b)(Y) count them up to Y. Their periodic density is

```text
mu_(n,b)=binomial(n,b)/2^(n+2b),
sum_b mu_(n,b)=(5/8)^n.                            (C2)
```

A bound C_(n,b)(Y)<=mu_(n,b)Y+1 for every stratum would pay just n+1
endpoint units. In the window Y=K(3/2)^n, (C2) would give
C_n(Y)<=n+1+K(15/16)^n and contradict the fixed-source lower-count inequality in L8724. This is the tested proposal,
not a premise.

Adjacent swaps retain a and d. If P precedes an AB/BA slot and has exponents
L_P,r_P, swapping AB to BA changes b_W by 2^(L_P)3^(r_suffix), and hence

```text
r_BA-r_AB = -2^(L_P)3^(-(r_P+3)) mod d.             (C3)
```

For disjoint slots the increments add, since their preceding letter counts
are independent of the orientations. In particular for q slots AB/BA,
d=16^q and

```text
r(epsilon)=r(AB...AB)
   -sum_(i=0)^(q-1) epsilon_i 2^(4i)3^(-(3i+3)) mod d.
```

This is an exact collective cube, not merely a pairwise divisibility bound.
It was checked on all orientations for q<=8. It does not, by itself, bound
the number of residues in the initial real interval.

## 3. The unit stratum charge is false at its first tests

At n=3,b=2 the three positive residues modulo 128 are

```text
23 (BAB), 42 (ABB), 63 (BBA).
```

At Y=63 the count is 3, the main term is 189/128, and their difference
is 195/128>1. Thus the all-level, all-cutoff unit error assertion is false.

The joint-window examples also have repeated incidence in one stratum.
For K=28,t=9 the two joint points 18620 and 27930 pull back nine steps to
1148 and 1722. Their 18-letter words both have six B letters. For K=300,t=7
the twelve joint points have total-B stratum sizes 1,3,2,3,3 at b=2,3,4,5,6.
These are the actual words and cutoff, not replacement CRT examples.

At the one-sided critical window n=18,K=2, Y=2955, the six-B stratum
already has two points and discrepancy 523156757/268435456>1. At n=14,
K=28 the counts in b=3,5,6 also violate the proposed unit charge.
These are finite failures. They do not refute a fixed-K eventual claim.

The retained sharp adjacent-swap family was also replayed for j=0,...,7.
With n=4j+4 and m=93,141,45 according to j modulo three, its two pulled-back
sources are exactly (m/12)2^n and ((m+1)2^n-1)/9. Their n-step words have
one and two B letters, respectively. Thus these sources leave every fixed
K rho^n window when rho<2. They are compatible with the fixed-count
exclusion proved in L8725 and do not become a fixed-window counterexample.

## 4. First repair: translation-independent dispersal still overcharges

For every stratum compute its exact maximum count over all translated
integer intervals of length Y, using sorted residues and a cyclic sliding
window. Any separate translation-independent bound for that stratum must
pay at least this maximum, regardless of the actual positive origin.

For K=1, Y=floor((3/2)^n):

| n | Actual C_n(Y) | Sum of exact translated stratum maxima |
|---|---:|---:|
| 14 | 0 | 25 |
| 18 | 1 | 33 |

Thus such a separate unit allocation fails these first tests even with a
fixed small K. This does not prove that every eventual translation-based
bound fails: it identifies exactly the unavailable finite estimate. The
failure occurs because each stratum is allowed its own favorable translate.
The original source uses one common origin, which must be kept in a repair.

## Fourier and arithmetic continuations

[[theory/spine_potential/record_incidence/L8726_absolute_fourier_endpoint_cost/_index|The exact Fourier moment bound]] proves a growing absolute cost
for an empty positive window. Algebraic peeling of one-B positions leaves
finite countertests with 166 retained positions at n=512 and a squared
cost exceeding 124. Those post-peeling rows are exact finite certificates,
not an all-depth theorem.

[[theory/spine_potential/record_incidence/L8725_fixed_letter_strata/_index|Fixed-count arithmetic]] eventually removes all bounded-letter
edge strata. [[theory/spine_potential/record_incidence/L8727_positive_partition_cost/_index|The positive-partition bound]] tests a quantitative
extension and identifies the large-parameter condition it cannot meet on
hypothetical bounded-A-run paths. Neither yields the required middle-stratum
estimate. All results are at author standing.
