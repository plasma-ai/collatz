---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/calibrations
desc: "Exact finite mixing, atlas, chart-height and reset tests with their source domains and failure points."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:19:43Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/calibrations

***

## Complete sources and admission

The39-return and61-return sources are run_zeros_39 and
coprime_contents_61 in matched_paths/evidence/assets/words.json. The
square-free179 source is anchor_counterexample in the enclosing
arithmetic_closure/evidence/assets/fixtures.json, not sparse_certificates_179.
Their canonical counts(k,E) are(258,414),(417,661),(1224,1940), and their
physical minimum floors are5,160,7324 respectively. Every test reconstructs
their complete affine source and actual phase values. All have reduced
denominator greater than one; they are rational calibration cycles.

The18 short sources in evidence/assets/small_sources.json have N=7,9,11
and physical minima below five. They are outside the target source domain.
They nevertheless expose a false admission filter: in each of the first
three seven-return words, phase0 to phase21 with weight14/15 gives a
literal target although gcd(15,D)>1. The actual integer forcing43 source
would have every phase2 modulo15, so the mean is admitted directly by
that residue. The targets do not remove43. This repairs a sufficient-gcd
filter; it does not produce the missing unit target or an integer source.

## Two-path and higher-path tests

For each ordered pair of canonical block-start phases, absorb any common
word into the arcs. The coupling condition for target counts(l,s) is
l-27s=21 modulo42. Enumerate every0<=l<=k and l<=s<=l+E-k satisfying
this condition. These include signed weights, initial even steps and
pure-halving arcs. The39 and61 tests use every ordered pair; the179 test
uses phase zero to every other block start.

| source | allocations | integral Q numerator | literal Q | both arcs literal |
| --- | ---: | ---: | ---: | ---: |
| 39 | 1342480 | 8270 | 20 | 0 |
| 61 | 8476560 | 132 | 0 | 0 |
| square-free179 | 3493306 | 9044 | 1 | 0 |

Every surviving Q in the first and last rows has a nonintegral complement
numerator. Restricting both cuts to odd target phases gives respective
allocation counts1312032,8358444,3476272 and the same20,0,1 literal Q
arcs. Thus the even-cut repair is explicitly tested, not silently excluded.
All8190 binary words of lengths1 through12 are reconstructed by the
decoder as an independent finite regression.

At39-return cuts0,130, r=618475290621/601295421440 gives a literal Q
with counts(129,242). The complement has counts(129,172) and numerator

\[
44900757575979569941750551694126301377940491266728571537775584703093/131072.
\]

This disproves the proposed literal complement, not the source's
integrality. Its mixed initial value has negative dyadic valuation even
on positive ordinary integer lifts of the same source path.

The signed three-path test takes block-start triples with cyclic spacings
1,floor(N/3),floor(N/2), all their rotations, and first two slope
adjustments3^x2^y with |x|<=2,|y|<=4. Singular normalization systems are
outside the finite test. The exact outcomes are:

| source | nonsingular triples | feasible slope pairs | coupled weights | fail numerator | integral nonliteral arc |
| --- | ---: | ---: | ---: | ---: | ---: |
| 39 | 91 | 168318 | 3274 | 3173 | 101 |
| 61 | 183 | 345906 | 7281 | 7281 | 0 |
| square-free179 | 537 | 1016028 | 22230 | 22230 | 0 |

The conditional denominator filter passes1876,7281,13862 of the coupled
candidates respectively; it proves admission only after a literal closed
target exists. No target survives. Allowing even phase cuts on39 changes
none of these failure counts. The other two sources already fail numerator
integrality, which leading halvings cannot repair. These tests do not
cover arbitrary triples, arbitrary slope ratios or arbitrary numbers of paths.

## Stationary root folds

If n divides k and E, put L=k/n,S=E/n,p=3^L/2^S. At cuts t_i with
source slope lambda_t=3^t/2^(sum_(j<t)e_j), use weights proportional to
p^i/lambda_(t_i). Clear a common power of two and three to obtain positive
integers z_i. Set R=sum z_i, N_0=sum z_i rho(rot_(t_i)h), and
J_0=(2^E-3^k)/(2^S-3^L). A root numerator is integral exactly when
J_0 R divides N_0; it must then decode. The next table allows even target
cuts and ranges over every indicated odd phase of the companion h-word.

| complete source | root order | cut sets | integral nonliteral | literal roots |
| --- | ---: | ---: | ---: | ---: |
| 39, all pairs | 2 | 33153 | 141 | 127 |
| 39, all triples | 3 | 2829056 | 413 | 0 |
| admitted square root from39, all triples | 3 | 349504 | 123 | 0 |
| square-free179, all pairs | 2 | 748476 | 1326 | 0 |

The39 square representations give one root rotation class;121 are
source-admitted and none removes43. A restricted block-start triple test
has9139 cut sets and no literal root; it is subsumed by the complete
triple test. The61 companion has coprime counts417,661 and admits no
proper-power word with those same total counts. This is a restriction on
that fixed-count constructor, not on changed counts or same-period43-removal.

## A fractional complement and its smooth rescalings

Let z1=P(z0),z0=Q(z1) be the two mixed arc equations. Their exact
dyadic data for the retained failed complements are:

| source and cuts | v2(Y-X) | v2(r) | v2(z0) | v2(z1) | v2(rho(P)) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 39,0/130, first weight | 17 | -34 | -17 | 0 | -17 |
| 39,0/130, second weight | 17 | -31 | -14 | 0 | -14 |
| 39,7/137 | 6 | -34 | -28 | 0 | -28 |
| square-free179,0/612 | 6 | -363 | -357 | 0 | -357 |

Ordinary positive lifts of the same U path at respective precisions
242,239,242,1337 bits retain these negative mixed valuations. Source
integrality therefore does not make the proposed means integral before
closure and admission have been established. A formal literal affine
word need not be the actual parity path of an arbitrary integer input.

For rescaled coordinates y_i=3^u_i2^t_i z_i, the normalized arc
numerators satisfy

\[
R'_P=3^{u_1}2^{t_0}R_P,\qquad
R'_Q=3^{u_0}2^{t_1}R_Q.
\]

A nonzero literal binary numerator is a ternary unit. Since R_Q is
already a ternary unit, u0=0 and u1=-v3(R_P). Also t0>=-v2(R_P),
t1>=0. For the first three witnesses the ternary shifts are zero. Q can
lose at most2,2,4 final halvings, whereas clearing P needs17,14,28.
For179, v3(R_P)=-44, so (u0,u1)=(0,44) and Q would have616 odd steps.
After stripping its initial t1 halvings, it has at most978 shortcut steps
and its unchanged odd numerator. Exact decoding fails even at that maximum
time. With fixed positive numerator and odd count, reducing total time
only shortens the final halving run and cannot repair this failure.
Thus arbitrary pure powers-of-two-and-three rescaling of these four
candidates fails. Translations, other cuts and higher-path operations
are outside this conclusion.

## Joined charts with even cuts

For the16 retained slopes lambda, each with denominator(lambda/43)
dividing2^9*15, write z=(lambda/43)w+mu. At a source block a and a
binary target of length a+8 with a+4 odd steps and numerator c_B, the
exact edge equation is

\[
\mu'=[3^{a+4}\mu+c_B-\lambda(3^{a+4}-2^{a+4})]/2^{a+8}.
\]

The source fixes w=2 modulo15 and its block parity residue modulo2^(a+9).
The latter is w=2^(a+4)u-43 with u=59*3^(-a-4) modulo32. Enumerate
all offsets in their forced residue class with |mu|<=60 and a=0..4,
and every binary target word of the forced counts. This enlarged graph
has17 mixed recurrent components. The replay retains every actual
binary edge and checks each component's source language.

Allowing even cuts produces real connections, for example a common-offset
component at lambda=2537/960,mu=1577/960 with labels2,3,4. Its pad2
edge begins at an even phase. Other components join0 with4 or1 with4.
Thus absence of such joins in an odd-cut graph is not a general obstruction.
Every mixed component of this precise graph nevertheless lies in a language
already covered by L8680,L8681 or L8685: all labels at least two, alphabet0123,
alphabet0124, or avoidance of04 and14. A closed graph walk cannot leave
its strongly connected component. The finite extension gives no new
uncovered source language; no arbitrary-chart impossibility follows.

## Adaptive traces, height certificates and reset

The four complete sources are39,61,square-free179 and the grouped word
(304)(314)3^41(32)^7. The initial charts are identity and
(59X+35)/24, G=(3230X+419)/2187, H=(4031X+911)/1536,
(278X-49)/81,(155X+26)/81,(65X+44)/27. At phase zero and the minimum
canonical phase, these give56 specified traces. A necessary initial power
of two clears the chart's dyadic denominator before reading target parities.
The40E-step bound is a finite first test, never a divergence test.

Every identity trace returns to the original full2k-odd source. The six
other charts on39 give258-odd targets. On grouped61 the centered and H
charts give417-odd targets. The other32 traces have no recurrence within
the bound but all yield absorbed subunit certificates within4E steps.
At phase zero the G certificates on61,179,grouped61 occur at199,115,43
shortcut steps; ordinary source cylinders already exclude those source
heights at9,16,11 bits respectively. L11801 explains that domination
without assuming these numerical examples.

Exact integer physical prefixes04,14,304 start at1219997,813331,
2186921423 and keep both matched physical strands integral. Their G
targets reach the trivial cycle after150,151,137 shortcut steps. These
transients show why local integrality cannot replace full cyclic closure
or the nontriviality requirement of a descent.

L11802 gives the literal04/14 repair into J=(G+5)/9. No J-to-G/A/B
reset occurs among all2800 nonempty padding strings of lengths at most4
over0..6. Nor does a reset occur within one source circuit after any of
the3,4,2 defects of61,179,grouped61 respectively:1021 prefixes in total.
The late-defect word(4,3^51,2^8,0) has no G certificate byE=661,
but has one at685; its repaired literal word has an unadmitted new fixed
point between3 and4. The [nine-block reset](chart_components/reset.md)
and [five-state component](chart_components/component.md) give compatible
returns on explicit source languages; the latter repairs this late-defect
calibration. Uniform ordinary-source coverage remains open. The finite
failures do not justify replacing the shared source by an unrelated rational
fixed point.

**Standing.** All computations are exact author checks. The finite domains,
algorithmic reductions and controls are retained; successful replay gives
no independent tier and supplies none of the remaining uniform existence
statements.
