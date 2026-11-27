---
name: theory/g2_divergence/L1021_raw_primitive_surplus_separation/_proof
title: Proof of the raw and primitive surplus separation
desc: A sparse hierarchy of complementary copies admits a uniform contact bound while forcing large explicit odd cancellation.
tags: []
sources: []
created: 2026-10-25T00:50:00Z
updated: 2026-10-25T00:50:00Z
---

# Proof of the raw and primitive surplus separation

***

Use the conventions of [[theory/g2_divergence/L1021_raw_primitive_surplus_separation/_index|the statement]].
All logarithms in this proof have base two.

## A hierarchy on one infinite word

Set k_m=512^m for m>=1. Choose independent fair bits at every macro
position outside the intervals [k_m,2k_m). On each such interval set

```text
epsilon_(k_m+j)=1-epsilon_j,  0<=j<k_m.
```

The intervals are disjoint and refer only to earlier positions, so
the construction is well-defined. A free bit may be copied more than
once across different levels, with its sign changed on each copy.

Encode a macro bit by depths 23 or 32. Its seven parity bits are
`(1,1,epsilon,1-epsilon,1,1,0)`. For every hierarchical word, the
first 2k_m macro symbols are u_m bar(u_m). By
[[theory/g2_divergence/L1020_complementary_return_certificates/_index|the complementary-return estimate]],
there are forms at the original seed with precision at least 14k_m,
positive coefficients and height below `2^(8k_m+10)`. Their surplus
exceeds 6k_m-10. Additional primitive division can only improve it.

It remains to construct words in this same space with bounded raw
surplus for every periodic continuation.

## A contact estimate at arbitrary parity cuts

Fix a>=0 and p>=1, put t=a+p, K=1792,
`ell=ceil(K+t/40)` and H=t+ell. The event M(a,p)>=H requires

```text
w_j=w_(j-p) for every t<=j<H.
```

We prove that its probability is at most `2^(-ell/56)`.

If a copy starts before parity time H, let k_m be the last such
start, so 7k_m<H. Put h=k_(m-1), or h=0 if m=1. If there is no
copy before H, also take h=0 and omit the second region below.
Condition on all free variables represented in the macro prefix
[0,2h). The old macro positions before H lie in

```text
[0,2h) union [k_m,k_m+2h).
```

All earlier copy intervals lie in the first region, and no later
copy starts before H. Every unconditioned variable therefore occurs
at at most two macro positions before H. If it occurs twice, the
two signs are opposite.

Select one variable-bearing target phase in the comparison interval:
phase 2 modulo 7 unless p is 6 modulo 7, in which case select phase
3. When p is nonzero modulo 7 the source phase is constant. When p
is zero modulo 7 the source also has phase 2 and is a macro variable.
Delete comparisons with targets in the old regions. At least

```text
e >= floor(ell/7)-4h
```

equations remain, each with an unconditioned variable as target.
For p=0 modulo 7, a comparison of a variable with itself compares
its two distinct macro occurrences, whose signs are opposite. It is
inconsistent, not a tautology.

Otherwise the equations form a signed binary graph: edges equate
two distinct free variables up to a sign, or pin a free variable to
a constant. Each free vertex has degree at most four, counting
parallel edges and pins: it appears at most twice as target and
twice as source. If the equations are consistent, an unanchored
component on v>=2 vertices has rank v-1>=v/2 and at most 2v edges.
An anchored component has rank v and at most 4v edges. Thus the
total rank is at least e/4, and the conditional probability is at
most `2^(-e/4)`. An inconsistent system has probability zero. The
bound is uniform in the conditioned variables.

For h=0, ell>=1792 gives e>=ell/14. For h>0, the inequalities
H>7k_m and `H<=41t/40+K+1` give

```text
ell > (40K+7k_m-1)/41 >80h,
```

because k_m=512h. In particular ell>=56h+14, so
`floor(ell/7)-4h>=ell/14`. Therefore

```text
Pr[M(a,p)>=H] <= 2^(-ell/56).
```

This argument handles the dependencies between copied coordinates;
it does not condition the first t parity bits to be independent.

## Simultaneous contact bounds and raw heights

Let r=2^(-1/2240). For each t there are exactly t choices of (a,p).
The union bound over all such pairs gives

```text
Pr[any bad contact] <= 2^(-32) sum_(t>=1) t r^t
                    = 2^(-32) r/(1-r)^2 <1/4.
```

For an exact constant estimate, the binomial expansion gives
`(1+1/4480)^2240<sum_(j>=0)(1/2)^j=2`. Hence
`1/(1-r)<4481`, and `4*4481^2<2^32` proves the final strict bound.
A positive-measure set of hierarchical words consequently satisfies

```text
M(a,p)<a+p+1792+(a+p)/40+1
```

for every a,p simultaneously.

For any P5 parity tape, let O_v and O_u be the odd counts of its
prefix of length a and ensuing word of length p, with transformed
deposits E_v,E_u. Set Delta=3^(O_u)-2^p. The raw coefficients in
z coordinates are A_raw=3^(O_v)Delta and
B_raw=Delta E_v+2^a E_u; in x coordinates the constant coefficient
is A_raw+B_raw. These definitions fix the scale before any gcd
division. The grammar gives
`O_v>=2a/3` and `O_u>=(2p-2)/3`: successive even symbols have at
least two odd symbols between them. The raw periodic form has
coefficient of the original seed of absolute value

```text
|A_raw|=3^(O_v)|3^(O_u)-2^p|.
```

This follows from
[[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|the exact periodic certificate]];
translation between x and z=x+1 does not change that coefficient.
For p>=60, `log_2 3>63/40` gives
`O_u log_2 3-p>p/20-2>=1`, so the difference is at least
`3^(O_u)/2`. For p<60 it is a nonzero integer and
`3^(O_u)<3^60<2^100`. In both cases

```text
|3^(O_u)-2^p| >= 2^(-100)3^(O_u),
log_2 h_raw >= log_2 |A_raw| > (21/20)(a+p)-102.
```

For the possible zero lower exponent at very short words, the strict
last inequality also follows from h_raw>=1. Combining with the
contact bound gives, on each word in the positive-measure set,

```text
M(a,p)-log_2 h_raw <1895-(a+p)/40
```

for every raw continuation at every parity cut. Their exact mismatch
precision is M(a,p), by L1019, while odd primitive division changes
only the height. On each of these very same words the complementary
forms already have surplus tending to infinity. No switch between
different formal tapes or positive integer lifts is involved.

## Factor complexity, H2 and the fixed integer

The free intervals [2k_(m-1),k_m), for m>=2, have unbounded length
and independent fair coordinates. Fix a finite binary word of length
n and partition these intervals into disjoint n-position trials.
The probability of avoiding it in N trials is `(1-2^(-n))^N`,
which tends to zero. Taking the countable intersection over all
finite words, almost surely every binary macro word occurs. Intersect
this full-measure event with the positive-measure contact event.

There are then at least 2^n parity factors of length 7n and at most
`7*2^(ceil(l/7)+1)` factors of any length l. These bounds, and the
same lower bound obtained by truncating to complete macros, give
parity factor entropy 1/7. The two-symbol depth encoding similarly
gives depth factor entropy 1/2. These are exponential rates of factor
counts, not entropy rates of a stationary probability measure.

Every macro has a depth-three anchor. All such anchors are pd since
all depths are at most three. At block starts the multiplier is at
least 9/8 per block, whose time is at most four; inside a block odd
steps increase the multiplier. Thus the formal multiplier grows
exponentially, ensuring formal divergence and convergence of the
real even-deposit series.

If one positive integer n realized one of these tapes, its fixed
z_0=n+1 would satisfy all of the positive forms from L1020, whence
`log_2 z_0>6k_m-10` for every m, an impossibility. The nonzero
ordinary integer in this inequality is the integrality input.
Probability and compatible two-adic seeds are not substitutes for it.

## Scope and controls

The word construction is a sufficient source of cancellation.
Independent fair macro bits, for example, almost surely have only
finitely many complementary prefixes of length 2k, because the
probabilities 2^(-k) are summable. They are still formal P5/H2 words.
Thus formal H2 does not force this particular certificate pattern.

The signed identities and control-map lattice are those checked in
L1020. Under 3x-1 the deposit sign changes and its positive-root-free
argument is lost; a cycle cannot be excluded merely by discarding
that sign. For 5x+1 the restricted 23/32 height margin survives but
the arbitrary-return 3x+1 margin does not. No assertion here excludes
every 5x+1 orbit or every formal H2 tape. ∎
