---
name: theory/g0_cycles/L2901_support_cover_obstruction/_proof
desc: "Complete return cone, support-cover exclusion, and an unbounded critical-slope rational family."
tags: []
sources: []
created: 2026-10-26T06:06:41Z
updated: 2026-10-26T06:06:41Z
---

# theory/g0_cycles/L2901_support_cover_obstruction/_proof

***

This proves [[theory/g0_cycles/L2901_support_cover_obstruction/_index|L2901]].
For a source e with total A, put Delta=2^A-3^K and
rho_i=sum_(j=0)^(K-1)3^(K-1-j)2^E_i(j). Its positive rational states are
x_i=rho_i/Delta. A positive synchronous mixture has transported weights
w_(i,j)=c_j 2^(E_j(i)-V(i)), whose row masses are one. Its target values
sum_j w_(i,j)x_(i+j) satisfy the literal target recurrence. No coefficient
denominator restriction is imposed in this obstruction.

## Exact return symmetrization

Fix a source of primitive length K=d*t, total A=d*a. Suppose a positive
synchronous mixture has a target word v of period t and total a. Write
E_j(i) for the source prefix of length i starting at j, V(i) for the target
prefix, and c_j>=0 for the initial weights. The mass equations are

    sum_j c_j 2^E_j(i)=2^V(i),                   (C1)

including sum c_j=1. Define a rotation of coefficient vectors by

    (R c)_(j+t)=2^(E_j(t)-a)c_j.

It preserves nonnegativity. Since V(i+t)=V(i)+a, it preserves (C1), and
R^d=1. Averaging c,Rc,...,R^(d-1)c therefore gives an invariant positive
solution whenever any positive solution exists. For invariant coefficients,

    c_(r+h*t)=z_r 2^(E_r(h*t)-h*a),
    0<=r<t, 0<=h<d, z_r>=0.                    (C2)

Define the trace profile

    q_r(i)=sum_(h<d) 2^(E_r(h*t+i)-h*a).

It obeys q_r(i+t)=2^a q_r(i). Thus (C1) is exactly

    sum_(r<t) z_r q_r(i)=2^V(i), 0<=i<t.        (C3)

After normalizing each column by q_r(0), this is a finite convex-hull problem
with t columns and t rows, the first row all ones. Conversely, any positive
solution of (C3) lifts by (C2) and satisfies every mass equation and the literal
target recurrence, so the characterization is exact. It searches every
positive real coefficient, not a bounded coefficient list. The symmetrization
alone makes no denominator assertion; for d=3 division by d is admissible for
the multiplier-three conductor, but the resulting coefficients still need
their full denominator test.

There is also no untested shorter clock outside the source's primitive
divisors. Any solution of (C1) has
2^V(i+K)=2^A 2^V(i), hence v_(i+K)=v_i. Its primitive length ell divides K,
and A*ell/K is an integer. If gcd(K,A)=3, a proper target therefore has
ell=K/3. Presenting the source repeatedly merely duplicates starting-phase
columns and does not alter this conclusion.

## The complete small-cell test and its uniform three-step consequence

The exact test considers every primitive word in (K,A)=(9,15), all six
positive target words in (t,a)=(3,5), and all real nonnegative solutions of
(C3). Of 2997 primitive words, 198 are feasible and 2799 are infeasible.
Those same 198 are exactly the single-trace constant-odd-mass cases from
the trace test. Mixing several traces supplies no additional source in this
cell. The exact solver tests every linearly independent column subset. This
is complete for nonnegative real feasibility: choose a solution of minimal
support; a linear dependence of its columns has coefficients of both signs
because their first coordinates are one. Moving along that dependence until
one coefficient vanishes gives a smaller support, a contradiction.

This coincidence has a proof for ANY order d when (t,a)=(3,5). If an invariant
positive mixture supports only one residue class r, its normalized trace
already has constant odd mass: normalization expresses every ratio of its
integer masses as a power of two. Otherwise consider a target letter 1. The
identity

    2^v_i=sum_j w_(i,j)2^e_(i+j)

forces every supported source exponent at that phase to equal 1. A target
permutation of (1,1,3) has two such phases; two supported residue classes would
then force all three source residue classes to be identically 1, contrary to
A/K=5/3. A target permutation of (1,2,2) has one such phase. If two residue
classes are supported, those two classes are identically 1; all variation is
confined to the third. The normalized trace weights stay unchanged across the
first two classes and return by cyclic permutation across the third, so their
mass is constant. Three supported classes again force every exponent to be 1.
Thus arbitrary positive mixing cannot enlarge the direct constant-odd-mass
source class for a three-step, total-five target, uniformly in d.

One exact nonbinary obstruction in the test is

    w=(1,1,1,1,3,2,2,2,2),
    min x=39491/13085>3, max x=253081/13085.

The normalized cone columns are

    (1,18/7,64/7), (1,32/9,112/9), (1,7/2,9).

The [shared witness asset](../../../research/g0_cycles/changing_mass_trace/evidence/assets/witnesses.json)
retains an exact separating linear functional for each of
the six target vectors. These functionals are nonnegative on every source
column and negative on the target, independently certifying infeasibility.
The denominator is nontrivial; no integer-cycle premise is instantiated.

## A support-cover obstruction beyond adjacent-exponent rigidity

A simpler sufficient obstruction applies in arbitrary dimension. Suppose
A<2K, gcd(K,A)=3, t=K/3, and EVERY residue class modulo t contains at least
one exponent greater than 1:

    max(e_r,e_(r+t),e_(r+2t))>=2 for every r.   (C4)

Then no positive synchronous mixture has a smaller primitive target period.
Such a target would have period t, total a=A/3<2t, and therefore a letter 1.
After symmetrization, each supported residue class has all three weights
positive. At a target letter 1, condition (C4) forces a positive weight on an
exponent greater than 1, making the convex average of 2^e strictly greater
than 2. This contradicts that target letter. The argument permits arbitrary
large source exponents and arbitrary positive real coefficients.

Finite compositions do not evade it: substituting one positive synchronous
mixture into another again gives such a mixture, because products of positive
weights stay positive and their dyadic transport laws multiply. More explicitly,
if y_i=sum_j w_(i,j)x_(i+j) and z_i=sum_k u_(i,k)y_(i+k), the new weight at
offset ell is sum_(j+k=ell mod K) u_(i,k)w_(i+k,j). Its row mass is one.
Multiplying the two transport identities gives
2^v_i times the next new weight = 2^e_(i+ell) times the current new weight,
where v is the final target word; the intermediate exponent cancels.
Thus these weights obey (C1) for the original source. Repetition
does not evade the primitive-period argument either. This is specifically a
failure of positive synchronous shortening; translations are outside it.

The nonbinary small-cell obstruction satisfies (C4), but it might appear
irrelevant to the large minimum required of an unknown integer cycle. The
following family removes that size objection and the max-two discrepancy
objection simultaneously.

## Critical-slope family with arbitrarily large minimum

Take coprime t>=8,a with 3^t<2^a, and put beta=(a-t)/t in
[5849/10000,5850/10000]. For r=0,1,2 define binary blocks

    B_r(i)=1+floor((i+1)*beta+r/3)-floor(i*beta+r/3),
    0<=i<t.

Each block has total a. At every index at least one block has letter 2:
the three intercepts are spaced by 1/3 and beta>1/3. In this slope interval
the first eight letters are respectively

    B0: 1,2,1,2,1,2,2,1;
    B1: 1,2,2,1,2,1,2,2;
    B2: 2,1,2,2,1,2,1,2.

In B0 replace the initial 1 by 5 and the four 2s at indices 1,3,5,6 by 1.
Call this modified block B0*. Its total remains a. Form w=B0* B1 B2.
The unique 5 proves that w is primitive. Its gcd(K,A) is 3, and (C4) still
holds: at each removed 2, another block has a 2. Hence no positive synchronous
operation, or finite composition of them, shortens this source.
The t-letter window starting at index 1 has total a-4, so its discrepancy
already has magnitude 4; the complementary 2t shift has the same maximal
absolute discrepancy. Thus the whole family lies outside the max-two case.

For a prefix let epsilon_j=E(j)-(a/t)j. The three unmodified mechanical
blocks each start and end at zero error and stay in an interval of length
less than two. The perturbation adds a value between 0 and 4 to the error
within the first block and returns to zero afterwards. Consequently the
range of epsilon over the whole source is less than six. Every cyclic prefix
therefore satisfies

    E_i(j)>(a/t)j-6.

Writing R=2^(a/t)/3>1, the cycle equation gives the explicit sum

    x_i = [1/(3*(R^K-1))] * sum_(j=0)^(K-1) R^j * 2^(E_i(j)-(a/t)*j).

Every last factor is greater than 2^(-6). Evaluating the geometric sum gives,
at every phase,

    x_i > 1/[192*(R-1)]
        >= t*3^t/[192*(2^a-3^t)].               (C5)

The second inequality uses R^t>=1+t(R-1). Reduce the upper fractions
ceil(n*log_2(3))/n to lowest terms a/t. They approach log_2(3) from above;
their reduced denominators are unbounded, since their limit is irrational.
Thus they give infinitely many coprime pairs in the specified interval with
R tending to one. The first bound in (C5) tends to infinity.
This is an unbounded family, not extrapolation from one numerical minimum.
The elementary irrationality here is 2^a!=3^t. The interval location is
also checked exactly by 2^15849<3^10000<2^15850.

The concrete pair (t,a)=(306,485) gives a primitive nonbinary source with
(K,A)=(918,1455). Its minimum exceeds 8000; the conservative lower bound
in (C5) exceeds 1500. Both eligible shifts, 306 and 612, have maximum absolute
discrepancy 4. All 918 exponents are retained in the shared witness asset; the checker
reconstructs every rational state exactly.
Thus neither raising a real lower-size guard nor invoking the max-two
criterion repairs positive trace coverage on this family.

The controls do not contradict this conclusion. It asserts no integral
countercycle, and the +1 positive-integer target domain remains separate.
The literal 3x-1, negative 3x+1, 5x+1 and trivial controls are replayed.
Their repeated presentations do not create a decrease below their original
primitive rank. In particular the multiplier-five cycles have mean exponent
7/3, so the A<2K step forcing a target letter 1 does not apply to them.
