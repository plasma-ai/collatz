---
name: theory/g0_cycles/L2663_paired_one_run_descent/_proof
desc: "A full cyclic multiplier, an actual-state fifth and a centered maximum bound prove the conditional paired-run descent."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2663_paired_one_run_descent/_proof

***

Use the card's full cyclic operator, W_i=2^S_i and C_i=W_i*x_i.
The inverse of L=Y-3 has strictly positive entries when D>0: solving
H_(i+1)=3H_i+F_i and the wrapped row gives D H_0 as a positive weighted
sum of all F_i, and the analogous formula holds at each phase. This
proves positivity of the unique rational cycle for every positive word
at these counts. Its only possible odd denominator divides D.

## Full source support and primitive period

Let T be W restricted to all 1-positions, J(Y) be W restricted to the
first 1-position in each block, and P be W restricted to the three
raised positions. These are vectors in the full cyclic representation.
The disjoint blocks, including the wrap, give

```text
T=(4-Y)W/2=(1+2Y^(-1))J(Y),
P=(2Y^(-1)+4Y^(-2)+16Y^(-3))J(Y).
```

For example, shifting the weighted first-one mask backwards by one,
two or three positions requires respectively the factors 2,4,16.
Eliminating J(Y), without dividing by W, gives

```text
V=W+P=Gamma W,
Gamma=4(Y^2+8)/(Y^2(Y+2)).
```

Y is a unit. Y+2 is a unit because 2^A is not (-2)^K: the block
hypotheses give A>K. Thus Gamma is defined on every rational mode.
Since L commutes with Gamma, L(Gamma C)=bV, so the actual rational
target cofactor is exactly Gamma C. A rational expression in Y reduces
to a polynomial of degree less than K; its powers are the complete
cyclic source shifts. This proves signed rational source support even
when multiplication by W is singular. No selected component or period
division replaces the actual cofactor identity.

Gamma is also a unit. A common root of Y^2+8 and Y^K-2^A would have
absolute value sqrt(8), forcing A=3K/2. This contradicts D>0 because
3>sqrt(8). If the target word had period d dividing K, then
Y^d V=2^(Ad/K)V. Applying Gamma^(-1) gives the same relation for W.
Ratios of adjacent coordinates then give e_(i+d)=e_i. The source is
primitive, so d=K. Thus the target's primitive period is exactly K.

## Complete prime-power admission

Let R=rho_e=sum_i c_i and let R_T,R_P,R_J denote the restricted sums.
The ordered source rows give D x_0=bR, hence E|R. For a binary source,
the integers k_i=(x_i-b)/2 satisfy

```text
2^e_i*k_(i+1)=3*k_i+b*1_(e_i=1).
```

Their complete wrapped equation gives E|R_T. The mask identities at
Y=3 give, modulo E,

```text
3 R_T=5 R_J,             27 R_P=46 R_J.
```

Here 2 and 3 are units modulo E, since E divides D. Target admission
is E|(R+R_P), or E|46R_J. Together with E|5R_J, and gcd(5,46)=1,
this is equivalent to E|R_J. The source has already forced every
other prime power of E and, if 5^a exactly divides E, the power
5^(a-1). Only the final fifth can fail. Equivalently the full multiplier
gives 45 rho_v=68 rho_e modulo D; this congruence alone must not be
cancelled through a nonunit 5.

The carry formula gives rational target states with odd denominator
dividing E. If one start is integral, propagation by the target rows
makes every other state dyadic; intersecting with that odd-denominator
description makes every state integral. The numerator of a positive-word
carry is odd, as is b, so integral target states are odd.

## Exact actual-state condition

Anchor at any first 1-position j. There is no wrapping block at that
cut, so the paired terms give the exact identities

```text
R_T=(5/3)R_J,             R_P=(46/27)R_J.
```

The partial cofactor above has start (x_j-b)/2=bR_T/D. The target
height at j is unchanged, hence

```text
y_j=x_j+bR_P/D
   =x_j+(23/45)(x_j-b)
   =b+(68/45)(x_j-b).
```

Two source 2-steps immediately precede j. Their composition gives
x_j=b modulo 9. Oddness gives 18|(x_j-b). Consequently the displayed
target state is integral exactly when x_j=b modulo 5. Since integrality
of one target phase implies integrality of them all, this condition is
equivalent at all first-one positions. This is a test on the actual
integer source state after all previous prime-power cancellation.

## Strict maximum contraction

Every source state exceeds b. Indeed

```text
L(C-bW)=b(4-2^e)W
```

is nonnegative and not identically zero, and L^(-1) is strictly positive.
This argument also holds for the positive rational cycle of the source
word, independently of integrality.

The proper mask P and its nonempty complement have positive partial
cofactors. If k_i is the partial cofactor normalized by W_i, then
0<k_i<x_i and the exact target state is x_i+k_i when p_i=0, and
(x_i+k_i)/2 when p_i=1.

At first-one positions the centered affine law just proved applies.
At every other p=0 position, both words have only 2-steps until the
next first-one position. Centering at b makes each such step
multiplication by 3/4, so
y_i-b=(68/45)(x_i-b) at every p=0 position. Each follows at least two
completed 2-steps after a source peak. With M=max_i x_i,

```text
x_i-b <= (9/16)(M-b),
y_i-b <= (68/45)(9/16)(M-b)=(17/20)(M-b).
```

At a first-one position put a=x_j-b>0. The next three target states,
all with p=1, are

```text
b+(17/15)a,     2b+(17/10)a,     (7/4)b+(51/40)a.
```

The middle is largest. The source peak at the corresponding block is
(7/2)b+(9/4)a. Direct subtraction shows that the middle target state
is less than b+(17/20) times that source peak's excess over b.
Replacing that peak by M proves

```text
max_i y_i <= b+(17/20)(M-b)<M.
```

No additional size threshold is needed. Together with the unchanged
primitive period and the exact integrality condition, this proves the
card's strict original-rank descent. For b=1 a least nontrivial cycle
therefore cannot satisfy both this block shape and its admission
condition. The proof gives no coverage of other shapes or of a
nonzero first-one residue modulo five.

## Exact evidence and controls

The retained helper `paired_runs.py` under the
[[research/g0_cycles/trace_integrality/cofactor_slices/evidence/_index|cofactor evidence owner]]
reconstructs seven fixed block lists at their minimal positive odd
forcing, including a source with E=25 whose target has denominator five.
It checks the full vector multiplier on forcing and actual cofactors,
every source and target row, the state criterion, strict bound and
primitive periods. Every admitted smoothing receives a complete signed
mass/source certificate. These finite checks support the written proof;
they do not replace it or assert ordinary coverage.

The negative 3x+1 and 3x-1 native controls are outside b>0,D>0 here;
the five-map controls are outside multiplier 3. General profile tests
retain those controls separately. Changed positive forcing is not a
substitute for the b=1 premise in the ordinary application.
