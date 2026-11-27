---
name: theory/g2_divergence/L4711_integer_congruence_envelope
title: Positive and integer-sensitive binary congruence envelopes
desc: Positive forms detect positive rational sources, while excluding only positive integer roots gives an exact ordinary-integer realization criterion.
tags: []
sources: []
id: L4711
statement: >-
  Let xi be a 2-adic integer, M>=1 and N=2^M. Let Qplus_M be the
  maximum of N/(A+B) over integers A>=1,B>=0 with A*xi+B=0 modulo N,
  and let h_M be the minimum of max(b,c) over positive integers b,c
  with b*xi=c modulo N. Then h_M>=Qplus_M>=min(h_M,sqrt(N))/2,
  and Qplus_M tends to infinity exactly when xi is not a positive
  rational. Let Qint_M instead maximize N/(A+abs(B)) over integers
  A>=1,B with A*xi+B=0 modulo N whose affine form has no positive
  integer root. Then Qint_M tends to infinity exactly when xi is
  not a positive ordinary integer. At xi=n>=1 one has Qint_M<=n.
  A primitive pair oriented with A>0 has no positive integer root
  exactly when B>=0 or A>1. Dividing any admissible pair by its full
  gcd g, and replacing M by max(0,M-v2(g)), preserves admissibility
  and does not decrease quality. An unbounded-quality sequence
  therefore yields primitive admissible forms at cofinal precision.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:20:00Z
updated: 2026-10-27T22:20:00Z
---

# Positive and integer-sensitive binary congruence envelopes

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded proof by Plasma AI, tier 0.
No independent examination is claimed.

The maxima exist: each admissible set is nonempty, its integral height
has a minimum, and maximizing quality means minimizing that height.
For example, (N,0) is admissible in both sets. Congruences are at the
one compatible residue of xi. They do not introduce different ordinary
sources at different precisions.

## The positive envelope

The lattice Lambda_M={(A,B): A*xi+B=0 modulo N} has determinant N.
For a minimizing positive pair (b,c), the number bB+cA is a positive
multiple of N whenever A>=1,B>=0 belongs to Lambda_M. Hence

$$N\le bB+cA\le h_M(A+B),\qquad Q^+_M\le h_M.$$

There is a nonzero lattice vector (u,v) with both coordinates of
absolute value at most sqrt(N). Here is the closed-box argument:
a box of side slightly greater than sqrt(N) has area greater than the
lattice covolume. Folding it into a fundamental domain gives two points
with the same image. Their nonzero difference is a lattice vector in
the corresponding centered box. Letting the excess tend to zero and
using lattice discreteness gives the stated bound.
Orient u>=0. A nonzero vector with u=0 has |v|>=N>sqrt(N), so u>0.
If v>=0, its quality is at least sqrt(N)/2.

Otherwise write it as (b,-c), with b,c>0. Divide to make this vector
primitive in Lambda_M, retaining membership in that lattice. It extends
to a lattice basis, whose other vector can be oriented to have determinant
N with (b,-c). Its translates by integer multiples of (b,-c) satisfy

$$bB+cA=N.$$

Put m=max(b,c)<=sqrt(N). If m=b, select the translate with 1<=A<=b;
then B>=0 and A+B<=b+N/b. If m=c, select 0<=B<c; then A>0 and
A+B<=c+N/c. Positivity in both cases uses bc<=N. These are integral
lattice vectors, and their height is at most 2N/m. Since every such
positive (b,c) has m>=h_M, this proves

$$Q^+_M\ge\tfrac12\min(h_M,\sqrt N).$$

The feasible sets for h_M shrink as M increases, so h_M is nondecreasing.
If it is bounded, some bounded pair (b,c) is valid at arbitrarily large
precisions, hence b*xi=c in Z_2. Conversely a positive rational xi=c/b,
in lowest terms with odd b, bounds h_M by max(b,c) for every M.
The two envelope inequalities now prove the first equivalence.

For a fixed reduced positive c/b the sharper limit is
Qplus_M -> max(b,c). Indeed bB+cA=N has nonnegative integral solutions
with A>0 and height N/max(b,c)+O(1), by choosing the coordinate opposite
the larger coefficient in one bounded residue interval. The upper bound
is max(b,c). This is a limit, not an assertion of finite equality.

## Excluding only positive integer roots

For primitive A>0, an integral positive root requires A to divide B.
Primitivity then forces A=1; the root is positive exactly when B<0.
Thus mixed signs are allowed when A>1. For a nonprimitive pair the
equivalent condition is that -B/A is not a positive integer.

At xi=n>=1 an admissible form has nonzero integer value An+B, divisible
by N. Consequently

$$2^M\le |An+B|\le n(A+|B|),\qquad Q^{\rm int}_M\le n.$$

If xi is not positive rational, Qint_M>=Qplus_M tends to infinity by
the first part. If xi=c/b>0 is reduced and nonintegral, then b is odd
and b>1. The fixed primitive form (b,-c) is admissible on every positive
integer, vanishes at xi, and has quality 2^M/(b+c). This proves the
second equivalence, including nonpositive rational sources.

Now divide an admissible pair by g=gcd(A,B)>0 and put
M'=max(0,M-v2(g)). The primitive form is still admissible and is
congruent to zero at xi modulo 2^M'. If v2(g)<=M, its new quality is
the old quality multiplied by g/2^v2(g)>=1. If v2(g)>M, the ratio is
g/2^M>=1 instead. Primitive height is at least one, so unbounded
quality forces unbounded, indeed cofinal, resulting precision. This
does not preserve an arbitrarily prescribed precision M.

## Boundary cases and scope

At n=27,M=5, h_M=6 via (b,c)=(6,2), although 2^M>n. The sufficient
eventual threshold for h_M(n)=n is 2^M>n(n-1): a smaller positive
pair has 0<bn-c<n(n-1), except for the vacuous n=1 case. At n=3,M=4,
Qplus_M=8/3, attained by (5,1). At xi=-5,M=6, (b,c)=(11,9) gives
h_M=11; the valid general bound for xi=-a is h_M>=2^M/(a+1).

The integer-sensitive criterion is an arithmetic equivalence, not a
construction from divergent Collatz dynamics. It places no restriction
on positive noninteger rational or negative integer realizations.
The signed source -5 retains the form (1,5), and the positive rational
source 1/7 retains (7,-1). Neither form contradicts its own source.
The same congruence argument applies to the 3x-1 and 5x+1 controls;
there is no dynamical exclusion without an additional supplier.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integer_directions|integer-direction construction]]
states that missing input, and the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|finite evidence]]
checks all residues through M=8 and the explicit counterexamples.
No finite test replaces the argument above.

## Roadmap

The stated envelopes and realization criteria are proved at author
standing. Their use toward L528 still requires actual ternary H2 and
divergence to supply admissible forms of unbounded quality. A congruence
envelope bounds a constrained image family from above; it does not
establish attainment in that family or a coefficient-price bound.
