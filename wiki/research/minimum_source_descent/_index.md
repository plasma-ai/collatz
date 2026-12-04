---
name: research/minimum_source_descent
desc: "Minimum-restricted Z9 exclusion and H1 scaling descent, with exact head classifications and open source incidence."
tags: []
sources: []
created: 2026-10-29T12:42:19Z
updated: 2026-10-29T22:33:34Z
---

# research/minimum_source_descent

[[research/_index|..]]

[[research/minimum_source_descent/conditioned_heads/_index|conditioned_heads/]]: Conditioned inverse heads, rare paid cylinders and the remaining first-event estimate.

[[research/minimum_source_descent/evidence/_index|evidence/]]: Exact reproducible head, compiler, switching and native-incidence checks, with explicit finite scope.

[[research/minimum_source_descent/finite_tests|finite_tests]]: Reproducible finite tests of switching, pure scaling, native head incidence and source-zero reservoirs.

[[research/minimum_source_descent/ordinary_heads/_index|ordinary_heads/]]: Ordinary inverse energy, fully paid short entrances and the remaining minimum-coverage obligation.

[[research/minimum_source_descent/paid_families/_index|paid_families/]]: Paid return grammars, unbounded B-run entrances and rational H1 chains, with the remaining ordinary-source incidence gap.

***

The target E_min9 is conditional: if the positive divergent shortcut-Collatz
sources have finite completion values and a least pair (L(n),n), that global
least pair cannot start in the parity language {110,101}^omega. This is a
minimum-restricted exclusion, not the assertion that this language has no
positive integer source. A separate domain reduction and cycle exclusion
would still be needed for the whole conjecture.

[[research/minimum_source_descent/ordinary_heads/_index|The ordinary-head sketch]]
retains complete short F entrances, the positive-ancestor cut-energy bound,
and the bounded-merge obstruction for two recurrent H1 alphabets. It states
the exact unpaid-clock and actual-admission gaps that remain after them.

The accompanying H1 route seeks an admitted contracting shadow of a minimum
whose word has long initial odd stretches. Its head classifications are complete in the stated ranges;
the assertion that the same ordinary minimum must admit such a shadow
(DOMAIN) remains open. All results here have author standing.

## Completion, admission and full prices

Use T(x)=x/2 for even x and (3x+1)/2 for odd x. For a finite word W write
N(W), O(W), C(W) for its length, odd count and carry, and

```text
T_W(x) = (3^O(W) x + C(W))/2^N(W),
A_t = 3^O_t/2^t,
L(n) = lim T^t(n)/A_t.
```

The normalized orbit is the original n plus a nonnegative additive sum. A
finite positive L is an explicit hypothesis wherever used below. If a head
H from a positive integer b meets T^t(n), with clock B_H, then

```text
L(b) = (A_t/B_H) L(n).
```

The original price A_t/B_H pays both full histories. Appending the actual
remaining suffix to H leaves this price unchanged. In particular the maximum
admitted head weight B_H/A_t is nondecreasing with target time and is at least
one. A proposed geometric decay of that maximum is false; a first-arrival
study must remove inherited heads.

Every donor below uses the same positive integer n. An endpoint equation
with integral positive endpoints forces the complete indicated parities: a
wrong intermediate branch creates a dyadic denominator that cannot disappear.
A congruence guard may be tested on n, but never selected after the fact.
Positive realizers of separate finite cylinders are not one infinite source.

## Z9 structure at a global minimum

Let A=110, B=101 and r=9/8. In z=x+5 coordinates, A sends z to rz and
B sends z to rz+1/4. Thus for an infinite Z9 source, with block indices
starting at zero,

```text
L(n) = n+5 + (2/9) sum_{j: block j is B} (8/9)^j.
```

For a positive ordinary source, n+5<L(n)<n+7. The endpoint words A^omega
and B^omega force respectively n=-5 and n=-7 by their congruences at every
depth; neither is positive. Every positive Z9 orbit diverges and has finite
L by the displayed formula and geometric clock growth. An eventually
periodic Z9 tail is also impossible: its repeated affine word has slope
greater than one and positive carry, so the unique infinitely admitted
2-adic fixed point is a negative rational number.

At a global completion minimum, L(T^t(n))=A_t L(n) forces every prefix
clock to be at least one. The initial possibilities B, AB and AAB have
prefix clocks below one. Therefore the minimum starts A^3; the next block's
leading 1 yields n=1019 modulo 1024. It is also the least positive Z9
source: any smaller such source m is odd and satisfies
L(m)<m+7<=n+5<L(n). This says nothing about smaller divergent sources in
other languages.

## Held macro ties and a paid local repair

For F(x)=px+q and an input macro with data (N,O,C), a same-length,
same-odd-count output has carry pC+(2^N-3^O)q. Exhausting the A and AB
carry sets gives the four contracting fixed maps:

| p | q | Output on A | Output on AB |
| --- | --- | --- | --- |
| 1/4 | -15/4 | 110 | 111001 |
| 3/8 | -41/8 | 101 | 110011 |
| 11/16 | -57/16 | 101 | 011110 |
| 9/16 | -115/16 | 011 | 100111 |

At every boundary of {A,AB}^omega the input starts 1101, hence is 11
modulo 16 and at least 43. Each image is integral, positive and smaller;
the endpoint identity forces the output parities. Concatenation gives equal
boundary clocks and completion price p. This reconstructs the fixed affine
construction without importing any minimum-existence assertion. At a later
anchor k full Z9 blocks from the original, the quarter-map price is
(1/4)r^k, strictly profitable only for k<=11.

At ABB the forced carries of these four maps are respectively
1153,1621,1706,2323; none is a nine-bit six-odd carry. A complete
common-slope lookahead search on {A,AB,ABB} gives 27, 33 and 39 algebraic
families at depths one, two and three, with no slope strictly between zero
and one. This excludes those specified full-language affine families. It
does not exclude finite source-dependent families, variable clocks,
unbounded state, or every individual word of that language.

A useful repair is the expanding companion F(x)=5(x+3)/2. It copies A
to 110 and B to 011 with equal block clocks. Substitution proves the affine
identities, and the next boundary's leading odd bit admits the integer
endpoints. Thus L(F(n))=(5/2)L(n) on a Z9 source.

Suppose x=T^(3k)(n), the preceding three blocks are ABA, and the current
block is B. The preceding word has map (729y+1229)/512, so x=94 modulo
243. The target after F's first B-output bit is tau=5(x+3)/4. The complete
head 111101 has length 6, odd count 5 and carry 227, yielding

```text
b = (64 tau-227)/243 = (80x+13)/243,
original price = (80/243)(9/8)^k.
```

This is a positive literal donor on the full guard. For a minimum the first
possible k is 5, and the price remains below one through k=9. The current B
must be included in the source word; stopping after its first bit does not
distinguish it from A. This is an original-source exclusion on selected
cylinders, with a finite anchor cutoff.

[[theory/models_computation/minimum_heads/L12174_guarded_head_counterexamples/_index|L12174 supplies two further native head families]]. The early family
(64n-33)/81 at n=60 modulo 81 applies already on 1101 and therefore can
exclude that native residue of a hypothetical Z9 minimum. Divisibility of
the source by 3 is not a general obstruction to heads into later orbit
points. The second family supplies an exact counterexample to a broader
high-zero-cell barrier, outside Z9 and the deep H1 window.

## Paid BB returns and unbounded B-runs

[[theory/models_computation/minimum_heads/L12175_paid_bb_return_grammar/_index|L12175 supplies a native BB cylinder and an infinite return grammar]].
The donor(5n+19)/6 has original price5/6 on its complete native
classes, including arbitrarily many returns and unbounded internal
A-runs. Three native-zero entrances retain price5/6; the dyadic
entrance(5n+17)/8 has price5/8 and pays its initial A block.

[[theory/models_computation/minimum_heads/L12176_cofinite_b_run_entrances/_index|L12176 supplies an unbounded-B code and short initial A-run entrances]].
For all later A-runs at least5 and B-runs at least3, actual first
A-runs of3 or4 admit complete families with original prices161/256
and1449/2048, independently of the first B-run's length. There is
no ternary guard and no replacement of the actual initial run length.

[[research/minimum_source_descent/paid_families/_index|The paid-family sketch]]
states these languages precisely and retains the repeated-short-run
compiler failures. Their union does not yet cover every possible
minimum word. These symbolic families repair genuine cases across BB;
finite-cylinder coverage is still not ordinary-source incidence.

## Paid reservoirs after a last BB

A separate repair applies when the future after the last BB is actually in
{A,AB}^omega. A contracting lookahead tie G on that future gives a
divergent target with a known completion price. A head into G's orbit can
therefore be useful even when it never joins the original orbit. The seven
contracting lookahead-one slopes are 1/4,3/8,27/64,33/64,9/16,11/16,
99/128. Their full transition equations and native guards are replayed by
the evidence; the denominator 128 requires the next macro and its following
leading bit, not just an unguarded affine endpoint.

For an initial A^D and a fixed core target, write its affine value as
tau(n)=c(9/8)^D(n+5)+P, where P is its formal value at -5. Put
c=u3^v/2^f with 3 not dividing u. If a length-e, j-odd tail U maps -1
to P and e is the dyadic denominator exponent of P, choose

```text
r_head = 2D+v-j >= 0,
H = 1^r_head U,
b+1 = u 2^(e-f+v-j-D) (n+5).
```

Direct affine composition gives the full price equal to that displayed
coefficient of n+5. The actual source still has to satisfy the full word,
integer admission, positivity and price below one. Increasing D describes a
different cylinder; it does not repair an unchanged source with smaller D.

For example, on the core BBAABAAAAAAABAABABAABABAABABAA, at bit 69
after A^D, the lookahead tie G(x)=(33x-155)/64 has a gain certificate
with coefficient 90112/2^D. At D=17 its original price is 11/16. The
head has an initial run of 48 odd steps and a 74-bit tail with 33 odd
steps:

```text
H = 1^48 U,
U = 00110000111011110010100001000101000100111001111000011101001110000001111000.
```

For this particular lookahead family the two offsets are -155/64 before
macro A and -139/64 before macro AB. The output words for transitions
(A,A), (A,AB), (AB,A), (AB,AB) are respectively 110,101,111010,111001.
The source guards at these states are x=59 or 43 modulo 64, respectively;
both images are positive and smaller. These four complete affine identities
prove the infinite tie and its price 33/64 on the stated future language.
The source
guard includes the complete core and the following lookahead; continuation
in the stated no-BB future supplies divergence of G's orbit. This retains a
positive case beyond targets in the original and universal companion orbits,
without making a general last-BB exclusion.

For a tail from another cycle point z, its preceding native cycle head of
clock H_0 must also be paid. The full price is
c(9/8)^D 2^e/(3^j H_0), with the correct cycle phase and available odd
precision. The raw quantity c2^e/3^j alone is insufficient. Literal
controls yield prices 15/16 and 5/64 on the stated neutral examples in the
evidence, and a gain price 1/2 on A^15 BB A^20. These are admitted cases,
not optimal-threshold assertions or coverage of every no-BB tail.

## H1 changing-scale chains

Put y=x+1 and D(W)=C(W)-3^O(W)+2^N(W). A stretch is1^d R,
with R starting0. For an incoming scale alpha=u/2^a, emitting
1^(d-a)R' gives exactly

```text
a'=|R'|-|R|,
u'=u 3^(O(R')-O(R)-a),
D(R')=u'D(R).
```

The scale numerator u may be a rational with odd denominator. The
invariant part after removing powers of3 is p/q, with p,q prime to6.
The necessary condition is u'D(R) integral; u' itself need not be
integral. For example R=00 twice admits states(1,1),(-1,1/3),(0,1),
with scales1/2,2/3,1. This expresses an equal-deposit merging head
through a legitimate fractional intermediate state.

[[theory/models_computation/minimum_heads/L12177_admitted_rational_scaling_chains/_index|L12177 proves literal admission and full clock telescoping]]. On one actual
source, initial donor integrality and d_i>=a_i give every later parity
by intersecting the formal endpoint ring Z[1/(3q)] with Z[1/2]. If
|R_i|<=B and a_i<=A, then for i>=1

```text
alpha_i >= 1/(q*3^(B-1)*2^A),
A'_i/A_i=alpha_i/alpha_0,
m_i/A'_i=alpha_0*(x_i/A_i+(1-1/alpha_i)/A_i).
```

This bound pays temporary contraction and expansion and proves
L(b)=alpha_0 L(n). At a later anchor t the original price is
alpha_0 A_t. The same theorem shows q divides every deposit of the
fixed parse. Grouping changes that premise: 00 and0 have deposits3
and1, but the grouped word00 1^3 0 has deposit113 and a supplier
of price75/113 on113|(n+1). The other two retained rational classes
have prices11/14 and33/34 on their exact guards.

The length14 first-exit union is5749/8192 even when later ternary
fractions are allowed. The fixed-class union is1636/8192. The120
nested tapes have live counts73,62,58,57 at stretches1,2,3,4, then57
through twelve; every surviving four-stretch tape permits a join.
The repaired fractional compiler and ordinary integer replays are in
[[research/minimum_source_descent/paid_families/evidence/_index|the paid-family evidence]]. These finite rates do not prove DOMAIN.

Formal chains do not universally become extinct: state(a,u)=(5,29),
R=00001110 and R'=0111110111000 is a self-loop, since
D(R)=533, D(R')=29*533 and O(R')-O(R)=5. A uniform affine join
to the original is impossible at slope29/32, which is not a product
of powers of2 and3. This asserts no ordinary infinite realization.
The actual-source obligation remains one admitted infinite chain,
a fully paid head or another smaller divergent source.

## Exact head classifications and the surviving domain gap

[[theory/models_computation/minimum_heads/L12172_deep_stretch_word_heads/_index|L12172 classifies every word-determined head in the first deep stretch]].
For R of length l, odd count o and E=l-o, when d>=3E its greatest relative
head weight is 2^(J-o), where J is the largest odd count of a length-l word
with the same D. The maximum is achieved by a merging pure scaling. If
J=o, the only equal-price head is the original source itself. For l=14
the exact split is 4427 certified and 3765 uncertified words. General
word-determined heads cannot repair that first-stretch domain failure.

[[theory/models_computation/minimum_heads/L12173_bounded_surplus_head_normal_form/_index|L12173 closes the next bounded-surplus classification]]. Under
d>=3E+2Q, profitable heads with at most Q extra odd steps have a finite
normal form with a native ternary guard and a paid rational prehistory into
-1. At Q=4 the previously uncertified words each have coverage 38/81; at
Q=6 they each have 349/729 or 350/729. A named tail-dependent witness is
R=01010011001100, U=01001100000001, V=1111110, with donor
(512n-281)/729 on n=637 modulo 729 and d>=36.

This is a finite exact compiler, not a growing-family proof of DOMAIN. The
same actual d must meet the inequality for Q. Source-dependent guards cannot
be varied independently of the original n. At later anchors, every local
head pays the incoming original clock. Local odd precision also cannot be
used to exclude already admitted earlier heads transported to that target.

## Complete sketch and exact failure points

| Link | Standing and missing input |
| --- | --- |
| Global completion minimum and finite L | Retained target hypotheses; the reciprocal-bound argument below also derives attainment conditional on a nonempty divergent set. |
| Z9 completion formula and initial guard | Proved above; the minimum starts A^3 and is the least positive Z9 source. |
| Early no-BB tails and local ABA/B arrivals | Proved on their complete guards with their original anchor prices. |
| Arbitrary last-BB aperiodic tail | Open: no rule forces entry into one of the paid families. Eventual periodicity is excluded, but near-periodic finite prefixes are not. |
| Short actual initial A-run | L12175 gives native return cases; L12176 handles initial3 or4 followed by its unbounded-B code. Other futures remain open; increasing the actual depth is invalid. |
| Late final B-run | Open: a final cluster has form U A^D B^m V, m>=2, with V starting A and containing no BB. The earlier clock and all m must be paid. |
| Infinitely many BB | Principal E_min9 gap: force the same ordinary minimum to hit an admitted paid family, or construct its smaller divergent donor. Finite-cylinder density is insufficient. |
| Arbitrarily long B-runs | L12176 handles the first B-run after actual A-depth3 or4 when all later runs satisfy its code. Repeated short A-runs and arbitrary earlier prefixes remain open. |
| Finite-pool completion alternative | The reciprocal bound is uniform, but gives no early visit deadline or divergent member of the fixed donor pool. A smaller divergent donor or transfer of bounded behavior to the original remains open. |
| First deep H1 stretch, zero surplus | Resolved in L12172; it does not enlarge coverage beyond merging pure scalings. |
| First deep H1 stretch, bounded surplus | Resolved in L12173; native source incidence remains missing. |
| H1 DOMAIN | Open: one admitted infinite chain, later-window head or other smaller divergent source must be supplied for the actual minimum. |
| Infinite surviving word or ternary set | Unproved: finite counts prove neither. Even a compatible infinite word need not have a positive ordinary source. |
| All-depth lookahead rigidity | Unproved beyond the finite depths stated above. |
| Whole conjecture | Separate domain reduction and cycle exclusion remain. |

Several tempting replacements fail exactly. Finite positive CRT realizers
do not give a positive infinite source, as A^omega demonstrates. A language
lacking one common contracting family can still contain words with their own
contracting family. Universal formal-chain extinction is false by the 29/32
self-loop. A general high-zero-cell head obstruction is false by L12174.
The finite tests therefore select which compiler to extend; they do not
certify an infinite survivor or exclude every descent mechanism.

A finite-state affine coupling to block counts (length,odd)=(7,5) or
(11,7) also fails its first structural test. A repeated state reading b
Z9 blocks and emitting c target blocks would force respectively
2b=5c, 3b=7c or 2b=7c, 3b=11c, so b=c=0. An infinite path with positive
consumption cannot remain in that finite-state model. Unbounded states and
non-affine correspondences are different proposals, not consequences of it.

The [[research/minimum_source_descent/paid_families/completion_limits|gain and completion analysis]] identifies the fixed donor pool behind the
-1-reservoir decoder, gives an exact gain counterexample to a broad
near-periodic never-gain premise, derives the uniform completion-ratio
bound and minimum attainment, and states the missing divergent-donor
input. It also explains why an anchored minimum-avoidance set is not
automatically shift invariant.

## Controls, post-mortems and next tests

The native shortcut 3x-1 cycles through 1,5,17 have respective period
clocks 3/2,9/8,2187/2048 and completion zero. The native 5x+1 cycles
through 1,13,17 have clocks 25/32,125/128,125/128 and infinite
completion. Their constants and guards are recomputed in
[[theory/models_computation/minimum_heads/L12174_guarded_head_counterexamples/_proof|the native head controls]]. The H1 proofs specifically use the ordinary
fixed point -1 of 3x+1 and a proved native minus-map potential. Copying
these constants or treating a cycle as a divergent finite-L source would
invalidate the descent argument.

For Z9, short heads with complete native source guards survive the first
tests and provide actual finite exclusions. The next mathematical link is
an original-source first-arrival statement or a minimum-specific confinement
condition that forces those guards. The
[[research/minimum_source_descent/finite_tests|finite incidence tests]] show
why merely extending a coverage percentage does not prove that statement.
One precise continuation is to classify new heads on the surviving ternary
zero cells after factoring out inherited heads, using the failed general
barrier's counterexample to identify the extra Z9 condition that would be
needed. A proposed condition must first survive the retained counterexample
and the fixed-word inverse tests before being used.

For H1, the native bounded-surplus normal form is a genuine repair with new
cases. The next step is to control its source incidence across an actual
sequence of stretches, or to cross the bound d>=3E+2Q while paying the
rational prehistory exactly. The all-q zero-cell behavior is unresolved;
the q<=10 diagnostic is only a first test. An alternative is to prove
admission of a non-merging chain such as the 29/32 type for a minimum-specific
set of stretches. That route owes one positive original donor and every
successor guard. No credible continuation here treats formal words as
ordinary infinite realizations.
