---
name: research/g0_cycles/prime_support_verification/evidence/verify/fixed_template_classification/report
desc: Whole-statement adversarial review of polynomial completion classification, fixed-template integrality finiteness, and the seven-row exception.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T13:22:44Z
---

# research/g0_cycles/prime_support_verification/evidence/verify/fixed_template_classification/report

***

## Subject

**Verdict: refutation-failed.** The fixed-word polynomial classification and
integer-specialization finiteness survive the examination. The supplied
seven-row exception and its complete positive eligibility classification also
survive. This is an ungraded independent report, with no tier assertion.

Reviewer role: an isolated non-author adversarial reviewer, with no role in
constructing the subject and no prior context building on it. The charge was
to find a counterexample or unsupported load-bearing step. Both the freeze
date and examination date are 2026-10-27.

The subject is the statement extraction of
`wiki/theory/g0_cycles/unit_support/L7858_fixed_template_finiteness/_index.md`,
its complete `_proof.md`, and the shared executable evidence listed in
[the subject record](subject.md). The exact statement and proof payloads
are retained at
`assets/frozen/wiki/theory/g0_cycles/unit_support/L7858_fixed_template_finiteness/_index.md.txt`
and `_proof.md.txt`. That record identifies every other mathematical input,
its reading depth, and the runnable commands. The reasoning below and
`main.py` form the independent leg. `reproduce.py` reruns the frozen author
entry point and compares fresh mathematical output.

The fixed word, fixed integer weight vector, and integer evaluation variable
are essential quantifiers. Cycle exclusion and uniform control over changing
words or weights are outside the claim and this verdict.

## Independence

Only the neutral mathematical extraction, its premise statements and rows,
the full verification contract, and relevant evidence/authoring mechanics
were read as mathematical review material. Both subject proofs and every
supplied Python file were read completely. The author evidence was executed
only after copying the extraction. Its mathematical payload stayed unchanged;
generated output was disposable.

There was no exposure to author notebooks, private mathematical explanations,
earlier assessments, subject standing, live proofs, a broad corpus search, or
outside sources. The only requested filing-time communication was the current
L7857/L7859 ledger rows, without mathematical discussion. Operational
instructions and the shared mechanical harness did not supply mathematical
premises. The retained text is the frozen text, with the Markdown filename
suffix convention recorded in the subject inventory. No separate grading or
standing promotion was commissioned or performed.

## (a) Restatement and scope

Fix a finite word a_0,...,a_(l-1) of positive integers for the ordinary odd
shortcut map. Starting from the formal variable X, form each affine state
n_i(X), then its row ratio

    R_i(X)=(3*n_i(X)+1)/(3*n_i(X)).

For each fixed nonzero vector h in Z^l, the rational function

    T_h(X)=1/(product R_i(X)^h_i - 1)

belongs to Q[X] exactly when h is constant +1 or -1 on a single nonempty
contiguous interval and zero elsewhere. In every such case its degree is
exactly one. This concerns a rational-function identity, independently of
whether X lies in an actual positive branch class.

If the fixed vector has sum one and is not a coordinate vector, there are
only finitely many integers N at which the function is defined and takes an
integer value. This includes negative values of T_h; positivity and actual
word eligibility only narrow the set. It is not a uniform bound as words,
weights or their coefficients vary. The zero vector is excluded because it
would make the completion denominator identically zero. For a length-zero
word there is no nonzero vector; for length one the classification is exactly
h=1 or h=-1, and the noncoordinate weight-one clause has no instance.

## (b) Canonical checklist

| Failure mode or named pattern | Verdict and reason |
| --- | --- |
| Almost all upgraded to all | Inapplicable: the classification is algebraic; finiteness follows from exact polynomial divisibility. |
| Induction presupposing termination | Passed: affine recurrences have fixed finite length. No conclusion assumes an integer orbit terminates. |
| Probabilistic or averaging heuristic | Inapplicable: no probabilistic premise or statistical inference. |
| Circular equivalent premise | Passed: the valuation lemma and Bezout reduction are re-derived, without assuming polynomial classification or integer finiteness. |
| Exceptional sets dropped from density arguments | Inapplicable: no density argument; the exceptional integral starts are retained explicitly. |
| Finite verification overreach | Passed: 10056 tests challenge a universal proof; they do not replace it. The seven-row family is complete by a proved divisor reduction. |
| Relaxed/averaged system substituted | Passed: the affine real branch is used only for identities; evaluation at an integer N is kept separate from a rational start and from word eligibility. |
| Model-class transport instead of entailment | Inapplicable: no axiom-system strength or model-class classification is asserted. |
| Uniformity from finitely many family members | Passed: the word, vector and Bezout constant are fixed. No common bound over varying words or cycle-dependent weights is inferred. |
| Extrema in their own units | Passed: the least positive source in the seven-row class is N=327, K=-3, and its completion is negative. All positive eligible K are classified in K-coordinates by exact divisibility. No optimization over words is claimed. |
| Consequence sentences | Passed: finitely many fixed noncoordinate weight-one templates give a finite union of exceptional integer starts. This says nothing about unbounded or cycle-varying templates. The seven-row escape and quoted numerical ceiling were checked separately. |
| Hypotheses actually used | Passed: distinct 3-adic valuations, an odd prime, real split roots, fixed weights, and integral evaluation are all present. Explicit quadratic controls fail when the first two conditions are removed. |
| Composition inherits unproved premises | Passed: L7857 supplies definitions, not an assumed classification theorem. L7859 is a non-load-bearing control citation. The ancillary ceiling uses L7856 in acyclic batch order; see (e). |
| Reproducibility notes | Passed: frozen author evidence and the independent retained programs were executed, including the complete seven-row family and its support. |
| Verifier quotations | Inapplicable in the blind extraction: standing and previous-verdict characterizations were excluded. Later acceptance wording must be checked by its integrator. |
| Verdict words | Passed: refutation-failed is spelled in full. |
| Certified brackets fail loudly | Inapplicable: no numerical enclosure or convergence cap; polynomial and integer calculations are exact. |
| Harness leg has a failing input | Passed: a noninterval vector with constant gap, a quadratic interval completion, a failed Bezout identity, an extra eligible K, or a missing source-prime condition raises or makes a check fail. |
| Gate reads caches | Passed: the replay stages inputs, executes the author program, executes the independent program, and only then compares newly written mathematical sets. |
| 2-adic conjugacy misuse | Inapplicable: exact parity and valuation words are used without transferring a 2-adic dynamics theorem to integers. |

No correlated-sample statistical inference is made. Finite computational
coverage and universal reasoning are separated below.

## (c) Re-derivation of the weakest steps

### 1. The divisor map and degree-one obstruction

Write n_i(X)=alpha_i*(X+b_i). Directly composing each affine branch gives
b_0=0 and

    b_(i+1)-b_i = 2^A_i/3^(i+1).

For i>0, the numerator C_i of b_i=C_i/3^i is a 3-adic unit: its last
recurrence step is 3*C_(i-1)+2^A_(i-1). Hence v_3(b_i)=-i. The zero b_0
has infinite valuation. These roots are distinct and their valuations are
pairwise distinct. The row ratio is (X+b_(i+1))/(X+b_i).

Put h_-1=h_l=0. The exponent at X+b_j in the product ratio is
h_(j-1)-h_j. If every exponent vanished, the endpoint conditions would force
every h_i=0. Thus a nonzero h cannot give an identically unit ratio.

Now assume F=1/(R-1) is polynomial. Then R=(F+1)/F, the two polynomials
are coprime, have the same positive degree d and leading coefficient a, and
all their roots belong to the real rational root inventory. There are at
least two distinct roots across the two polynomials. Choose b_M with least
p-adic valuation v among their b-values; v is finite even if zero is present.

Let H be the polynomial vanishing at -b_M, and G the other one. The
difference H-G is 1 or -1. Evaluating G at -b_M gives

    v_p(a) + d*v = 0,

because every other b has strictly greater valuation. If H also vanished
at -b_r with r different from M, every factor of G(-b_r) would have
valuation greater than v. Its total valuation would be positive, whereas
G(-b_r) is 1 or -1. Therefore H=a*(X+b_M)^d.

The polynomial G=a*(X+b_M)^d plus or minus 1 has no multiple root and has
at most two real roots. Since all d roots must be real, d<=2. If d=2,
its two roots correspond to b_r,b_s with

    b_r+b_s=2*b_M.

Both terms on the left have valuation greater than v. The right has
valuation v because p is odd. This is impossible. Hence d=1. This proof
does not assume a positive leading coefficient, a particular sign for the
b-values, or simple roots before deriving simplicity.

### 2. Recovering precisely the interval vectors

For linear F, R=(F+1)/F has one simple zero and one simple pole, at distinct
inventory roots. Its divisor exponents therefore consist of one +1 and one
-1. Recovering h from successive partial sums of these exponents makes h
equal to +1 or -1 between the two endpoints and zero outside. No separated
blocks, repeated nonzero weight, or constant nonzero vector of greater
magnitude qualifies.

Conversely, for the positive interval i=u,...,v-1 the product telescopes to
(X+b_v)/(X+b_u), so

    T=(X+b_u)/(b_v-b_u).

For its negative the completion is -(X+b_v)/(b_v-b_u). Both are genuinely
linear because b_u and b_v differ. Their weight sums are v-u and -(v-u).
Consequently weight one permits only a positive interval of length one,
the coordinate vectors. This also checks endpoints and reversed orientation.

### 3. Integer specialization and the complete seven-row exceptional set

For any other fixed weight-one vector, put the rational function in reduced
form P/Q with integer coefficients. Its denominator is nonconstant.
Coprimality over Q[X] gives a polynomial Bezout identity; clearing its
coefficient denominators gives U*P+V*Q=c with U,V integral and c a
nonzero integer. At an integer N with Q(N) nonzero and Q(N) dividing P(N),
Q(N) divides c. Therefore |Q(N)|<=|c|. A nonconstant polynomial tends in
absolute value to infinity along integers, giving finiteness. The constant
depends on this fixed word and vector. Roots of Q are excluded; removable
points of the unreduced expression can only enlarge the domain if included,
so they cannot invalidate the finite conclusion.

For the seven-row example, the word has exponent sum 9. Exact checking of
the odd residues modulo 1024 gives the single residue 327. This is complete
modular coverage: adding 1024 to N changes state n_i by
3^i*2^(10-A_i), and the next numerator by a multiple of 2^(a_i+1).
Thus the prescribed exact valuations persist throughout each residue class.
Set K=(N-1095)/256. The word class has K integral and K=1 modulo 4.
Composing the affine states and subtracting the two raw products gives the
polynomial identity

    2*n_7*n_0 - 3*n_4*n_2 = K.

Therefore the generated input and unit-pair parameter are

    n_new=(324K+1387)(576K+2465)/K, T=3*n_new.

Polynomial division by K leaves remainder
C=1387*2465=5*17*19*29*73. For positive sources, the two numerator factors
are positive, so positive output requires K>0. Integral n_new is equivalent
to K dividing C. Of these divisors, precisely those without the factor 19
are 1 modulo 4: the other four primes are 1 modulo 4 and 19 is 3 modulo 4.
This proves exactly 16 positive eligible K, the divisors of 5*17*29*73.
They are prime to 3, n_new is odd and prime to 3, and the raw-gap identity
gives 3*n_new+1=2*n_7*n_0/K with odd integral output.

Integral T alone is equivalent to K dividing 3*C. Besides those 16 divisors,
the positive word class allows K=3*19*d for d dividing 5*17*29*73. For
these 16 extra cases, T is prime to 3 and N is divisible by 3, so they fail
the stated ordinary periodic-source eligibility. The lowest positive source
N=327 has K=-3 and T=-305855; its negative output is not accidentally
counted as eligible. Thus this is a complete divisor argument, rather than
a conclusion from a bounded scan of N.

## (d) Strongest attacks and independent reproduction

The hardest attempted break was a degree-two polynomial F for which both
F and F+1 split over the allowed roots. This would bypass the interval
classification. Such examples exist when a stated hypothesis is removed:
F=X*(X+2), F+1=(X+1)^2 has repeated 3-adic root valuations, and
F=(X+2)*(X+4), F+1=(X+3)^2 has distinct 2-adic root valuations but uses
the excluded prime 2. Both exact counter-controls are tested by the retained
code. Neither comes from the distinct 3-adic ladder of an ordinary word.
The least-valuation-root argument above rules out the same construction
under the actual hypotheses, and excludes higher degree as well.

The author's polynomial test forms rational functions and uses symbolic
cancellation. The independent leg instead computes the endpoint exponent
vector, builds the two disjoint monic root products A and B by rational
coefficient convolution, and tests whether A-B is constant. Because the
root supports are disjoint, gcd(B,A-B)=1. This criterion needs no symbolic
factorization or rational-function cancellation routine. A cancellation
error in the author's algebra system cannot produce agreement by the same
algorithmic path.

All 120 ordinary words of length 1 through 4 with letters in {1,2,3} are
checked. Weights range from -2 through 2 at lengths at most 3 and from -1
through 1 at length 4, omitting the zero vector. The 10056 cases have
2004 polynomial hits, all precisely the signed intervals and all degree one.
Eight additional exact Bezout certificates are checked, including the
seven-row weight vector and larger signed coefficients. These test arithmetic
and exceptional patterns; the universal proof is not inferred from them.

Native signed and multiplier-five controls are reconstructed from the literal
cycles {5,7}, {17,25,37,55,41,61,91}, {1,3}, {13,33,83}, {17,43,27},
alongside the ordinary fixed point 1. There are 314 additional coefficient
tests. The signed native ratio (3n-1)/(3n) has negative reciprocal-gap
parameter; passing to the positive neighbor orientation replaces T by -1-T.
This preserves polynomial degree and finiteness. For an odd prime dividing
an odd multiplier and an offset prime to it, the same affine numerator
recurrence gives distinct valuations. None of the native cycles is excluded.

For the seven-row example, direct ratio arithmetic gives

    T=9643449, 3*3214483+1=2*4821725.

An ordered enumeration of all 343 source-index triples, using literal ratios
rather than the author's Xi formula, finds no new eligible triple output.
The five-factor output is outside those seven rows. The source support is
fixed before generating it and is exactly
{2,3,5,7,13,19,31,67,97,101,211,347,509,1069,10151}. The output support
is contained in this set. The eligible ceiling 2*3^13=3188646 is consistent
with L7856, not a lower bound on supplied rows.

Independent trial-divisor enumeration and direct state equations reproduce
all 32 positive integral T specializations, divided into the 16 eligible
and 16 ineligible cases. As an extra sign check, the code tests all 64
signed divisors of 3*C in the full integer K class. The positive-domain
claim still uses only the positive cases and the explicitly checked negative
output at the smallest positive source. The retained replay compares every
positive (K,T) pair and the entire source support with freshly generated
author output.

The full author entry point passes 27 top-level checks. The independent
program passes six top-level groups, with all inner obligations protected by
exceptions; the retained replay passes its two exact comparison checks.
The programs also pass with Python optimization enabled. No saved result or
float-based approximation contributes to the verdict.

The integrality boundary remains explicit: Bezout specialization requires
integer N. Ordinary eligibility further requires integer T divisible by 3
exactly once, odd T, and positive dyadic exponent. Clearing an offset-47
pair does not turn its gap into the required unit gap. Changing h or the
word with a cycle also changes P,Q and c; finiteness for each fixed template
does not provide a uniform exclusion over that varying family.

## (e) Dependencies and filing-time reading

The polynomial classification and fixed-template finiteness are self-contained
and use no external claim as an unproved premise. L7857 is used for the names
and formulas of ratio completion and Xi. These are well-defined rational
expressions away from zero denominators, checked directly from the literal
ratios. No unproved support or eligibility theorem from L7857 is needed:
the seven-row proof gives its divisor test and output equation, and its
finite support assertion is directly checked.

L7859 occurs as a contextual pointer to an additional offset-47 obstruction.
It is not used in the polynomial lemma, finiteness argument, or seven-row
classification. In particular, removing that sentence leaves each deduction
unchanged. The shared program's concrete offset-47 calculations were rerun,
but this examination issues no separate verdict on L7859. Its citation is
not silently treated as a verified premise.

The final seven-row numerical ceiling is a batch-internal specialization of
L7856. The companion report gives a refutation-failed verdict for that whole
statement before this specialization is used. The verification order is
L7856 followed by L7858; there is no reverse dependency. Any later grade
accepting both reports and this ancillary ceiling must preserve that order.
This does not make the two core statements depend on a cycle-growth premise.

Filing-time ledger reading: the supplied current `wiki/lemmas.md` rows
were looked up on 2026-10-27 at 13:05:33 UTC. Both L7857 and L7859 have
status proved, tier 0, and no stale mark. The exact rows are retained in
`assets/dependency_rows.txt`. Their statements match the frozen contextual
rows. No pending or prospective promotion is assumed; neither assertion is
load-bearing for this subject, for the reasons above.
The code imports the L7850 fixture file as literal input, not L7850 as a
claim premise, and the native equations were independently checked.

## Limits and decision

No statement counterexample, load-bearing proof defect, or unresolved
mathematical dependency was found. **Refutation-failed** is the separate
verdict for the frozen L7858 subject. The claim classifies fixed templates
and limits their integer specializations. It allows isolated exceptions and
leaves cycle-dependent words, weights and coefficients uncontrolled. It does
not exclude an unknown ordinary cycle. No separate grade or standing
promotion accompanies this report.
