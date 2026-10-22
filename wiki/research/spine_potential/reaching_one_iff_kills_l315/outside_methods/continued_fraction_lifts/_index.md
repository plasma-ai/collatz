---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/continued_fraction_lifts
desc: |
  Continued-fraction lifts for G1-K. A Cayley lift pays an unbounded
  odd-denominator cost. A persistent affine pullback has an exact
  ternary denominator and strictly expanding primitive height.
  The tested finiteness transfers fail; a decreasing division
  chain on the whole H1 tail is not constructed.
tags: []
sources: []
created: 2026-10-20T19:00:00Z
updated: 2026-10-20T19:08:15Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/continued_fraction_lifts

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/continued_fraction_lifts/evidence/_index|evidence/]]: Exact rational checks for Cayley and affine-pullback quotients,
primitive remainder transport, and two natural selected-return
controls certified against their entire futures.

***

## Consumer and attempted implication

The consumer is step 3 of the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/_index|G1-K sketch]]:
exclude a positive natural seed whose actual pd depths tend to infinity.
The attempted implication is from such a seed to an infinite division
chain of one rational number satisfying a rational-finiteness criterion.
Rationality of each displayed quotient alone does not give that chain.

The shortcut convention is `T(n)=(3n+1)/2` on odd integers and `n/2`
on even integers. Write `x_N=T^N(n)`, `O_N` for the number of odd steps
before `N`, and

```text
C_0=0,   C_(N+1)=3^(w_N) C_N+w_N 2^N,
2^N x_N=3^(O_N)n+C_N.
```

This is the positive carry of
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601's seed identity]],
at its author-recorded standing. The literal `+1` is retained.
The
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|selected-return construction]]
gives actual pd times tending to infinity on every positive natural orbit.
On a hypothetical H1 orbit their depths tend to infinity; a further
subsequence can make both the depths and `X=x_N+1` strictly increase.
This uses H1 on pd positions, not on every run.

All conclusions below are failures of specified constructions. No
natural H1 seed is exhibited or excluded, and no keyhole conjunct is
proved. The keyhole sketch retains both signs of `Delta`, the permanent
`{0,1}` collision, the separate per-rung and consolidation directions,
and the distinction between `NatKR`/`EZ` and L568's `Read`.

## The source conditions

Capuano, Veneziano and Zannier, *An effective criterion for periodicity
of l-adic continued fractions*, Theorem 1.1, printed page 2, proves
that a rational Ruban expansion terminates exactly when its complete
quotients are nonnegative. At `l=2`, Definition 2.1, printed page 4,
uses the unique dyadic `a` with `0<=a<2` and
`alpha-a in 2 Z_2`. This is a condition on that algorithm.
[Published primary paper](https://ricerca.sns.it/retrieve/e3aacdfe-1361-4c98-e053-3705fe0acb7e/MathComp.Continued_fractions_published.pdf).

Capuano, Checcoli, Mula and Terracini, *On P-adic continued fractions
with extraneous denominators*, arXiv:2311.14034v2, Definitions 3.1–3.4
and Theorem 4.1, printed pages 6–9, give a different interface.
For `Q` at `2`, a floor is constant on cosets of `2 Z_2`, sends zero
to zero, approximates its input modulo `2 Z_2`, and has a fixed
finite set of denominator multipliers. For the reduced odd
denominator `B(a)`, put

```text
theta(a)=(|a|+sqrt(a^2+4))/2,
nu(a)=theta(a) B(a)/|a|_2,           |a|_2>1.
```

A type with `sup nu<1` has finite rational expansions; `sup nu<=1`
gives finite or eventually periodic expansions.
[Primary version, Section 4](https://arxiv.org/html/2311.14034v2#S4).
A fixed finite set of denominators is stronger than a fixed finite set
of denominator primes.

These are screened source statements, not successfully imported
Collatz premises. The first statement and floor were inspected; its
proof is not consumed. The second statement and its height argument
were inspected through the full proof. The elementary rational height
calculation below is supplied independently and needs no number-field
finiteness theorem.

## Two direct Ruban transfers fail

For `X=2^d m`, with `m` positive odd and `d>=1`, the Ruban floor of
`alpha=1/X` is `a=r/2^d`, where
`r=[m^(-1)]_(2^(d+1))` is odd and positive. Thus

```text
alpha-a=(1-rm)/(2^d m).
```

If `m>1` this is negative; if `m=1` it is zero. Positive natural
orbit states therefore do not give the source's positivity condition
for these complete quotients.

Nor can a nontrivial Collatz block be identified with a product of
ordinary Ruban matrices after one fixed rational Möbius conjugacy.
A block with `O>0` odd steps and length `h` has matrix

```text
M=[[3^O,C],[0,2^h]],
chi(M)=tr(M)^2/det(M)=(3^O+2^h)^2/(3^O 2^h),
v_3(chi(M))=-O.
```

The quantity `chi` is unchanged by conjugacy and nonzero scalar
multiplication. Ruban matrices `[[a,1],[1,0]]`, with
`a in Z[1/2]`, and all their finite products have dyadic entries and
determinant `+1` or `-1`. Their nonzero `chi` has nonnegative
3-adic valuation. A zero trace cannot match this `M` either.
Finite blocking containing an odd step preserves the mismatch.
State-dependent coordinates and generalized continued fractions
are outside this matrix comparison.

## The Cayley lift pays for its small real quotient

The stronger fixed-coordinate candidate is

```text
alpha(X)=(X-2)/X,
a(X,Y)=alpha(X)-1/alpha(Y)=-2(X+Y-2)/(X(Y-2)).
```

Take `d=v_2(X)>=2`, `e=v_2(Y)>=2`, and `Y>=X`.
Both complete quotients lie in `[1/2,1)`, and
`alpha(X)-a(X,Y)=1/alpha(Y)` belongs to `2 Z_2`.
Thus the real signs and local approximation condition fit. The
negative `a` is not a Ruban floor.

Put `m=X/2^d`, `b=(Y-2)/2` and `A=(X+Y-2)/2`. All three are odd.
The exact reduced denominator is

```text
a=-A/(2^(d-1) m b),
B=mb/gcd(A,mb),          |a|_2=2^(d-1).
```

For `g=gcd(m,b)`, write `m=gu`, `b=gv`. Since
`2^(d-1)u+v` is coprime to `uv`,

```text
gcd(A,mb)=g gcd(2^(d-1)u+v,g)<=g^2<=m^2,
B>=b/m.
```

Also

```text
|a|-[Y/(Y-2)-(Y-2)/Y]=2(Y-X)/(XY)>=0.
```

The map `r -> r-1/r` increases for positive `r`, and its value at
`theta(a)` is `|a|`. Consequently

```text
theta(a)>=Y/(Y-2),       nu(a)>=Y/X,
B>=(Y-2)/(2m)>=2^(d-2).
```

Along the increasing pd subsequence of a hypothetical natural H1
orbit, the denominators are unbounded and
`product_(i<r) nu(a_i)>=X_r/X_0` tends to infinity.
Both the fixed-denominator hypothesis and the proposed contracting
height budget fail for this specific lift. This conclusion is
conditional on the hypothetical whole H1 tail, not evidence for its
existence. Floor locality is not established and is not needed to
detect these failures.

## Persistent affine pullback: an exact construction and its failure

To retain one starting seed and the whole intervening carry, instead
keep the state `(n,N,O_N,C_N)` and set

```text
R_N=3^(O_N)n+C_N=2^N x_N,
beta_N=3^(O_N)/R_N=1/(n+S_N).
```

Here `S_N=C_N/3^(O_N)`. The exact update of this rational state is

```text
w_N=0:   beta_(N+1)=beta_N,
w_N=1:   beta_(N+1)=beta_N/
                     (1+2^N 3^(-(O_N+1)) beta_N).
```

This was the candidate replacement for a fixed coordinate: use these
rationals as complete quotients, obtain admissible divisions, and
make H1 force infinitely many divisions in a terminating algorithm.
It does not restart a separate Euclidean computation at each orbit
state. Its source conditions can be tested exactly.

After the first odd step, every `x_N` is a unit modulo 3. Indeed the
next state after an odd step is `2 mod 3`, and division by 2 preserves
being a unit. Select odd states at times `1<=N<M` with `O_N>=1`.
The fractions `beta_N` and `beta_M` are already reduced.
The only partial quotient that gives the ordinary recurrence is

```text
a_(N,M)=beta_N-1/beta_M
       =[3^(O_N+O_M)-2^(N+M)x_N x_M]/
         [2^N x_N 3^(O_M)].
```

The displayed numerator is odd, is a unit modulo 3, and is coprime
to `x_N`: modulo `x_N` it is a power of 3. Therefore this is the
reduced fraction, without an omitted odd cancellation. In particular,

```text
|a_(N,M)|_2=2^N,
B(a_(N,M))=x_N 3^(O_M),
v_3(a_(N,M))=-O_M.
```

The approximation condition holds:
`beta_N-a_(N,M)=1/beta_M in 2 Z_2`. Both complete quotients are
positive and at most one, and after an odd step they are strictly
less than one, so the forced partial quotient is negative.
The missing condition is not a sign convention or a rounding error:
the exact ternary denominator exponent is `O_M`.

A positive natural orbit has infinitely many odd steps; otherwise a
positive integer would undergo division by 2 forever. In particular,
on any unbounded selected pd tail under H1, `O_M` tends to infinity.
No fixed finite denominator set can cover these forced quotients.
Grouping more orbit steps leaves the exponent `O_M` in the same
formula. Adding the cumulative odd exponent as explicit state does
not bound it.

There is a second decisive failure. For a reduced rational `u/v`,
with `v>0`, let

```text
E(u/v)=sqrt(u^2+v^2).
```

For the pullback state, `E(beta_N)^2=3^(2O_N)+R_N^2`.
If the block from `N` to `M` contains `o=O_M-O_N>0` odd steps,
the literal positive carry gives

```text
R_M=3^o R_N+2^N C_(N,M)>3^o R_N.
```

The numerator also multiplies by `3^o`. Hence
`E(beta_M)>3^o E(beta_N)`. This is exact primitive height, not an
upper estimate with a lost gcd. Even steps keep `R_N` fixed.
The proposed persistent state expands each time an odd step is
included; it is not a decreasing remainder state.

## Primitive transport exposes the budget

This elementary calculation explains why suppressing odd denominators
creates a false contraction. Let `alpha=u/(2^r v)` be reduced,
`r>=1`, `u,v` odd and `v>0`. Let `beta` be a nonzero rational with
`v_2(beta)<0` and put `a=alpha-1/beta=A/(2^r B)` in reduced form.
Then `B` is positive odd, and

```text
k=(Bu-Av)/2^r is an integer,
g=gcd(Bv,|k|) is odd,
beta=(Bv/g)/(k/g).
```

The sign of the denominator can be changed to put it in the usual
positive-denominator convention. In vector form before dividing by `g`,

```text
(Bv,k)^t=(B/2^r) [[0,1],[1,-a]] (u,2^r v)^t.
```

The real symmetric matrix has operator norm `theta(a)`. Thus

```text
E(beta)<=nu(a) E(alpha)/g<=nu(a) E(alpha).
```

Multiplication proves
`product_(i<r) nu(a_i)>=E(alpha_r)/E(alpha_0)` on every such chain.
This calculation assumes neither a global floor nor a fixed denominator
set. It is a diagnostic for the source's proposed sufficient bound,
not a new universal finiteness theorem.

For the affine pullback, the exact common factor in this calculation
is `g=x_N^2`: the unreduced pair is
`x_N^2 (3^(O_M),2^M x_M)`. Even after taking that factor out, the
preceding strict height expansion remains. Thus the product of the
source factors grows without bound on the proposed infinite chain.

For comparison, a nonconstant fixed rational Möbius encoding
`f(X)=(aX+b)/(cX+d)` of integer states also has unbounded primitive
height as `X` tends to infinity. With integral coefficients and
`ad-bc!=0`, its reduction gcd divides `|ad-bc|`, whereas its
unreduced Euclidean length grows linearly. If its quotients satisfy
the local recurrence, the same product lower bound applies.
This explains why bounded real images alone supply no height budget.
It does not refute all H1-dependent estimates or every moving
remainder construction.

## Evidence, standing and next discrimination

The finite controls and checker are in
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/continued_fraction_lifts/evidence/_index|the local evidence record]].
For the Cayley lift they include the actual pd returns
`731 -> 823` after 3 steps and `28287 -> 241663` after 8 steps.
Their odd denominators are respectively `25071` and `26703651`,
and the lower bounds on `nu` are `206/183` and `1888/221`.
The subsequent selected returns give the pullback controls at times
`(3,4)` and `(8,9)`. Their forced odd denominators are respectively
`22221` and `1585550943`.

The full-future bound
`2^(3d(T^k n)-2k)<=(n+1)^3(27/32)^k`, from L825, certifies the
finite pd and selected-return checks. The checker does not use a
fixed lookahead as a substitute for that quantifier. Its other
finite grids test the displayed rational identities, not H1.

These are author-recorded constructions and failure arguments by
Plasma AI. The anticipated implication from positive natural
H1 states to an admissible finite continued-fraction algorithm has
not been obtained. No G1 exclusion link moved.

The failure distinguishes a genuine division chain from a list of
rationals with a formal continued-fraction recurrence. The Cayley
coordinate loses control through odd denominators. The persistent
affine pullback retains the seed and its literal carry but forces
unbounded ternary denominators and expanding primitive height.
Its construction therefore decides against this cumulative-carry
repair as well.

Retrying either formula, changing only a fixed Möbius coordinate,
or enlarging a finite denominator list supplies no missing source
hypothesis. A different division-chain attack must construct a
persistent remainder state, prove that its quotient choices meet
the relevant algorithm's conditions, and prove that the entire
H1 tail forces nontermination. No such replacement is constructed
here. Ordinary continued fractions, generalized algorithms, and
other tail-dependent arithmetic remain separate possibilities,
without a positive construction supplied by this failure.
