---
name: research/g0_cycles/prime_support_verification/evidence/verify/integer_neighbor_count/report
desc: Whole-statement refutation attempt on the integer-neighbor bound, its least-unit proof, and the complete finite enumerations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T13:22:42Z
---

# research/g0_cycles/prime_support_verification/evidence/verify/integer_neighbor_count/report

***

## Subject

**Verdict: refutation-failed.** The frozen statement and its completed
least-unit/counting argument survive this examination. The separate finite
enumeration reduction also survives. This report is an ungraded independent
examination and makes no tier assertion.

Reviewer role: an isolated non-author adversarial reviewer, commissioned to
find counterexamples or unsupported load-bearing steps. The reviewer neither
constructed these subjects nor previously built on them. The examination and
the freeze date are 2026-10-27.

The subject is the statement extraction of
`wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index.md`,
the complete mathematical argument in the corresponding `_proof.md`, and the
code and mathematical inputs enumerated in [the subject record](subject.md).
The exact statement and proof payloads are retained at
`assets/frozen/wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index.md.txt`
and `_proof.md.txt`. The subject record identifies every other frozen input,
the reading depth, and full rerun commands. Independent reasoning is below;
`main.py` is the independent exact leg and `reproduce.py` performs a fresh
author replay and comparison.

This review covers integer neighbor parameters, both stated prime
orientations, the least-unit lemma including nonsquarefree radicands, and the
proof's finite-count assertions. It is not a cycle-exclusion verdict or a
novelty assessment.

## Independence

The mathematical context consisted of the commissioned neutral extraction:
the two statement/proof subjects, their shared executable evidence, and the
two contextual statements/rows L7857 and L7859. The entire allowed mathematical
packet was read. No author notebook, private mathematical explanation, earlier
assessment, subject standing, live proof, broad corpus search, or external
source entered the review. Only the current L7857/L7859 ledger rows were
requested for the filing-time dependency check, without mathematical discussion.
Operational instructions and mechanical evidence support supplied no theorem.

The frozen payloads were copied before execution. Author output was disposable;
the source payloads stayed unchanged. The retained snapshots preserve the
examined text, with only the Markdown filename suffix transformation stated in
the subject record. There was no excluded mathematical communication or search
exposure. No grading was commissioned or performed.

## (a) Restatement and scope

For every finite set S of rational primes containing 2, write s for its
cardinality. Count each positive integer t once when t and t+1 have no prime
factor outside S. The number of such t is at most

    B(s) = 2*3^(s-1) - 2^(s-1).

For each fixed odd prime p in S, separately restrict to t divisible by p
exactly once, or to t+1 divisible by p exactly once. Each restricted set has
at most 2*3^(s-2) members. There is no oddness requirement on n=t/p or
n=(t+1)/p in the statement. Adding the ordinary-row oddness restriction only
shrinks the set.

The minimum support is S={2}, with s=1 and B(1)=1. The p-restricted clause
has no instance there. Counting starts at t=1; t=0, negative t and rational t
are not in the domain. The fixed support cannot depend on a newly generated
parameter. No lower bound on how many pairs an orbit supplies is asserted.

## (b) Canonical checklist

| Failure mode or named pattern | Verdict and reason |
| --- | --- |
| Almost all upgraded to all | Inapplicable: the argument injects every admissible integer t into a finite label set. |
| Induction presupposing termination | Passed: least u exists by well-ordering of a nonempty solution set. No orbit-termination assumption is made. |
| Probabilistic or averaging heuristic | Inapplicable: all arguments and computations are exact. |
| Circular equivalent premise | Passed: the least-unit argument is proved directly; neither a preexisting S-unit count nor this bound is assumed. |
| Exceptional set discarded from density argument | Inapplicable: no density argument; square labels, s=1, and both orientations are handled explicitly. |
| Finite verification overreach | Passed: universal injection is proved separately. Complete finite counts use an explicit reduction, independently reproduced without its index cutoff. |
| Relaxed/averaged system substituted | Passed: x=2t+1 and its coefficient are integers. No rational or density model replaces them. |
| Model-class transport instead of entailment | Inapplicable: no axiom-system or certificate-class strength comparison is asserted. |
| Infinite-family uniformity from finite instances | Passed: the label inventory depends only on s, not prime sizes. Test supports do not establish that uniformity. |
| Extrema checked in their own units | Passed: all seven maxima were recomputed as integer parameters t; B(1)=1 and B(2)=4 are attained on the displayed supports. Optimality for every s is not claimed. |
| Consequence sentences | Passed within the stated distinct-parameter meaning: fixed-support generation can add at most B(s) distinct t. This is no running-time bound for a procedure that repeats old values. Row counts are not multiplied by six symmetries. |
| Hypotheses actually used | Passed: S is finite and fixed, contains 2, t is positive integral, and v_p(t) or v_p(t+1) equals one in the refined clause. |
| Composition inherits unproved premises | Passed: no external unproved assertion is needed; see (e). The computational support imports definitions, not another claim's truth. |
| Reproducibility notes | Passed: the documented author command was run from the copied layout; the retained full replay and independent commands also pass. |
| Verifier quotations | Inapplicable to this blind subject: own standing and previous-verdict prose were excluded. An integrator must check any later characterization against this report. |
| Verdict words | Passed: this report uses refutation-failed in full. |
| Certified brackets fail loudly | Inapplicable to real enclosures. The independent continued-fraction and modular-rank caps raise on exhaustion; no capped partial census is reported complete. |
| Harness leg has a failing input | Passed: an extra or missing neighbor breaks set equality; a smooth coefficient at power m>1 breaks the least-unit screen; a wrong label or norm raises. Smoothness explicitly rejects 7 on support {2,3}. |
| Gate reads caches | Passed: the retained replay executes generators before comparing their output. No saved PASS record is a premise. |
| 2-adic conjugacy misuse | Inapplicable: powers and divisibility are used on actual integers, without transport from a 2-adic shift. |

No statistical inference is made, so correlated-sample issues are inapplicable.
The computational coverage below is distinguished from the universal proof.

## (c) Re-derivation of the weakest steps

### 1. Why supported coefficients force the least unit

Assume D is positive and nonsquare and has a positive integer norm-one
solution. Choose one with smallest x-coordinate, epsilon=u+v*sqrt(D).
Every other positive unit alpha can be divided by an integral power of
epsilon to put w in [1,epsilon). Both w and its inverse remain in
Z[sqrt(D)], because epsilon has integral inverse u-v*sqrt(D).
Its coefficients are

    a=(w+w^(-1))/2, b=(w-w^(-1))/(2*sqrt(D)).

If w>1, b is a positive integer and a<u, contradicting minimality. Therefore
w=1. This establishes the positive-unit power description without assuming
Pell solvability for every D and without a squarefreeness hypothesis.

Suppose alpha=epsilon^m with m>1. For a prime ell dividing m, the coefficient
y_ell divides y_m. The integer U_ell=y_ell/v is greater than one and, modulo
any prime p dividing D, satisfies

    U_ell = ell*u^(ell-1) (mod p).

Since u is prime to D, the only possible prime of D in U_ell is ell. A
D-supported y_m would therefore make U_ell an ell-power. For ell=2,
U_2=2u has a prime of u outside D. For ell=3,
U_3=(2u-1)(2u+1), two coprime integers greater than one, cannot be a
3-power. For ell>=5, if ell is absent from D there is no permitted prime;
if ell divides D, the first binomial term has ell-valuation one and every
other term has valuation at least two. Thus U_ell has ell-valuation one but
is larger than ell, another contradiction. Hence m=1.

The special treatment of 3 is essential. For D=6 and epsilon=5+2*sqrt(6),
U_3=99 has 3-valuation two. Its factor 11, absent from D, still defeats the
support condition. The argument does not use the false lifting rule suggested
by ignoring that factor.

### 2. Labels, square exceptions and both orientations

In z=4t(t+1), replace each positive odd prime exponent by 1 and each
positive even exponent by 2, leaving a zero exponent zero. The resulting
integer D and the residual square y^2 satisfy

    (2t+1)^2 - D*y^2 = 1,

and every prime of y divides D. If D were square, t(t+1) would be a square;
it lies strictly between t^2 and (t+1)^2. The least-unit result therefore
identifies 2t+1 uniquely from D. Equal labels cannot represent distinct t.

There are two possible 2-labels and three labels for each remaining prime.
Exactly 2^(s-1) of these label vectors are squares: the 2-label is 2 and
each other exponent is 0 or 2. Removing these gives B(s). This also proves
the s=1 endpoint directly. For odd p, either orientation with valuation one
fixes the p-label to 1, leaving at most two times 3^(s-2) labels. This
argument does not impose the extra odd-input condition appearing in an
ordinary-row application.

This is a finite inventory of distinct parameters. An implementation that
keeps applying the identity operation can of course run forever; the proof's
termination sentence is a saturation assertion, not a claim about such an
implementation or the number of attempted operations.

### 3. The finite Pell certificate and a different complete census

For the author's squarefree D, every solution is a power of its least unit.
Modulo an odd p, the vanishing coefficient positions form a subgroup: a
vanishing coefficient has unit x-coordinate, so multiplication and division
preserve coefficient vanishing. A first vanishing index r exists by index
p in the ramified case, p-1 in the split case, or p+1 in the nonsplit case.
Thus p divides y_m exactly when r divides m.

Lifting starts at an actually p-divisible y_r. In the binomial expansion,
index multiplication by a p-unit preserves its valuation; multiplication
by p increases it by one. All later terms have strictly larger valuation,
including the last term for p=3 because y_r is already divisible by 3.
At 2 the doubled coefficient 2*x_m*y_m gives the stated two parity cases.
Consequently, for an S-supported y_m,

    y_m <= K*m, K=product p^(v_p(y_r)-v_p(r)).

The exponents are nonnegative. Also y_(m+1)>=2*y_m and y_1>=1.
Combining 2^(m-1)<=K*m with m<=2^(m/2) for m>=4 gives the claimed
finite index bound; indices 1,2,3 are included explicitly. The continued
fraction minimality argument is valid: the two neighboring convergent vectors
are an integral unimodular basis, their approximation errors have opposite
signs, and the denominator ordering yields the determinant contradiction
written in the proof. Pell's approximation has the required strict bound.
No finite cap is used to assert universal solvability.

The independent census instead writes each ternary label as D=d*f^2,
where d is squarefree and f is a product of the primes labeled 2. Integer
units for D are exactly the units for d whose coefficient is divisible by f.
For each p dividing f, compute the first zero index by the scalar recurrence
y_(j+1)=2*u*y_j-y_(j-1) modulo p. The least admissible index is the least
common multiple of those ranks. Binary exponentiation produces the least
unit for this label; its coefficient is divided by f and tested directly
for support and odd x. There is just one candidate per label. The least-unit
lemma proves completeness of this enumeration.

This route does not compute valuation constants K or the author's index
cutoff M and never searches all indices through M. A mistake in those
constants or that cutoff cannot silently remove the same solution here.
The two routes share elementary Pell arithmetic and the reviewed mathematical
facts, not copied author routines. A third leg generates smooth integers
themselves through the independently obtained maximum and checks adjacency,
without any Pell algorithm. Its bounded coverage is explicitly not a proof
that no larger parameter exists.

## (d) Strongest attacks and exact outcomes

The strongest universal attack targeted nonfundamental powers with all
coefficient primes already in D, especially ramification at 3 and
nonsquarefree D. The explicit D=6 cubic example defeats a naive valuation
shortcut, but its factor 11 prevents a counterexample to the actual lemma.
The general prime-index argument handles every m>1. The independent code
also directly finds least solutions by scanning coefficient y for all
43 nonsquare radicands 2<=D<=50 and screens their first 15 powers, 645
instances. This includes D=12 and D=18. The author's larger 7170-instance
screen was rerun, not read from a cache.

The independent full label census and the author census agree on every
parameter, not just their cardinalities:

| S | Count | Largest t |
| --- | ---: | ---: |
| {2} | 1 | 1 |
| {2,3} | 4 | 8 |
| {2,3,5} | 10 | 80 |
| {2,3,5,7} | 23 | 4374 |
| {2,3,5,7,11,13,17} | 108 | 336140 |
| {2,3,5,11,13,83} | 36 | 8168445 |
| {2,3,5,17,43} | 20 | 1376 |

The direct smooth-integer leg agrees with each entire returned set. Every
odd p in each support was tested in both valuation-one orientations. The
author's shared full entry point completes all 27 top-level checks, including
the equality of its orbit-of-7 closure to the 108-element set. The independent
leg completes 18 top-level checks; the fresh reproduction completes its
seven-set comparison. Inner obligations use exceptions and survive Python
optimization.

Native controls were recomputed from their literal equations: the ordinary
fixed point 1, the signed cycles {5,7} and {17,25,37,55,41,61,91}, and the
multiplier-five cycles {1,3}, {13,33,83}, and {17,43,27}. For offset -1 the
positive neighbor parameter is 3n-1, not 3n. The corresponding restricted
bound is the t+1 orientation. All controls fit the bound, as expected; no
sign-separation conclusion is drawn.

The integrality distinction is substantive. On S={2,3}, the seven distinct
positive rational parameters 1,2,3,8,1/2,1/3,1/8 all have S-supported
numerators and denominators for themselves and their successors. They exceed
B(2)=4. Thus extending this integer count to positive rational unit pairs
would be false. Neither the proof nor this verdict makes that extension.

## (e) Dependencies and filing-time reading

No external claim assertion is load-bearing for L7856. The proof reconstructs
the unit argument and the finite enumeration; it assumes neither an S-unit
theorem nor a primitive-divisor result. The frozen fixture file under
L7850 is executable input defining literal examples, whose equations were
rechecked, not an appeal to L7850 as a proved theorem.

L7857 supplies completion terminology in the shared evidence. Its support
and eligibility assertions are not used to prove the integer-neighbor bound;
the executable finite checks test their own literal arithmetic. L7859 is
contextual to the other subject's control discussion and is not consumed here.
Their current rows are checked at filing, but neither can create a tier-0
load-bearing premise in this argument.

Filing-time ledger reading: the supplied current `wiki/lemmas.md` rows
were looked up on 2026-10-27 at 13:05:33 UTC. Both L7857 and L7859 have
status proved, tier 0, and no stale mark. The exact rows are retained in
`assets/dependency_rows.txt`. Their statements match the frozen contextual
rows. No pending or prospective promotion is assumed; neither assertion is
load-bearing for this subject, for the reasons above.

Within this batch, L7856 is examined before L7858's ancillary numerical
ceiling, which specializes this bound. There is no reverse dependency.
Any later grading that accepts that ancillary comparison must preserve this
acyclic order. No assertion about the theorem L526 is consumed or established.

## Limits and decision

No statement counterexample, load-bearing proof defect, or unresolved
mathematical dependency was found. **Refutation-failed** is the separate
verdict for this frozen L7856 subject. The theorem bounds how many integer
neighbors can inhabit a fixed prime support. It does not show that any
nontrivial cycle would supply more than that number, and it does not certify
arbitrary repeated computations as terminating. A distinct grader would be
required before any standing promotion.
