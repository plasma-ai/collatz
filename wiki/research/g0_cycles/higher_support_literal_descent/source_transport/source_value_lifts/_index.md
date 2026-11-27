---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_value_lifts
desc: "Formal block-span obstructions, occurrence-dependent cancellation, and actual-value dyadic descent with full-determinant admission open."
created: 2026-10-28T15:47:38Z
updated: 2026-10-28T15:47:38Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_value_lifts

[[research/g0_cycles/higher_support_literal_descent/source_transport/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_transport/source_value_lifts/evidence/_index|evidence/]]: Exact replay of formal partitions, all retained cancelling words, native repairs and actual-value band descent.

***

These are author-recorded arguments and exact finite experiments toward L526.
No independent verification or proof of L526 is claimed. The actual-value
construction gives a positive literal target of strictly smaller maximum;
ordinary admission remains the missing implication. Its controls distinguish
full-determinant admission from admission at an offset's native quotient.

The least-source sketch and inherited alternatives are developed in
[[research/g0_cycles/higher_support_literal_descent/source_transport/block_admission]].
The balanced endpoint conductor uses L2551; the monotone block path and
proportional fold used below are L2579 and L2578, respectively. The new
formal identities and dyadic-band comparison are proved below. Their exact
finite tests are replayed by
[[research/g0_cycles/higher_support_literal_descent/source_transport/source_value_lifts/evidence/_index]].

## Least source and literal return: proved, with original rank retained

Failure of L526 yields a least nontrivial positive ordinary cycle in the
lexicographic rank (primitive odd period K, maximum). Every odd phase exceeds
one. Multiplying its rows gives 3^K < 2^A < 4^K. Its word w has

    C(w) = sum_j 3^(K-1-j) 2^s_j,
    D = 2^A - 3^K,
    x_0 = C(w)/D,

and D divides C(w). Composition gives the unique fixed point; substitution
around the word gives every row and the seam. The numerator of each phase
and D are odd, so the specified exponents are exact valuations, not merely
formal divisions. D>0 gives positivity. These facts are the elementary
rational-cycle construction of the held Lagarias source, re-derived here.

A positive ordinary same-count target has primitive period at most K. A
smaller primitive period, or the same period with smaller maximum, lowers
the original rank. A one-odd-phase target would force A/K to be an integer,
which the displayed band excludes. Such a target contradicts leastness.
This consumer is proved; it does not supply the target.

## 2. Weight identities and formal admission: proved with the corrected guard

For an actual cyclic tiling by odd-boundary exponent blocks B_t, put
C_t=C(B_t), d_t=2^a_t-3^k_t. If P_t is the sum of occurrence weights
2^(prefix length) 3^(suffix odd count), concatenation and telescoping give

    C(w) = sum C_t P_t,       D = sum d_t P_t.

Assign height delta_t to every occurrence of type t and assume all changed
exponents remain positive. Write alpha=1+nu. The formal condition is

    2^delta_t C_t = alpha C_t + mu d_t       for every type t.       (F)

It implies the exact whole return

    2^delta_first C(v) = alpha C(w) + mu D.

There is also an exact actual-boundary formula, useful for checking that
the construction keeps both incident equations. For multiplier m (replace
3 by m in C_t,d_t) and odd forcing b, if x_i is a source block entry, then

    y_i = (alpha x_i + b mu)/2^delta_t.                         (B)

Indeed the target block exponent sum is a_t+delta_next-delta_t. Substitution
of (B) into its row leaves
2^(-delta_t)(alpha C_t+mu d_t)=C_t, exactly (F). The cyclic boundary formula
proves the seam. Internal target rows follow by iteration through the block.

Let ell=lcm(den(alpha),den(mu)). If the ordinary source has integer x_i,
the target denominator divides ell times a power of two by (B), and also
divides D by the literal-word construction. Therefore

    Q_target divides gcd(abs(D),ell).                          (I)

More generally, if Q_source is its reduced conductor, then
Q_target divides gcd(abs(D),ell Q_source). These bounds retain prime powers.
Thus gcd(D,ell)=1 suffices for ordinary transfer. At a ramified prime of ell,
actual cancellation in alpha*x_i+b*mu can still give admission, but it must
be proved. The odd part of ell can be controlled by a nonzero minor of
[d;C]; a unit minor is sufficient, not necessary. For the standard pairs of
L2579, J is a 2,3-unit, so their valid type lifts do satisfy the guard.

**Denominator qualification.** Arbitrary exact m-type span solutions do not
automatically give ordinary targets. Retain (I), or verify the actual
numerator at every exceptional prime. The ordinary positive-unit implication
without that hypothesis is unproved here; its sign-uniform algebraic
extension is false.

Exact counterexample: the negative ordinary 3x+1 cycle with source word
1112114 starts at -17 and has D=-139. Tile it by (1) repeated three times
and (2,1,1,4). Heights (0,1) give

    alpha=381/278, mu=103/278,
    target word=(1,1,2,2,1,1,3),
    y_0=-3187/139, max |y_i|=8545/139.

It is a genuine formal target, but not integral; its coefficient denominator
contains 139. Negating gives the corresponding positive 3x-1 failure.

**Multiplier-five correction.** The construction is not intrinsically
restricted to 3. With C,d recomputed for 5, the same proof applies. On the
ordinary 5x+1 source (13,33,83), word (1,1,5), the two letter types (1),(5)
and heights (0,2) give alpha=13/10, mu=1/10. The target is (17,43,27), word
(1,3,3). D=3 is prime to 10, and maximum decreases 83 to 43. Heights
(0,1), in contrast, give alpha=11/10, mu=1/30 and the nonintegral target
(1,2,4), maximum 137/3. These are exact ordinary controls, not an even-even
restriction. The least minus/negative period-two control has no changed
same-count word. The seven-phase minus/negative controls have changed formal
words but no admitted changed target in the tested class.

## 3. GAP 2a: coverage, exact repairs and their failure points

### Dyadic-line formulation: proved

Since C_t>0 for an odd-boundary block, (F) says

    2^delta_t = alpha + mu q_t,       q_t=d_t/C_t.

Thus all block reciprocal fixed points must lie on one affine copy of the
dyadic powers. This gives an exact search: normalize the first height to
zero, choose a second distinct q and its relative height, solve alpha,mu,
then test every remaining q. A common height shift changes no target word.

For at least three distinct single-exponent types e, this condition gives
only a common height, or delta_e=e+constant. To see it, order e1<e2<e3.
If mu>0, comparison of the 2-adic valuations of the two consecutive secants
gives delta1-e1=delta2-e2, then their odd parts give mu=2^(delta1-e1);
the third point follows. If mu<0 the deltas decrease; the same comparison
would give delta2-delta3=e1-e2<0, a contradiction. The first case is an
unchanged word; the second sends v_j to e_(j+1), a rotation. This statement
needs three distinct exponents: two-type examples above are outside it.

### Larger actual-block search: complete within each stated box

`evidence/util/span_search.py` enumerates actual cyclic partitions, not hypothetical
independent words. It allows at most four types, parity block length at most
10, and original heights in [-6,6] modulo common shift. Equivalent split
sets are deduplicated. All target rows, seams and boundary formula (B) are
checked with exact arithmetic. Every reported formal target is labelled
with its coefficient denominator and actual integrality separately.

On the retained word it checks 3,698 partitions (542 distinct type sets)
and finds no changed target. Raising the block length bound to the entire
source length 24 checks 13,872 partitions (1,978 type sets), finding 126
changed formal targets, 106 with lower maximum. Their conductors are only
186793 or 2428309: none cancels 186793. Of these targets, 120 have a
coefficient denominator prime to the full source D. Removing 13 alone is
not the brief's cancellation test.

The small scaling first test uses seed 230172, three uniformly sampled
positive compositions at the smallest positive determinant sum, and three
at A=floor(7K/4), for each K=10,20,30,40. With the same four-type/length-10
box, all six K=10 words have a lower formal target with unit coefficient
denominator; none of the eighteen larger words has any changed formal
target. No 20,000-partition cap was reached. This is a 24-word finite test,
not asymptotic coverage evidence or a universal impossibility theorem.
The proposed inference that falling coverage would close the formal branch
was too strong.

The unconditioned *same-count lower-target* assertion is nevertheless false
for a direct reason: source (1,2,2) has maximum 37/5. The six compositions
of 5 into 3 positive parts are rotations of (1,2,2) or (1,1,3); the latter
has maximum 49/5. Coprime totals exclude a smaller primitive period. This
refutes the all-positive-word strengthening, not the ordinary supplier.

### Parametric triple repair: identity proved, ordinary coverage fails

One formal family extends to all b>=1, b!=2:

    blocks (2), (b), (2,b),      delta=(0,-3,-1),
    mu=-7/[8(2^b-4)],           alpha=(2^(b+3)-25)/[8(2^b-4)].

Indeed q_(2,b)-q_2 = (4/7)(q_b-q_2), and
1+(1/8-1)*4/7=1/2. This is an exact family of formal identities.
It gives no source in the required nontrivial ordinary band when all three
types occur. For b>=3 every exponent is at least two, so A>=2K. For b=1,
a run of type (1), of height -3, cannot be entered: from (2) the changed
boundary exponent is 2-3=-1; from (2,1) it is 1-3+1=-1. A nonconstant
cyclic tiling containing that type is invalid. Tests at b=1,3,...,12,
with all three types used in cyclic sequences of lengths 3 through 6,
check 732 sequences for each b and agree with this argument.

### Complete retained-source formal obstruction: proved with finite evidence

The stronger check in `evidence/util/support_census.py` enumerates **all 817,190**
positive exponent words of counts (15,24). Exactly 50 have carry divisible
by p=186793. All have conductor 13 and smaller maximum than the retained
source. Thirty-five have primitive odd period 5; fifteen have primitive
odd period 15. Every cancelling word has at least four distinct cumulative
height levels relative to the original anchored source, and four is attained.
All rotations are included in the census.

Here is the obstruction independent of any search bound on formal blocks.
For a target v define H_0=0 and H_(j+1)-H_j=v_j-e_j. Every odd-boundary
block lift producing v must have H constant inside each of its blocks.
Thus its blocks refine the maximal constant-H plateaus. For **every** one
of the 50 cancelling targets, the checker exhibits two plateaus at distinct
heights whose source exponents are all one. Any subdivision of such a
plateau consists of all-one blocks. An all-one block of r odd steps has
C=3^r-2^r and d=2^r-3^r, hence q=-1, independently of r. Formula (F) would
force every such block to have the same height, a contradiction.

Consequently no formal span lift of this retained rational source, using
any number or length of odd-boundary block types and any integer heights,
can both remain at counts (15,24) and cancel p. Allowing repeated identical
blocks to have separate labels does not repair (F), since their q remains
equal. This obstruction has exactly the odd-boundary block-span and
same-count scope. It does not cover a different source, a changed count,
other literal operations, or a non-formal occurrence-dependent selection.

## 4. GAP 2c: non-formal occurrence-dependent repair

### Four-level literal construction: proved on the retained source

Take w=(1^12,2,3,7) and set its fifteen phase heights to

    H=(0,0,0,0,0, 3,3,3,3,3, 6,6,6,5,3).

The positive exponents e_j+H_(j+1)-H_j, with H_15=H_0, are

    v=(1,1,1,1,4)^3.

The target has primitive period five and phases

    (211,323,491,743,1121)/13.

Its maximum 1121/13 is below 2188171493/2428309, and p is cancelled.
Every edge and the seam are exact. This uses four height levels, the proven
minimum in the complete fixed-count cancellation class. It is a changed
literal return, not a seed followed by an unverified transient.

It also has a concrete relation on five actual source odd phases. Put
D=2428309 and let x_j denote the original source phases at the given cut.
Then the target root is

    y_0 = x_0 + [7*2^24*x_0
                 -7*3^10*2^5*x_5
                 -56*3^5*2^10*x_10
                 +32*3^2*2^14*x_13
                 +24*3*2^17*x_14]/D = 211/13.                 (O)

This is summation by parts in the original incident equations, including
the seam contribution at x_15=x_0. The full return carries are
C(w)=14455403 and C(v)=211*186793=39413323; their difference is 24957920.
The checker verifies both (O) and every target row independently from these
carriers. The first two pure-one plateaus, at heights 0 and 3, show directly
why this construction escapes the formal span class.

**Exact open point.** Formula (O) has denominator D and leaves conductor 13.
For an ordinary source, membership of all x_j in the integers does not
by itself make its bracket divisible by D. An occurrence-dependent rule
must force that full-D congruence while selecting a lower nontrivial target.
The four-level witness proves cancellation plus closure on the required
rational first test, not ordinary-source coverage.

The simpler rule that assigns one height to each single-exponent type
(1),(2),(3),(7) fails even without formal span. Normalize H_(1)=0. Validity
forces H_2>=0, H_3>=H_2-1, H_7>=H_3-2 and H_7<=6; hence H_2<=9,
H_3<=8. The complete bounded enumeration therefore covers all possible
valid heights, finding 164 changed nonrotation targets and none cancelling
p. Dependence on occurrence, rather than only exponent type, is essential
for this repair.

### Residue formulation: corrected, with a successful native test

For a four-type tiling of an ordinary source and a unit 2-by-2 minor modulo
D, solve for the first two P coordinates. With kernel vectors n3,n4,

    beta.P = gamma3 P3 + gamma4 P4 (mod D).

This linear congruence is the safe criterion. Writing a ratio P4/P3 requires
P3 to be a unit; writing -gamma3/gamma4 requires gamma4 to be a unit.
Composite D and zero divisors cannot be discarded. The ordinary premise
C(w)=0 mod D is also essential. A retained rational source is generally
not in this kernel; a native offset control supplies at most modulus
D/gcd(D,b), unless full cancellation is separately present.

The native offset-281 control gives an exact successful first test with
four single-exponent types (1),(2),(3),(5). At the source cut (5,1,2,3),

    D=1967, C=763, b=281, native modulus M=7,
    P=(288,192,256,27),
    n3=(2,-3,1,0), n4=(14,-15,0,1),
    P=4*n3+6*n4 (mod 7),       r=6/4=5 (mod 7).

Heights (0,1,1,0) have beta=(0,1,1,0), which is not in the rational
span, and (gamma3,gamma4)=(-2,-15). The native congruence is
-2*4-15*6=-98=0 mod 7, equivalently r=-2/15 mod 7. The target is
(5,2,2,2), maximum 173 below source maximum 197, and is ordinary for
3x+281. This tests the small-height non-formal mechanism successfully;
it supplies no implication at full D=1967 or for b=1. A second non-formal
target (4,2,3,2), maximum 125, also passes native admission.

## 5. GAP 2b: direction, detours and their exact limits

The absolute or cyclic height spread is not a complete maximum-order
criterion. Define spread(w)=range(K*s_j-A*j), invariant under rotation.
The offset-59 source (1,2,1,2,1,3) and formal target (2,2,1,3,1,1)
both have spread 8, while their maxima are 559 and 2567/5 respectively.
The target is not native-integral. This refutes the proposed exact
equivalence between decreasing spread and decreasing rational maximum,
not every possible balance invariant.

An admitted formal lift need not lower maximum; the offset-233 examples
remain explicit witnesses. The repair of lifting upward before following
L2579 is successful on the offset-281 control:

    source (5,1,2,3), maximum 197;
    formal lift (2,1,2,6), maximum 269, ordinary;
    monotone step (1,2,2,6), maximum 1499/7, nonintegral;
    monotone step (2,2,2,5), maximum 173, ordinary.

The first lift uses blocks (1,2,3),(5), heights (0,3),
alpha=53/90, mu=23/90. Its literal source phases are
(109,19,169,197), and lifted phases (17,83,265,269).
The two monotone-step defects relative to the lifted cut are 83 and 231.
The last vanishes modulo native 7, not full 1967. A second upward lift
through (5,3,2,1), maximum 301, also reaches the same lower native cycle
through a nonintegral intermediate. Of nine admitted formal lifts on the
offset-59, offset-233 and offset-281 controls, precisely these two have a
later ordinary monotone stage below the original maximum. Offset-59 and
offset-233 supply no such success in this test.

**Standing:** existence of the stated detours is proved by exact literal
construction. A formal upward lift followed by a selected total full-D
cancellation is a credible continuation, already first-tested. A uniform
ordinary-unit choice, and rank direction after that choice, are open.
The computation does not impose integral guards on intervening stages.

## 6. Link-by-link disposition and post-mortem

| Link | Standing | Exact remaining input or failure |
| --- | --- | --- |
| S1 least source and count band | proved | Conditional on failure of L526; original primitive rank |
| S2 literal rational return | proved | Integer admission remains D dividing C |
| W and FI exact identities | proved | All target exponents positive, with the seam retained |
| S3 arbitrary formal ordinary transfer | open without correction; its sign-uniform extension is false | Use gcd(D,ell)=1 or prove cancellation at every exceptional prime; negative17 is the exact failed transfer |
| S3 standard-pair transfer | proved at inherited author standing | Its cross determinant is a 2,3-unit |
| GAP 2a uniform useful formal coverage | open on ordinary sources | False on the retained rational p-cancellation test for the entire stated formal class; finite scaling results give no universal ordinary conclusion |
| Parametric (2),(b),(2,b) supplier | false as a nontrivial-band construction using all types | b>=3 violates A<2K; b=1 violates boundary positivity |
| Four-level occurrence construction | proved on retained source | p cancels, period drops to 5; conductor 13 remains |
| GAP 2c ordinary non-formal admission | open | Need the complete actual-source congruence modulo D, not a native quotient or an unjustified ratio |
| GAP 2b ordinary useful direction | open | Max decrease must coexist with full-D admission; offset detours pass only their native tests |
| GAP 1p proportional folds | open, not re-proved | Supply constant odd mass or a signed repair with normalizer coprime to the target determinant; inherited counterexamples keep their scopes |
| GAP 1c coprime contractions | open | Changed-slope actual-boundary gluing still needs ordinary full closure and lower original rank |
| GAP 3 cyclic center/rank decoder | open | Useful admitted decoder reachability, not the existence of the rank envelope |
| GAP 4 correlated-window/E<12 route | open | An ordinary admitted target satisfying the consumer's hypotheses; no such supplier is proved here |
| S6 leastness contradiction | proved conditionally | Consumes a positive, ordinary, nontrivial target of lower original primitive rank |

The formal attempt broke at a specific point: equating the height shifts
of identical block return ratios discards the occurrence dependence needed
by every cancelling word of the retained source. Increasing the number or
length of formal types cannot fix that example. Retry the same algebra only
with a mathematical change that preserves occurrence information; do not
spend the next attempt on an unbounded version of the same census.

The tested replacement is occurrence-dependent cumulative transport. It
already constructs the required conductor-changing literal rational return,
and the separate native detour demonstrates that an upward admitted move
can unlock descent after a nonintegral stage. Its missing theorem is still
the ordinary-source full-D selector. The exact sum-of-breakpoints formula
and denominator guard are the interface for that attack. This does not
assert that a local identity, a small residue, or native success forces it.

The remaining question is the ordinary full-determinant selector, allowing rational intermediates. It is sufficient for L526 and follows vacuously from L526; no strictly weaker keystone claim is asserted.

## Actual-value dyadic bands and integer forcing

### Actual-value upper-band theorem: proved at author standing

Let x_i>0 be a rational literal cycle of mx+b, with m>=3 odd, b>0 odd,
exponent word e, counts (K,A), and maximum M. For each actual source phase
choose

    H_i = ceil(log_2(x_i/M)),
    v_i = e_i + H_(i+1) - H_i,       H_K=H_0.

These heights are computed by exact rational comparisons with powers of two;
the formula requires no floating-point logarithms. They satisfy H_i<=0,
max H_i=0, and x_i/2^H_i<=M.

Every v_i is positive. In fact
log_2(x_(i+1)/M)-log_2(x_i/M)=log_2(m+b/x_i)-e_i > 1-e_i,
which implies H_(i+1)-H_i>=1-e_i. For m=3 and x_i>=b, the logarithmic
increment is at most 2-e_i, so v_i is either 1 or 2. In particular this
holds on a positive ordinary unit source.

Let y be the unique positive literal cycle of v. Both counts are unchanged,
and hence D>0 is unchanged. Define the periodic linear operator

    (L z)_i = 2^e_i z_(i+1) - m z_i.

The exact transformed rows give

    L(2^H y)_i = b*2^H_i,       Lx=b*1.                      (P1)

Every entry of L^(-1) is strictly positive: composing a forced recurrence
gives positive coefficients divided by D=2^A-m^K. Consequently

    a_i = 2^H_i y_i / x_i

is a strictly positive weighted average of the numbers 2^H_j, with weights
summing to one. If H is nonconstant then a_i<1 at every i. Therefore

    y_i = (x_i/2^H_i)*a_i < M                               (P2)

at every target phase. If H is constant, it is identically zero and the
target is unchanged. Thus every changed step is a strict decrease of the
maximum with all literal rows, positivity and original counts proved.
This proof does not assume target integrality. It uses actual source values
to choose H, so it is outside the type-constant formal identities obstructed
above.

### Finite continuation and its endpoint: proved

Iterate the rule, allowing rational intermediates. There are finitely many
positive exponent words at the fixed counts. Strict maximum decrease at
each changed step prevents repetition, so the process terminates at a word
whose phases all satisfy M/2 < x_i <= M. Equality x_i=M/2 cannot occur
between odd rational phases with odd denominators. This termination uses
only the finite fixed-count word space; it supplies no integer admission.

The endpoint word is mechanical (balanced). Here is a direct justification,
independent of a numerical identification. Pass to its primitive cycle and
sort the k distinct phases. The raw images m*x+b are strictly increasing
and have ratio less than two, since b>0 and the source ratio is less than
two. Their unique representatives in (M/2,M] are obtained by dividing by
two adjacent powers of two. Those using the larger power form the last r
entries in the sorted source order, and their normalized images precede
all the other images: the largest raw image is less than twice the smallest.
Thus the successor permutes the sorted phases by the cyclic shift r.
Primitivity gives gcd(r,k)=1. The exponents are a and a+1, the larger
one exactly when this cyclic shift wraps. Their itinerary is therefore

    a + floor(((j+1)*r+s)/k) - floor((j*r+s)/k),

for a phase s, which is a mechanical word. A one-point endpoint is the
constant case. Repeated presentations give the corresponding repeated
primitive word.

L2551's held conductor theorem then gives endpoint unit conductor
2^(A/g)-3^(K/g) for m=3 and g=gcd(K,A). In the nontrivial positive
ordinary count band it exceeds one. Indeed a positive unit conductor of
one would give 2^a-3^k=1; reduction modulo 8 excludes a>=3, leaving only
(a,k)=(2,1), outside the strict band A<2K. In particular a hypothetical
nontrivial ordinary source cannot already be a terminal narrow-band word.
The new result here is the actual-value choice and its direct maximum
comparison; the balanced conductor is reused, not claimed anew.

### Attempt to force integer admission: exact equivalence proved, supplier open

Shift all H by -min H to obtain nonnegative h; this does not change v.
For an ordinary source, define

    Z_i = 2^h_i*y_i - x_i.

Its exact equation is

    LZ_i = b*(2^h_i-1).                                    (P3)

Every component of its unique rational solution has denominator dividing
the odd integer D. Thus y is ordinary iff Z is integral: one direction is
immediate from nonnegative h; in the other direction y is dyadic from
(x+Z)/2^h and also has denominator dividing D, hence is integral.

For an integer forcing vector f, the root of LZ=f is

    Z_0 = [sum_i m^(K-1-i)*2^s_i*f_i]/D.

If this is integral, the recurrence and the odd-denominator bound imply
integrality successively at every phase. This gives the complete
congruence, including prime powers; it is not just a necessary local test.
Writing

    R = sum_i m^(K-1-i)*2^s_i*(2^H_i-1),

the source equation D|b*C(w) shows that admission in (P3) is equivalent to
the numerator of b*R vanishing modulo D. In particular the unit-source
condition is exactly full D dividing the numerator of R.

The attempted implication was that an integer source plus its dyadic upper
bands makes (P3) an integer solution. The positive inverse proves bounds,
but not this congruence. The ordinary controls below refute both the
offset-uniform and multiplier-uniform versions of that implication.
For the intended positive 3x+1 domain, it remains unproved here. Knowing
Lx=1 puts the constant forcing vector in the integer image of L; it does
not by itself put the source-conditioned vector (2^h_i-1) there.

### First tests, including the composite repair

`evidence/util/value_bands.py` recomputes every value and checks (P1), (P3),
the complete carry defect, all target rows and the seam. It runs at nice 10
under the 4-GiB wrapper with Python -O. The named controls give:

| Source | Consecutive target maxima | Consecutive target conductors for the source's forcing |
| --- | --- | --- |
| retained (1^12,2,3,7), b=1 | 8799305/186793, then 557/13 | 186793, then 13 |
| offset59 least source | 2471/5, then 2183/5 | 5, then 5 |
| offset281 source (5,1,2,3) | 125, then 803/7 | 1, then 7 |
| offset233 source | 26815/7 | 7 |
| 3x-1 through 5 | 7, unchanged | 1 |
| 3x-1 through 17 | 6805/139 | 139 |
| 5x+1 through 13 or 17 | 97/3 | 3 |

The negative 3x+1 controls are checked by exact negation of the two minus
controls. The theorem above assumes positive forcing; the minus rows in
the table are direct finite checks, not an application of the endpoint
theorem. The trivial positive unit cycle has H=0 and remains fixed.

On the retained source the first height vector is

    (-7,-6,-5,-5,-4,-4,-3,-2,-2,-1,-1,0,0,0,-1).

Its literal target loses the factor 13 but retains p=186793. Applying the
same actual-value rule again gives the word (2,1,2,2,1)^3, cancelling p
and reaching the primitive cycle (485,367,557,421,319)/13. This is a
two-step conductor-changing construction derived from the source values,
not an arbitrary choice of a balanced target. Its intermediate is rational.

The offset281 step is an actual admitted descent: source maximum 197 goes
to the integer cycle (73,125,41,101), word (2,4,2,3), maximum 125.
Its defect is -252, divisible by the native modulus 7 but not full D=1967.
The next value-band step loses integrality. The offset59 composite repair
never recovers an ordinary changed target. The 5x+1 sources produce
(61,77,97)/3 at word (2,2,3); ordinary unit forcing and positivity alone
therefore do not justify transferring integrality for this rule.

An additional complete finite test covers all 1,035 cyclic word classes
with 2<=K<=8, K<=A<2K and 2^A>3^K. It checks 1,279 changed steps, at most
three per input, and confirms every terminal word is the mechanical word
at the original counts. The theorem is supported by the argument above;
this finite test is not a universal integer-coverage result.
