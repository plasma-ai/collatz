---
name: theory/g2_divergence/L797_sign_run_rational_bound/evidence/verify/review
desc: "Complete independent L797 review at its frozen scope."
created: 2026-10-20T17:44:40Z
updated: 2026-10-20T17:44:40Z
---

# theory/g2_divergence/L797_sign_run_rational_bound/evidence/verify/review

**Reviewer:** independent mathematical reviewer, commissioned model
gpt-6-astra. The reviewer had a fresh context, did not author or collaborate on
the subject, and examined a fixed neutral extraction under a charge to refute.
The mathematical work under examination is credited to Plasma AI.

**Subject and date:** the extraction frozen on 2026-10-20, examined on
2026-10-20. It contains all of L797(a)--(c), the supplied I.1 and affine U
identities, the complete AP/AC support needed for the stated irrationality
applications, and the bounded-weight coverage limitation. Exact source paths,
selected sections and reading depth are recorded in [read_account.md](../assets/verification_2026_10_20/assets/frozen_review/read_account.md)
and [the snapshot inventory](../assets/verification_2026_10_20/assets/frozen_review/assets/subject/inventory.json). The actual
assessed text is retained in `assets/subject/`; references to original source
paths do not extend this report to unselected or later text.

**Convention:** T is the shortcut map, with odd branch `(3x+1)/2` and even
branch `x/2`. The seed is `nu=x_0`, whereas the block coordinate is `z_0=x_0+1`.
The signed series has argument `alpha=128/243` and is evaluated in `Z_2`.
The constructions and measure statements concern the source word xi;
`epsilon=mu(xi)` is its pair-balanced image.

The mathematical conclusions listed below survived the examination. Two
literal finite-evidence coverage assertions did not. This is not an
unqualified endorsement of every sentence in the supplied evidence.

| Unit, in verification order | Verdict | Coverage |
| --- | --- | --- |
| S: seed definitions and I.1 | refutation-failed | Well-definedness, actual shortcut itinerary, deposit identity and index spacing, for every prescribed code |
| U: affine pair-balance identity | refutation-failed | Every binary source, with the literal shortcut seed and the displayed constants |
| L: L797(a), (b), (c) | refutation-failed | Whole stated domains, including unreduced rational representations, R=0 and both signs |
| P: AP support | refutation-failed | Construction, optional choices, anti-runs, aperiodicity and finite right extensions |
| A: AC support | refutation-failed | The corresponding support, including actual-letter copying and the stated upper-density bounds |
| V-P: AP value and seed consequences | refutation-failed | Every word produced by the specified choices |
| V-A: AC value and seed consequences | refutation-failed | Every word produced by the specified choices |
| B: bounded-weight limitation | refutation-failed | Each fixed weight and the countable union of the exceptional sets; no universal realizer conclusion |
| E1: exhaustive right-maximal-run enumeration prose | refuted-as-stated | The L797 and AP scanners omit suffix starts, and the L797 scanner also omits R=0 |
| E2: AC finite test “including copying an already flipped tail” | refuted-as-stated | None of the specified first-three-choice tests copies such a flip |

The printed least-slack diagnostic also needs its units stated accurately:
11 is a bit-length proxy, while the exact minimum logarithmic slack in that
sample lies strictly between 10 and 11 bits. The asserted less-than-16-bit
bound remains true. Section E gives exact witnesses and explains why these
finite-evidence findings do not invalidate the infinite arguments.

No tier is asserted here. Acceptance and any standing action belong to a
separate grader and integrator.

## Independence and evidence custody

The reviewer read only the commissioned extraction, the allowed operating
guidance, the fixed dependency interface, and this examination's own work.
The complete mathematical extraction and all four supplied evidence programs
were read. No original uncut subject card, subject standing, author memory,
prior review, sibling verdict, broad repository search, web source or other
working context was consulted.

The subscription table was empty at the preparation and examination boundaries.
The supplied configuration was blind, sealed and without synchronization or
delegation. The table is supporting evidence about channel wiring, not proof
of the actual reading history. No excluded communication or search exposure
was observed. Outbound communication was confined to findings and the private
handoff; no mathematical reply was received or read.

The recorded subject and operating identities matched before reading and
execution. Runtime-only modules were checked for custody and imported, never
read as source. The authorized launcher removed the editable checkout from
the interpreter's import path; its preflight resolved all 25 repository
modules within the supplied frozen runtime. All supplied entry points were
executed through that launcher. The original packet was not modified.

The independent keeper is [independent.py](../assets/verification_2026_10_20/assets/frozen_review/independent.py), with exact input
domains in [assets/inputs.json](../assets/verification_2026_10_20/assets/frozen_review/assets/inputs.json) and frozen source-function
inputs in `assets/subject/evidence/`. It imports only the standard library.
For constructor comparisons and enumeration diagnostics it compiles only the
explicitly named pure function definitions from those retained source files;
it executes no author module body through this route. These comparisons are
distinguished below from the independent algorithms and mathematical proofs.
[README.md](../assets/verification_2026_10_20/assets/frozen_review/README.md) gives ordinary-clone reruns. Raw execution and
communication records are not mathematical evidence and are kept separately.

## S. Seed conventions and the I.1 deposit identity

**Restatement.** Every infinite parity word has one compatible 2-adic
shortcut seed. For every binary epsilon, let `d_j=2+epsilon_j`,
`W_epsilon=1^{d_0}0 1^{d_1}0 ...`,
`N_j=sum_{i<j}(d_i+1)`, `D_j=sum_{i<j}d_i`, and
`p_j=N_j+d_j=D_{j+1}+j`. I.1 asserts

    nu(W_epsilon) = -1 - sum_{j>=0} 2^{p_j}/3^{D_{j+1}},
    p_{j+1}-p_j = d_{j+1}+1 in {3,4}.

The series is a 2-adic series. Admissibility in this block grammar does not
assert an infinite positive-integer realization.

**Weakest interface and derivation.** A compatible residue alone must actually
encode the specified itinerary. For a bit b, the inverse branch is
`g_0(y)=2y` or `g_1(y)=(2y-1)/3`. These map all of `Z_2` onto the even or odd
elements respectively and invert the corresponding shortcut branch. Their
composition for a finite word of length N is

    g_{omega_0} ... g_{omega_{N-1}}(y)
      = (2^N y-C_N)/3^{O_N}.

Consequently that exact parity cylinder is
`r_N+2^N Z_2`, with `r_N=-C_N/3^{O_N}`; the denominator is an odd unit.
The carry recurrence gives

    r_{N+1}-r_N = -omega_N 2^N/3^{O_{N+1}}.

Thus the residues are compatible, the r_N converge, and the limit belongs to
every finite cylinder. Uniqueness follows because an element divisible by
every power of 2 is zero. This proves the needed definition and realization
interface directly, without any proposition about integer divergence.
Every finite cylinder also has positive integer representatives; passage to
the intersection does not preserve that assertion.

Under `z=x+1`, an odd shortcut step is `z -> 3z/2`, and an even one is
`z -> (z+1)/2`. A whole block is therefore

    z_{j+1} = (3^{d_j} z_j+2^{d_j})/2^{d_j+1}.

Here z_j denotes the orbit at the j-th block boundary. Its first d_j steps
are odd and the next is even, so after the d_j odd steps z is odd. Hence
`v_2(z_j)=d_j`, with no integer-realizer assumption.
Unrolling the affine block maps gives

    2^{N_J} z_J = 3^{D_J} z_0+B_J,
    B_J = sum_{j<J} 3^{D_J-D_{j+1}} 2^{p_j}.

After division by `3^{D_J}`, the remaining terminal term has valuation
`N_J+d_J`, tending to infinity. Taking the 2-adic limit proves I.1.
Each summand has valuation p_j, and
`p_{j+1}-p_j=d_{j+1}+1`, which proves convergence and the spacing assertion.
No archimedean estimate on the terminal orbit is being substituted here.

Finite binary support is equivalent to membership in `Z_{>=0}` directly:
a finite binary expansion is a finite sum of nonnegative powers of 2,
and the ordinary binary expansion of a nonnegative integer terminates.
Negative integers are not exceptions to this equivalence.

**Strongest attacks.** The attempted failures were an unjustified positive
integer seed, the wrong odd-step convention, and confusion between nu and z.
The inverse-branch argument blocks the first two. For the constant depth-2
code the block map is `x -> (9x+5)/8`; its periodic seed is -5 and its
z-coordinate is -4. Treating every admissible infinite code as a positive
integer realization, or identifying z with the seed, would already fail here.
The independent backward-branch computations check these distinctions.

**Dependencies and verdict.** Only the selected L601 definitions are used;
their well-definedness has just been established. The I.1 argument is
self-contained within this unit. Verdict: **refutation-failed**.

## U. The universal affine pair-balance identity

**Restatement.** For every binary xi, define
`mu(xi)_{2n}=xi_n`, `mu(xi)_{2n+1}=1-xi_n` and
`F=sum_{n>=0}(-1)^{xi_n} alpha^n`. The claimed identity is

    nu(W_{mu(xi)}) = -269/115 - (2/27) F.

It is an identity of 2-adic numbers, not a statement restricted to a finite
sample or to a special source family.

**Weakest step, independently recomputed.** Sum I.1 in pairs directly.
Pair balance gives

    D_{2n+1}=5n+2+xi_n,    D_{2n+2}=5n+5,
    p_{2n}=7n+2+xi_n,      p_{2n+1}=7n+6.

The two deposits in pair n are

    alpha^n [(4/9)(2/3)^{xi_n}+64/243].

The bracket is 172/243 when xi_n=0 and 136/243 when xi_n=1, so it equals
`154/243+(2/27)(-1)^{xi_n}`. Summing the constant part gives
`(154/243)/(1-alpha)=154/115`. I.1 then gives exactly the displayed U
identity. Pairing is legal because the deposit valuations tend to infinity;
for each fixed modulus only finitely many summands matter.

**Strongest attacks and controls.** An off-by-one prefix sum, a reversed
morphism, a wrong alpha, or the substitution of z for nu changes these
pair deposits. Direct period maps provide exact controls:
the depth periods (2,3) and (3,2) have maps
`x -> (243x+287)/128` and `x -> (243x+251)/128`.
Their seeds are -287/115 and -251/115 respectively, in agreement with U.
The keeper rejects a changed constant, alpha=64/243, and doubled rather than
complemented pairs. These controls are finite checks of conventions, not the
proof for all xi.

**Dependencies and verdict.** This unit consumes the established I.1 identity
and the explicit pair-balance definition, and nothing from U's injectivity
claim or other infinite families. Verdict: **refutation-failed**.

## L. L797(a)--(c)

**Restatement.** Fix one infinite sign sequence `a_j in {-1,1}` and
`F_2=sum a_j alpha^j`. A relation uses distinct nonnegative positions
`i_1<...<i_T`, nonzero integer weights e_t, and
`W=sum |e_t|`. Its coefficients
`c_m=sum e_t a_{i_t+m}` vanish for `0<=m<R`, and its first breaking
coefficient is nonzero with `s=v_2(c_R)<=6`. There is no global upper
bound on W in (a); W<=127 is only a sufficient way to ensure this condition.
For any integers u,v with `v!=0` representing F_2, (a) asserts

    115 * 2^{7R+s} * 128^{i_T}
      < W * 243^{i_T} * (115|u|+243|v|).

A sign run has `sigma in {1,-1}`, shift `k>=1`, start `i_0>=0`,
length `R>=0`, the relation through R letters, and an actual mismatch at
the next letter. It need not be left-maximal. Clause (b) bounds its score

    7R-(i_0+k) log_2(243/128)
      < log_2(|u|+(243/115)|v|).

Clause (c) says that unbounded scores among the finite right-maximal runs of
this fixed sequence, allowing both signs, imply that F_2 is irrational.

**Peel integrality, rederived.** Let
`T_j=sum_{m>=0}a_{j+m}alpha^m` and `w_j=v T_j`.
The algebraic recurrence is
`128 w_{j+1}=243(w_j-v a_j)`, with w_0=u.
It shows w_j is rational with denominator a power of 2. Independently,
`v T_j` belongs to `Z_2`. A rational with a power-of-2 denominator is
2-adically integral precisely when that denominator cancels; hence every
w_j is an ordinary integer. This works for unreduced fractions and even
or negative v. It does not use real convergence to identify a 2-adic tail.

**The valuation separation.** Set `S=sum e_t w_{i_t}`. It is an integer and

    S = v sum_{m>=R} c_m alpha^m.

The first term has valuation `v_2(v)+7R+s`; every later term has valuation
at least `v_2(v)+7R+7`. Since s<=6, the first term cannot cancel.
Thus S is nonzero and

    v_2(S)=v_2(v)+7R+s,
    |S| >= 2^{v_2(S)} >= 2^{7R+s}.

Integer absolute value in this line is archimedean; it is applied only
after integrality and nonvanishing have been established.

**Growth, strictness and specialization.** Put q=243/128 and
`H=|u|+(243/115)|v|`. Solving the elementary growth recurrence yields

    |w_j| <= q^j |u| + q|v|(q^j-1)/(q-1)
           = q^j H-(243/115)|v|.

The subtracted quantity is strictly positive. Therefore
`|S| <= sum |e_t||w_{i_t}| < W q^{i_T}H`, proving (a).
There is no missing coprimality hypothesis.

For (b), choose positions `(i_0,i_0+k)` and weights `(1,-sigma)`.
The breaking coefficient is exactly +2 or -2; W=2 and s=1. The factors
of 2 cancel, leaving `2^{7R}<q^{i_0+k}H`. Taking the real logarithm proves
(b), including R=0. For fixed rational F_2 its chosen u,v and H are fixed;
they cannot grow with the run. This proves (c).

**Strongest attack.** The principal attempt was cancellation of the leading
relation term despite exact rational tails. With
`a=(1,-1,-1,...)`, one has
`T_0=-13/115`, `T_1=-243/115`, and
`243 T_0-13 T_1=0`. Here c_0=256 and all later c_m=-230:

    256-230 alpha/(1-alpha)=0.

The first two nonzero term valuations tie at 8. This is a genuine failure
of the unrestricted leading-term inference, but not a counterexample to
the frozen statement: `v_2(c_0)=8`, outside its hypothesis. Within s<=6
the strict valuation separation rules out precisely this attack. No claim
that 6 is an optimal threshold is needed or made.

The second attempted counterexample was to count arbitrary truncations of
an infinite run. The constant sign sequence has rational value 243/115
and arbitrarily long agreeing intervals; none of those intervals is
right-maximal. The endpoint condition is essential and explicitly checked.
An infinite anti-run of shift k would imply eventual period 2k; thus the
remark about non-eventually-periodic words is valid for both signs.

The independent finite checks include support of size one, R=0, negative
weights, overlapping shifts, boundary weights and unreduced scales 1,2,-6.
They corroborate, but do not replace, the preceding proof.

**Dependencies and verdict.** No project claim or printed external theorem
is consumed in (a)--(c). The only ingredients are the elementary rational,
integer and 2-adic deductions displayed here. The internal order is
(a), then (b), then (c). Verdict for every clause: **refutation-failed**.

## P. AP construction and support

**Restatement.** Let `b=1^1 0 1^2 0 ...`. Start with its first 64 letters.
Before C_m, let P_m be the output length, set `L_m=ceil(P_m/7)`, append
the complement of the actual last L_m letters, and then append the next
P_m unused letters of b as W_m. One may flip the prescribed middle
letter of the first eligible complete base 1-run of length at least 21
inside the first `floor(P_m/2)` letters of W_m. Choices are arbitrary.
Every resulting source must have finite right-maximal anti-runs of
unbounded score.

**Construction and boundary attack.** Here `P_1=64`, `L_1=10`, and
`P_{m+1}=2P_m+L_m>2P_m`. If P=P_m, then

    L_{m+1} <= 15P/49+8/7 <= P/2  (P>=64).

Since L is integral, the next copied tail lies within the last half of
W_m. The eligible flip lies strictly in its first half. Hence the tail
fits in W_m and is unaffected by that flip, uniformly in every choice.
The earlier-middle convention leaves at least ten ones on either side
of a flipped run. Initial and half-open interval endpoints are consistent.

The copy definition gives an anti-agreement of length L_m at start
`P_m-L_m`, shift L_m. This statement is about the actual letters; no
underlying-source equality is being assumed across unrelated blocks.

**Aperiodicity, the weakest application premise.** The base zeros are
`o_n=n(n+3)/2-1`. Its zeros at positions at least 64 have consecutive
gaps at least 12. For m>=2 the copied tail is an unflipped base interval,
so C_m contains at least `11L_m/12-1` zeros. W_m contains at least
`11P_m/12-2` ones, allowing its one flip. At the ends of C_m and W_m,
respectively, these imply positive upper densities; for example the
limsup lower bounds 11/96 for zero and 77/180 for one suffice.
These are upper-density assertions along stated subsequences, not
claims about a density limit.

To make the unbounded-one-run step explicit, let s_m be the source
cursor before W_m. Fresh base positions already used are no more
numerous than output letters already written, so `s_m<=P_m`.
W_m lies below base position `2P_m`. The number of base zeros there is
O(sqrt(P_m)), from the displayed formula for o_n. After at most one
flip, W_m still has P_m-O(sqrt(P_m)) ones in at most
O(sqrt(P_m))+2 runs. Its longest one-run therefore tends to infinity.
The bounds do not depend on any flip choices.

If an eventually periodic tail of period p contains a zero, it has no
one-run of length p. Arbitrarily long one-runs would instead force an
eventually all-one tail, contradicted by positive upper density of zeros.
Thus every AP source is not eventually periodic.

**Strongest attack and score.** The attempted failure was that the planted
anti-agreement might never end, or that adversarial flips could destroy
aperiodicity. The uniform bounds above exclude the latter. An infinite
anti-agreement from a fixed start would give eventual period 2L_m, excluding
the former. Extend the planted interval to its first mismatch, keeping its
start fixed; its right-maximal length R_m is finite and at least L_m.
Writing `lambda=log_2(243/128)<1`,

    7R_m-lambda P_m >= (1-lambda) P_m -> infinity.

Only the exact comparison 243<256 is needed for positivity. No finite
construction sample establishes this limit.

**Dependencies and verdict.** The explicit source and construction, elementary
counting, and the implication from infinite anti-periodicity to periodicity
are established here. No PB4, collision, QP/TW or automatic-placement theorem
is consumed. If a pair-balanced germ is meant in the ANTI terminology,
it is obtained via mu; eventual periodicity of mu(xi) would imply eventual
periodicity of xi by reading even positions. Verdict: **refutation-failed**.

## A. AC construction and support

**Restatement.** The same initial word and fresh source are used, now with
`L_m=ceil(P_m/2)+1` and a fresh W_m of length `2P_m`. The eligible flip
is the specified middle letter of the first complete base 1-run of length
at least 21 inside its first P_m letters. A copy uses the actual preceding
letters, including a flip if present in the copied interval. The required
support is construction, aperiodicity and finite anti-runs with scores
greater than `(5/2)P_m`.

**Geometry.** The recurrences are `P_1=64`, `L_1=33`,
`P_{m+1}=3P_m+L_m>3P_m`. For P=P_m,

    P_{m+1} <= (7P+3)/2,
    L_{m+1} <= (7P+9)/4 <= 2P  (P>=9).

The first tail fits the initial 64 letters; every subsequent one fits
the preceding W block of length 2P. This induction uses only lengths,
not a termination assumption or a choice restriction. A base position
appears in one W block and at most its following C block. Each C differs
from the complement of its base interval at at most one position.

**Density and aperiodicity.** The source cursor before W_m is at most P_m.
The copied base interval lies below P_m and the new W interval below 3P_m.
The zero-position formula therefore bounds their base-zero counts by
O(sqrt(P_m)), uniformly. At the end of C_m there are at least
`L_m-O(sqrt(P_m))-1` zeros among P_m+L_m output letters; at the end of
W_m there are at least `2P_m-O(sqrt(P_m))-1` ones among 3P_m+L_m letters.
Since L_m/P_m tends to 1/2, the asserted upper-density lower bounds are
exactly 1/3 and 4/7.

The one-run counting argument from P applies with length 2P_m and the
same uniform O(sqrt(P_m))+1 zero allowance. The longest one-run is
unbounded even with every eligible flip. Eventual periodicity is then
excluded by positive upper density of zero. This is a proof for every
choice sequence, not an extrapolation from three streams.

**Strongest attack and endpoint.** A copied flip cannot break the planted
relation because C_m complements the actual tail by definition. The
attempt to replace it by the unmodified base tail changes the construction.
The anti-run at start P_m-L_m and shift L_m has length at least L_m.
Aperiodicity again rules out an infinite extension. For its finite
right-maximal extension,

    7R_m-lambda P_m >= 7L_m-lambda P_m > (5/2)P_m.

This uses L_m>=P_m/2+1 and lambda<1; the strict inequality is justified.

The finite author test does not actually exercise a copied flip, as E2
records. The infinite support does not borrow that coverage: the identity
with the actual tail and the at-most-one-flip estimate prove the needed
statement regardless.

**Dependencies and verdict.** Only the construction and elementary arguments
given here are consumed. The separate L798 modular selection, SM exclusion,
collision and placement claims are not premises. Verdict:
**refutation-failed**.

## V. Value and seed irrationality consequences

**Restatement.** For every xi produced by AP, and separately for every xi
produced by AC, `T_xi(128/243)` is irrational as an element of `Q_2`,
and the literal shortcut seed `nu(W_{mu(xi)})` is irrational.

**Derivation and dependency order.** In each family, P or A supplies a
sequence of finite right-maximal anti-runs with unbounded scores.
They are runs of `a_j=(-1)^{xi_j}`, precisely the object of L797.
Clause (c), established in L, therefore excludes all rational values
of the series. No unresolved support premise is left in this application.

Next apply U. If nu were rational, then

    T_xi(alpha) = -(27/2)(nu+269/115)

would be rational. The coefficient -2/27 in U need not be a 2-adic
unit; it is a nonzero rational, which suffices for this implication.
Thus the seed is irrational.

**Strongest interface attacks.** A valid inequality without finite endpoints
would not suffice; P and A discharge that obligation independently.
Irrationality of an unrelated coordinate or of a real evaluation would not
suffice either; U was checked in the same 2-adic field and for nu itself.
The distinction between source xi, pair-balanced code mu(xi), block depths,
parity word and seed is preserved throughout.

**Verdicts:** **refutation-failed** for the AP value consequence, AP seed
consequence, AC value consequence and AC seed consequence separately.
The acyclic prerequisites are S -> U, L(a) -> L(b) -> L(c), P or A ->
its finite-run interface, and then L(c) -> value irrationality -> U ->
seed irrationality. These results do not assert general P5, L528, COL
equivalence, the AR price law or the separate AC/SM exclusion argument.

## B. Bounded-weight coverage limitation

**Restatement.** Under the uniform independent Bernoulli measure on xi,
for each fixed finite W>=2, the scores
`7R-lambda i_T` of every integer relation of total weight at most W are
almost surely bounded above. The exceptional sets for all fixed integer
W have null countable union. For W<=127 this limits the unbounded-score
criterion from L797(a); larger weights still need its valuation hypothesis
when that inequality is applied. The probability statement itself does
not need that hypothesis.

**Weakest step: overlap does not give independence.** For fixed positions
and nonzero weights, expose all letters up to index i_T+m-1 before testing
equation m. All earlier equations are determined. The other terms of
equation m are also determined, and its last term is
`e_T a_{i_T+m}` with e_T nonzero. At most one of the two fresh signs can
solve the equation. Its conditional probability is at most 1/2, regardless
of the overlapping earlier equations. Iterated conditioning gives the
R-equation probability at most `2^{-R}`. Independence of the equations
themselves is neither true in general nor used.

**Counting and unboundedness.** Write n=i_T. There are at most
`(n+1)^W(2W+1)^W` position/weight choices: encode their at most W
nonzero position-weight pairs in W slots, padding with zero-weight slots.
For nonintegral W use floor(W); this only reduces the class.
For any one choice, having any R with score at least B requires the first
`ceil((lambda n+B)/7)` equations to vanish, so there is no extra union
over all larger R. A countable union bound gives

    P(some score >= B)
      <= (2W+1)^W sum_{n>=0} (n+1)^W 2^{-lambda n/7} 2^{-B/7}
      = C_W 2^{-B/7}.

The n-series converges since lambda>0. Let B tend to infinity to obtain
probability zero for unbounded scores. Finally take the countable union
over integer W. Constants depend on W; the conclusion does not assert one
score bound valid simultaneously for arbitrarily large weights.

**Strongest attacks and scope.** Overlapping relations were the attempted
failure of the probability product; the fresh largest-index variable gives
the rigorous conditional estimate. Variable support size is covered by
the padding count. The result concerns independent source bits, not
independently distributed letters of mu(xi). No statistical experiment or
finite random sample was used.

It would be invalid to discard the exceptional set when discussing one
specified realizer, or to turn this theorem into an obstruction to all
methods using bounded-weight information. Neither assertion is made by
the extracted boundary text. The almost-everywhere bounded-sign-run
sentence follows by W=2. Verdict: **refutation-failed**.

## E. Exact finite evidence, defects and controls

### Executed author evidence

All four full supplied programs exited 0. These are actual executions of the
frozen programs, not cached success summaries. Their scope is finite:

| Program snapshot | Full execution observed | Limitation |
| --- | --- | --- |
| `assets/subject/evidence/l797/main.py` | 24 rational instances, 60,208 enumerated intervals, 955 sampled multi-term runs, 8 checks | The interval count is not an exhaustive count of the statement's right-maximal runs |
| `assets/subject/evidence/ap/main.py` | Length 9000, 7 complete stages, both no-flip/all-flip streams, 22 checks | Placement, collision and 27-test outputs confer no added infinite conclusion here |
| `assets/subject/evidence/ac/main.py` | Three length-9000 streams, eight first-three-choice prefixes of length 10000, 27 checks | Modular/placement outputs are outside this examination's infinite conclusion; copied-flip coverage is absent |
| `assets/subject/evidence/seed/u_sections_ab.py` | Silent successful exit of the exact A/B prefix | This is not the original full battery; C--H were not supplied or run |

The U prefix includes 14 words at 96, 288 and 576 bits, its listed
general-(D,m) controls, and mutation controls. The latter general parameters,
word cross-definitions and product identity are execution context only;
no infinite theorem about them is consumed or certified here.

### Structurally different retained routes

The default independent run and its Python `-O` run both exited 0 with identical
results. Every independent verdict check is an explicit condition that raises;
none disappears under optimization.

| Leg | Independent primitive and exact domain | Result and bug class addressed |
| --- | --- | --- |
| Rational inequality | Simultaneous Gaussian elimination of periodic-tail equations; backward endpoint enumeration of all starts, including R=0. All sign heads of lengths 0..2 and periods 1..4, horizon 24, scales 1,2,-6; relation domains in `assets/inputs.json` | 210 cases, 245,550 sign-run checks, 227,274 relation checks; tests forward-peel, suffix-enumeration and denominator errors through different operations |
| Seed identities | Backward composition of the actual inverse shortcut branches, exact periodic fixed points and modular cylinders | 510 depth-code periods, 510 source periods, 42 modular instances at the supplied precisions; independent of forward parity lifting and of using the deposit formula as the seed constructor |
| AP/AC construction | Base zero-position formula and interval addresses carrying source position, orientation and flip, without copying built output slices | 13 comparisons with author constructors, 121 completed anti-agreement checks, 33 finite right extensions on the three length-9000 streams; no truncated extension was counted as right-maximal |
| Coverage | Reverse endpoint enumeration compared with the named frozen pure scanner functions | Exact omitted-suffix witnesses below, including actual default-domain witnesses |
| Finite slack | Exact ratios on all positive right-maximal runs in the author's 24-instance RNG sample; same declared random draws, independently computed tails | 108,043 runs; exact minimum and witness below, rather than rechecking a bit-length proxy |

The constructors' equality checks are useful comparisons, not independent
proofs by agreement. The different source-addressing and reverse-branch
primitives prevent the specific slice-copy and forward-lifting errors being
tested from being repeated in the same way. These finite domains do not prove
the infinite uniformity or measure conclusions.

### E1: enumeration claim refuted-as-stated

For `a=(1,1,1,-1)`, sigma=1 and shift 1, both `(start,R)=(0,2)` and
`(1,1)` satisfy the frozen right-maximal-run definition. The L797 `runs`
and AP `runs_by_shift` functions return the former and omit the latter.
They emit maximal positive intervals rather than every possible right-maximal
suffix. The L797 definition also permits R=0, omitted by its scanner.

This is not merely an artificial function input. The first actual seeded
L797 instance omits `(k,i_0,R)=(1,16,2)` for sigma=1. Its exact head and
period are regenerated and emitted by the coverage leg. The actual AP
base prefix has ones at positions 5,6,7 and a zero at 8; its run
`(k,i_0,R)=(1,6,1)` is omitted. The keeper retains and validates each
endpoint. Thus the literal assertion of exhaustive enumeration is
**refuted-as-stated**.

This does not defeat (b) or either application. Within a maximal interval,
a suffix shifted by h has score smaller by `(7+lambda)h`; a maximum-score
search may therefore use maximal intervals. For R=0 the score is nonpositive,
whereas `log_2 H>0` since `|v|>=1` and H>=243/115.
Those deductions justify a weaker finite-coverage description, but do not
make the original enumeration wording literally true.

### E2: claimed copied-flip test coverage refuted-as-stated

The AC source comment says the first-three-eligible-choice tests include
copying an already flipped tail. The eligible flips are at base positions
240, 682 and 2310. The next copied base intervals are respectively

    [246,642), [837,2220), [2909,7746).

Each flip is before its interval. The first two C blocks precede any eligible
flip. Consequently none of the eight first-three-choice streams copies one
of these flips, even in the complete stage geometry constructed by the
program. The independent constructor comparison succeeds for all eight,
and its output records this geometry.

The claimed branch coverage is **refuted-as-stated**. The actual copying
implementation is consistent with the construction, and A's proof already
handles a copied flip through actual-letter complementation and a uniform
one-letter allowance. No missing infinite application premise is supplied
by pretending that this finite branch was exercised.

The keeper explicitly requires absence of a copied flip in each specified
test geometry. A false absence assertion for flip 15 inside the copied
interval [10,30) is its failing control.

### Exact slack rather than the displayed proxy

The author's sample reports least slack 11 bits, obtained by subtracting
integer bit lengths of the inequality sides. Independent comparison of the
exact ratios gives minimum

    688785372749204574561225 / 590295810358705651712.

It is attained in zero-based sample case 13, with head
`(1,1,1,1,1,-1,-1,-1,-1,-1)`, period `(-1,-1,-1,-1,-1)`,
sigma=-1, k=5, i_0=0, R=5. The ratio lies strictly between `2^10` and
`2^11`. Its logarithm is therefore not 11. The finite less-than-16-bit
assertion is nevertheless true. This distinction is made in the claim's
own ratio units, rather than by comparing another rounded diagnostic.

### Concrete failure controls

Each named control is available as `--control NAME` and actually exited 1
under Python `-O`:

| Name | False input or obligation rejected |
| --- | --- |
| `value` | Add 1 to the constant-sequence numerator in the peel equation |
| `valuation` | Apply leading-valuation equality to the cancelling weights (243,-13) above, outside s<=6 |
| `seed_constant` | Substitute the z-coordinate constant -154/115 for nu's -269/115 |
| `alpha` | Substitute 64/243 for 128/243 in the affine identity |
| `pairs` | Double source bits instead of complementing within pairs |
| `splice` | Corrupt the first letter of the first AC complement block |
| `endpoint` | Declare a constant-word interval right-maximal without a mismatch |
| `coverage` | Allege omission of the actually returned run (1,0,2) |
| `copied_flip` | Allege absence of a copied flip at position 15 in interval [10,30) |
| `slack` | Assert that the sample's exact minimum ratio is below 1 |

The controls test the relevant predicates, including the refutation
diagnostics themselves. They are not evidence for an infinite theorem.
No Monte Carlo inference or independence of correlated samples is asserted.

## Canonical checklist verdicts

The following account applies to every mathematical unit S, U, L, P, A,
V-P, V-A and B. Where a mode concerns only some units, the other units'
inapplicability is stated; silence is not used as a verdict.

| Failure mode or named pattern | Verdict and reason |
| --- | --- |
| “Almost all” upgraded to “all” | Not found in B: its exceptional set is retained. S/U/L/P/A/V are deterministic quantified statements and use no almost-all premise. |
| Induction presupposing termination | Not found. S constructs every finite cylinder and then takes a justified limit; P/A length inductions are algebraic, and run termination follows from aperiodicity. U/L/V/B use no orbit-termination induction. |
| Probabilistic or averaging heuristics as proofs | Not found. B uses an exact conditional probability estimate and countable union bound. The other units consume no probabilistic heuristic. |
| Circular use of an equivalent statement | Not found. The displayed dependency order is acyclic; S does not use L601's wider proposition, and V does not establish its own support by assuming irrationality. B is separate. |
| Exceptional sets dropped from density arguments | Not found. B preserves its null exceptions. P/A use deterministic limsup subsequences, with all flip choices allowed. S/U/L/V use no exceptional-set removal. |
| Finite verification as more than base-case coverage | Not found in the infinite proofs. E1/E2 are explicit finite-coverage defects and are not silently accepted. Every mathematical unit has a derivation independent of the finite samples. |
| Relaxed or averaged system substituted for actual objects | Not found. S uses exact shortcut inverse branches; U uses exact pair deposits; L uses actual tails. P/A copy actual letters; V uses those same sources. B is explicitly about source Bernoulli measure, not integer trajectories. |
| Model-class transport instead of entailment | Inapplicable to all units: no axiom-system or certificate-class extension is classified or claimed new. The concrete source-to-seed maps are nevertheless checked in S/U/V. |
| Infinite-family uniformity inferred from finite cases | Not found. P/A estimates are independent of choices, U and L have universal proofs, and B's constant is explicitly allowed to depend on W. S/V inherit only established uniform statements. |
| Extremal claims in their own units | Checked for the finite slack through its exact ratio, exposing the proxy limitation. P/A limsup constants and unbounded scores are derived in output/source coordinates. B asserts a finite random bound, not an optimum. S/U/L/V claim no optimal constant or attained extremum. |
| Consequence sentences as claim surfaces | Checked separately in L(c), V-P, V-A and B's scope conclusion; P/A aperiodicity and finite endpoints are also independent obligations. No stronger realizer or general P5/L528 conclusion is substituted. |
| Hypotheses used by quantified arguments carried | Not found missing: L keeps integer weights, distinct positions, actual break, s<=6 and v!=0; P/A keep the exact source, lengths and flip rule; U keeps pair balance; B keeps fixed finite W and independent source bits. S/V preserve their map and field domains. |
| Composition inherits unsupported premises | Not found in the reviewed mathematical chain. S, U, L, P and A are proved within the review before V; B is independent. E1/E2 are not premises of that chain. |
| Reproducibility assertions | E1 and E2 are refuted-as-stated; the slack display is qualified in exact units. All four authorized full programs ran; all retained independent checks have specified inputs and reruns. The administrative launcher supersedes unsafe direct-run examples for this examination. |
| Verifier quotations | Inapplicable to the blind mathematical units: prior verifier rulings and subject standing were excluded. Their characterization on an uncut card is for a nonblind grader or integrator, not covered by this report. |
| Verdict words in full | This report uses refutation-failed and refuted-as-stated distinctly. No abbreviation or self-awarded tier is used. |
| Certified brackets fail loudly; periodic phase safety | No capped numeric enclosure algorithm is consumed by S/U/L/P/A/V/B. Exact inequalities 128<243<256 suffice for the score proofs; the optional lower enclosure 9/10 is checked by integer powers in the supplied programs. The keeper's finite slack bracket uses exact rational comparisons. Periodic tails use complete cycles, not an unsafe phase window. |
| A leg without a failing input is decoration | Every retained computational family has the explicit controls in E, with observed nonzero exits even under -O. The infinite measure and aperiodicity legs are mathematical proofs and need no manufactured code. |
| Cache-only gates | Inapplicable as a warrant: no repository gate is relied on. The finite programs were actually executed; output logs alone are not the evidence. |
| 2-adic conjugacy misused for integers | Not found. S proves the exact 2-adic cylinder correspondence and exhibits a negative-integer control. It never concludes that every 2-adic itinerary has a positive integer seed. U/V concern the literal seed; B's source measure is not transported into a statement about all integer orbits. |

The strongest proof-level attack was leading-term cancellation; the exact
outside-hypothesis witness and the within-hypothesis valuation separation are
retained in L. The weakest application premise was finite termination of the
planted anti-runs; P/A establish it uniformly rather than relying on a finite
scan. The decisive convention check was S/U's explicit distinction between
the shortcut seed and its shifted block coordinate.

## Consumed-premise and live-interface account

The actual consumption order, derived from the frozen mathematics rather than
from a frontmatter list, is:

1. Elementary shortcut inverse branches and residue compatibility -> S.
2. S plus the explicit morphism -> U.
3. Elementary tail algebra and valuation separation -> L(a) -> L(b) -> L(c).
4. The explicit base source and construction -> P, and separately -> A.
5. P+L(c) -> V-P's value assertion; A+L(c) -> V-A's value assertion.
6. U plus each value assertion -> the corresponding seed assertion.
7. Elementary independent-bit conditioning and counting -> B.

No printed external theorem is consumed. The invoked elementary facts about
integer divisibility, rational arithmetic, convergent 2-adic series and
countable probability bounds are justified at their uses. No hidden PB4,
L798, I.5, L528, COL or AR result is imported by a name or a link.

At **2026-10-20T06:13:26 UTC**, the fixed permitted dependency helper displayed
only L601's selected metadata, seed/cylinder and finite-support definitions,
and its exact rows in `wiki/standing.md` and `wiki/lemmas.md`.
The [retained narrow reading](../assets/verification_2026_10_20/assets/frozen_review/assets/l601_at_examination.md) records:

| Field | Observed value and treatment |
| --- | --- |
| id / status / tier | L601 / proved / 0 |
| standing | No `standing` field present |
| assumes | No `assumes` field present |
| lean | `Collatz.L601.claim`; neither read nor used as a kernel warrant |
| depends_on | L527, L529, L577, L379; none is consumed by this definition-only use |
| actual definition interface | Identical to the frozen selected interface; no material drift |

L601's tier-0 proposition is not a load-bearing citation. Its quoted
definitions are admissible because S establishes the needed well-definedness
and itinerary properties without that proposition. No pending external
premise grade is needed for any reviewed implication. The internal support
units are assessed in the acyclic order above; this report does not promote
them or use its own acceptance as a premise.

## Limits and returned conclusion

This examination covers the whole commissioned infinite conclusion and its
supplied support. It does not examine the separate AC/SM exclusion proof,
modular selection theorem, collision or QP/TW/automatic placement,
uncountability, COL equivalence, the AR price law, U's injectivity conclusion,
general P5/L528 statements, or Lean statement fidelity. Their presence in
names or additional finite driver checks grants none of that coverage.

The mathematical verdicts are **refutation-failed** at the exact scopes in
the opening table. The finite-evidence assertions E1 and E2 are
**refuted-as-stated**, and the slack diagnostic is a proxy whose exact value
has been separately bounded. Those findings require honest evidence wording;
they are not an assertion that the theorem statements are false.
No missing mathematical input or unresolved consumed interface was found
within the closed subject. Later edits, a wider claim, and any acceptance
decision remain outside this examination.
