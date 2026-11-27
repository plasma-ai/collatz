---
name: research/g0_cycles/nonlinear_supported_generation/transfer_limits
desc: "Precise affine, polynomial, reciprocal and arc restrictions; rational interpolation repairs and a finite balance-family test."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# research/g0_cycles/nonlinear_supported_generation/transfer_limits

***

The word law, with positive exponents, is

$$
F_w(x)=\frac{m^Kx+cC(w)}{2^A},\qquad
D(w)=2^A-m^K,\qquad x_w=\frac{cC(w)}{D(w)}.
$$

An ordinary integer fixed point exists exactly when $D\mid cC$.
Rotated carries satisfy $mC_i+D=2^{a_i}C_{i+1}$, so the condition
propagates to all phases. With odd $c$, the integral phases are odd;
positivity is $c/D>0$. This is the arithmetic that a construction must
establish, not a theorem prohibiting its derivation from source structure.

## An insufficient premise is not a universal independence theorem

L9088's supported M17 trade proves that support, quadratic escape and prime
balance do not imply ordinary closure **in general**. It does not say that
every combination of source-conditioned support and occupation hypotheses
fails to force the conductor. For example, a single positive literal row
whose ordinary endpoints have identical prime vectors has equal endpoints;
it is the fixed row $1\to1$. Independent whole-state valuation columns
can likewise turn prime balance into vertex balance. Neither observation
supplies a nontrivial target, but both rule out the overstrong universal
wording that support conditions can never decide integrality.

## Affine transfer and rational interpolation

[[theory/g0_cycles/nonlinear_supported_generation/L9089_affine_block_integrality/_index|L9089]]
gives exact common affine block conjugacy and its localized denominator
integrality theorem. The F13-to-F17 control is integral but introduces
17 and 43. The source support does not pay those primes.

For multiplier 3 and offset 1 with arbitrary rational coefficients,
suppose $w=(1)v$ and $w'=(1)v'$
have equal clocks and positive rational starts $x,y$. Set

$$
\lambda=\frac{y+1}{x+1},\qquad H(t)=\lambda t+\lambda-1.
$$

$H$ fixes $-1$, the fixed point of the first branch. It conjugates
that branch and the two full word maps, since the latter have equal
slopes and their fixed points are mapped. Cancelling the first branch
also conjugates the remaining blocks. Thus this unrestricted two-block
construction exists for any prescribed pair of such rational cycles.
It does not select an ordinary target from an unknown ordinary source.

Three exact transfers illustrate why a bounded-denominator terminal
classification needs its precise scope:

| Source word | Target word | $H(x)$ | Source and target at the chosen phase |
| --- | --- | --- | --- |
| $(1,1,1,3,1,3)$ | $(1,1,1,1,1,5)$ | $(4x-1)/5$ | $181/59\to133/59$ |
| $(1,1,2,1,1,1,3,4)$ | $(1,1,2,1,1,1,1,6)$ | $65x/67-38/737$ | $8761/9823\to7993/9823$ |
| $(1,1,1,2,2,1,1,6)$ | $(1,1,1,1,1,1,1,8)$ | $(2032x-141)/2173$ | $8561/26207\to6305/26207$ |

In the first, denominator 5 shares the unreduced conductor 295 but not
the reduced denominator 59. The last scalar denominator exceeds 2000.
All three targets satisfy the full reduced-fraction test. They remain
rational objects. Absence of a smaller word inside a specified same-clock,
denominator-bounded record set is an extremal definition, not an exclusion
of all source-conditioned arithmetic constructions. Imprimitive presentations
must be included if that extremal assertion quantifies over all words.

[[theory/g0_cycles/nonlinear_supported_generation/L9090_primitive_offset_support/_index|L9090]]
adds a useful exact restriction: when $d'\mid d$, primitive offset-$d$
support containment forces $d'=d$. Strict denominator decrease introduces
a common prime absent from all source numerators. Equal denominators still
do not imply support. None of these offset tests is a unit-source theorem.

## Polynomial maps and a fixed-root hybrid

If a degree-$d$ nonconstant polynomial $H$ satisfies
$H F_w=F_{w'}H$, comparison of leading coefficients gives

$$
\left(\frac{m^K}{2^A}\right)^d=\frac{m^{K'}}{2^{A'}},
\qquad (K',A')=d(K,A).
$$

The mean is unchanged. Centering at the fixed points gives
$G(ru)=r^dG(u)$ with positive rational $r\ne1$, so only the
degree-$d$ term survives: $H(x)=y_0+q(x-x_0)^d$.
For $d\ge2$, the coefficient of $x^{d-1}$ determines $x_0$;
multiple source blocks intertwined by the same $H$ must therefore share
that fixed point. This restriction concerns a global polynomial identity,
not nonlinear identities evaluated only on actual source states.

A single-type polynomial transfer can still map distinct actual cycles:
for multiplier 5, source word $(1,1,5)$, target word $(1,3,3)$
presented twice, and

$$
H(x)=(x-13)^2+17,
$$

the identity $H F_w=F_{w'}H$ holds. The target is built into $H$
and introduces new primes, so this is not a source-forced supported
constructor. It refutes literal impossibility, while preserving the
mean restriction.

The fixed-root affine version at $-1/m$ with a $\{2,m\}$-unit
slope is exactly rigid by
[[theory/g0_cycles/nonlinear_supported_generation/L9091_fixed_root_word_rigidity/_index|L9091]].
The finite normalized-carry test covers all 17576 words with $K\le8$
and $K\le A\le2K$. Allowing other slope primes leaves that theorem's
hypotheses, but neither a paid scalar nor rational interpolation pays
the intermediate states.

## Changed clocks by closing an old arc

For an actual source arc $v$ from $n$ to $p$, with data $A,K,C,D$,

$$
x_v=n+\frac{2^A(p-n)}{D}.
$$

Since $D$ is odd, for integer endpoints its closure is integral
exactly when $D\mid(p-n)$. At offset 1 and $D>0$ it is positive.
If $p<n$ it is smaller than the chosen start; this alone does not
put it below the whole source minimum or exclude fixed 1. Selecting
a useful larger-conductor arc remains open.

The M17 arc $37\to55\to41$ with word $(1,2)$ closes at 5 under
offset $-1$, as in L9087. Its conductor is $-1$ and its sign cannot
be discarded. The positive unit-conductor landing offers only fixed 1:
the solutions of $|2^A-3^K|=1$ for positive $A,K$ are
$(K,A)=(1,2),(1,1),(2,3)$.
For $2^A-3^K=1$, parity modulo 3 makes $A$ even; factoring
$(2^{A/2}-1)(2^{A/2}+1)=3^K$ forces the smaller factor to be 1.
For $3^K-2^A=1$, $A=1,2$ are immediate. If $A\ge3$, reduction
modulo 8 makes $K$ even, and factoring
$(3^{K/2}-1)(3^{K/2}+1)=2^A$ forces the factors to be 2 and 4.
This closes only the unit-conductor proposal.

## Reciprocals and balanced families

The complete reciprocal construction $L/n_i$, with $L$ the state lcm,
automatically pays support but fails at ordinary adjacency for primitive
period at least three by
[[theory/g0_cycles/nonlinear_supported_generation/L9092_full_reciprocal_obstruction/_index|L9092]].
The obstruction does not cover proper subsets, divisors or other
state-dependent products; those are distinct operations.

The positive logarithm argument of
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
can be consumed conditionally for a positive native prime-balanced family
whose every row input is at least 33: its row product gives the same
sector and logarithm estimates. The separate finite-descent argument
forcing minimum at least 33 on a **cycle** does not force this condition
on an arbitrary family. The bound is on minimum, not maximum or period.

As a finite count/size test, use exactly the 25-row native M17 pool in
`evidence/assets/faces.json`, impose nonnegative integer occupation,
nonzero total count, and zero valuations away from 2 and 3. The minimal
row counts for lower input threshold $T$ are:

| $T$ | 1 | 2 | 5 | 6 | 9 | 17 | 18 | 33 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Minimum count | 1 | 2 | 2 | 7 | 7 | 7 | 19 | 19 |

The retained assets give explicit primal witnesses. Replay checks every
integer identity and uses single-threaded Z3 to exclude all smaller totals
on this exact finite pool; no neighbor completeness is assumed. The
two-row witness is M5. At threshold 17 a seven-row witness is not a cycle;
raising the threshold to 33 gives a nineteen-row witness, not a reduction
of the seven-row source. This is a minus-one control: the positive
logarithm consumer is not applied to it. The sought positive count/minimum
combination remains unknown.
