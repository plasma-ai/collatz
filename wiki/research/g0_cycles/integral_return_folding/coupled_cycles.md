---
name: research/g0_cycles/integral_return_folding/coupled_cycles
desc: "Unbounded defect-cluster descent, delayed recovery across JP, equal-total charge exclusions and the remaining nonperiodic source supplier."
tags: []
sources: []
created: 2026-10-27T16:20:01Z
updated: 2026-10-27T17:14:37Z
---

# research/g0_cycles/integral_return_folding/coupled_cycles

***

Use P=(1,2), J=(2,1), Q=(1,2,2), and the numerator N, conductor D
and affine word map f of the [whole-word construction](global_folds.md).
Here Q is a P/Q coding block; it is the physical D=(1,2,2) of the
short old-hole return alphabet, not that alphabet's Q=(1,1,3).

The whole target remains L526. Choose a nontrivial ordinary countercycle
of least primitive exit count. A complete literal affine target with
fewer primitive exits rules out a coding of that source. A direct
conductor contradiction can rule it out without the least-exit choice.
Both operations below use one entire ordinary source. Their union
does not supply a target or contradiction for every source.

## A complete cluster construction

[[theory/g0_cycles/L2446_cluster_window_literal_descent/_index|The
cluster descent]] covers every cyclic P/J/Q coding in which each J
is followed by Q and at least one Q occurs. There is no separation
condition between defects: JQJQ and arbitrary longer chains are
included. The completely alternating coding is included too.

The two affine states are H(x)=(9x-11)/8 and G(x)=(2x-5)/3. With

    S=121, R=11123, C_P=1123, C_Q=11115,

the exact target for B(JQ)^m, B=P or Q, is C_B R^(m-1) S.
It saves m exits for B=P and m+2 for B=Q. Every unpaired P or Q
anchors a maximal following cluster, giving disjoint macros around
the full source circle. Pure (JQ)^m uses G and has target R^m.
The [proof](../../../theory/g0_cycles/L2446_cluster_window_literal_descent/_proof.md)
retains the internal phase mismatch, complete word totals and all
ordinary target vertices.

Thus an unhandled one-defect P/Q source must have its J followed by
P, as well as exceed the sixty-four-run range of
[[theory/g0_cycles/L2443_one_defect_interspersed_exclusion/_index|the
ordinary inverse exclusion]]. This is a restriction on a remaining
class, not a claim that every such word is hard for every fold.

## A JP factor does not permanently obstruct the same fold

The affine state H passes a JP factor after a longer carry window.
Here is a complete positive-conductor witness:

    w = P J P^6 Q^2 P Q^3 P Q^2,
    t = (1,1,2,5), 1^15,
        (2,1,1,2,1,2,2,1,2,1,4,1,1,2,5,3), (1,1,3)^2.

Both words have K=41 and A=65, and

    Delta = 420491770248316829,
    N(w) = 275630845571473072415,
    N(t) = 309506525083815770827,
    8N(t) = 9N(w)-11Delta.

The source has 24 exits, the target thirteen. This is an affine
identity on the entire source, so it remains valid inside a larger
P/Q-coded word using the same H at its two boundaries. In particular
there is no invariant saying that an exit-saving H window cannot
contain JP. Its source is a rational word control, not an asserted
ordinary countercycle; the identity is an ordinary conditional
supplier wherever the complete source is ordinary.

A greedy numerator decoder can fail at a short right endpoint and
recover when that endpoint changes. The residual is not fixed by
the local JP letters: for QJP it first becomes nonpositive after
six removed terms, while for QJPQQ this occurs after seven. Finite
short-window rejection is therefore not a proof of permanent failure.
The exact recovery identity is recomputed by the cluster claim's
evidence; the separate research checker retains the decoder controls.

There is an exact unbounded-state entry into this remaining problem.
Set M(x)=(3x-7)/2. Then

    M f_(PJ) = f_(112) H.

For every r>=1, put H_r(x)=3*2^(r-5)(x+5)-1 and
T_r=(5,1^(2r-1)). Direct composition gives

    H_r f_(P^r) = f_(T_r) M,
    H_r f_(PJP^r) = f_(112 T_r) H.                         (3)

For the first identity, both affine sides have slope
3^(2r+1)/2^(2r+5). At x=-5, the source P^r stays at -5,
M(-5)=-11, and the target starts with exponent five, sending
-11 to -1, followed by ones that fix -1. The two affine sides
therefore also agree at that point, proving (3) for every r.
This evaluation is an identity proof, not a positive-source substitute.
The row has one fewer odd target step overall, with a dyadic phase
change that depends on r; it is not a closed target by itself.
Its literal guards must also be retained. If r>=2 and the next source
block is P or Q, the endpoint z is 11 modulo sixteen. For r=2,3,4
the endpoint maps H_r(z) are respectively (3z+7)/8, (3z+11)/4,
and (3z+13)/2, all odd integers; for r>=5 this is immediate from
the displayed H_r. The starting H value is odd because the source
starts with P. Both endpoints are positive, and the word identity
then gives every intermediate target valuation. Thus (3) is a
literal open row under these guards, for unbounded r.

For r=1, the same claim without an endpoint guard is false. The
ordinary PJPQ path starting at 87275 has endpoint 124267 just
before its Q block. The proposed target endpoint H_1(124267)=23300
is even. Its target prefix is (1,1,2,5,3), not (1,1,2,5,1).
The general residue at that endpoint determines the extra division;
the affine identity alone does not give an ordinary inserted vertex.

There is a complete guarded replacement. At the endpoint z before
Q, one has z=43 mod64, and E(z)=(z-3)/8 is positive odd. Directly,

    E f_(PJP)=f_(1125) H.

Put b=v2(3z-1)-3>=3. The next actual target exponent is b, giving
the state H_b(z)=(3z-1)/2^(b+3). Every b>=3 occurs on positive
ordinary open PJPQ paths. Indeed impose

    z=(1+2^(b+3))*3^(-1) mod2^(b+4),
    z=N(PJP)*(2^9)^(-1) mod3^6,

and choose a sufficiently large positive Chinese-remainder lift.
Then x=(2^9 z-N(PJP))/3^6 is a positive ordinary source, and
the complete target prefix is (1,1,2,5,b). The research evidence
constructs these paths for b=3,...,64.

The following source grammar changes the carry bound. Write
y=H_b(z) and z'=f_Q(z). Then

    z'=1+9*2^(b-2)y.

If Q is followed by P or Q, its endpoint has first exponent one,
so z'=3 mod4. Since y is odd, this forces b=3. The unbounded
open-path carry above cannot be imported into this restricted
continuation; its larger values have a different next source word.

More precisely, suppose the source begins PJPQP^rQ, r>=0.
Let x_1 be its point after PJPQP^r, just before the final Q.
The complete guarded row is

    L_r(x)=(x+5)/(16*3^(2r+1)),
    L_r f_(PJPQP^r)=f_(1,1,2,5,3,3r+3) H.                (5)

To check the final exponent, in u=x+5 a P block multiplies by
9/8. The last Q-start has x_1+5=48 mod64, of valuation four.
Thus v2(z'+5)=3r+4. After the first five target steps the point
is y=(z'-1)/18, so 3y+1=(z'+5)/6 has valuation 3r+3. Its
odd quotient is precisely L_r(x_1). This proves integrality,
positivity and every target valuation, as well as the affine row.
The target has six odd steps and sum 3r+15; the source part in
(5) has 2r+9 odd steps and sum 3r+14. The state has changed;
this is an open row, not a closed descent with equal totals.

A reset using only a following Q-run already fails for r=0 and
r=1, at every run length. Evaluating a proposed identity
H f_(Q^s)=f_t L_r at the rational fixed point 23/5 of Q would
force t to send 1/(5*9^r) to 19/5. Both endpoints are odd
two-adic rationals, so any such positive word has the actual
valuations throughout. At r=0, the point 1/5 is fixed by
exponent three and cannot reach 19/5. At r=1, the exact orbit is

    1/45 -> 1/15 -> 3/5 -> 7/5 -> 13/5 -> 11/5 -> 19/5,

with word (4,1,1,1,2,1), followed by the (1,1,3) cycle through
19/5. The affine slopes would require |t|=3s+5, but every hit
on 19/5 has length 6 mod3. This is impossible. These rational
tests obstruct the proposed affine identity, not an ordinary
source orbit. They leave interspersed P/Q resets and other states
open, and do not contradict the longer JP recovery witness.

The subsequent all-one emission can also be tracked exactly. For
Z(x)=u(x+c)-1, a source letter a and target letter one give

    u' = 2^(a-1)u,       c'=(3c-1)/2^a,
    Z' f_(a) = f_(1) Z.                                    (4)

Thus P fixes c=5 while doubling u; Q sends c to (27c-23)/32
and multiplies u by four. Formula (4) is an affine identity: emitting
a one is literal only when its target endpoint is odd integral.
For example r=4 followed by Q would give 6z+20 after three target
ones, an even endpoint, so those three emissions are invalid.
These are variable states, with their required guards still visible.
The complete JP witness demonstrates
that recovery is sometimes possible after those states have grown.
No bound, regularity assertion or return theorem is inferred.

Arbitrary JP contexts remain open. The missing construction is a
complete return rule from (3)-(5), allowing other emitted letters,
across arbitrary following Q and P runs and back to the starting H,
retaining every target integrality and exact-valuation guard.
The alternative is to use ordinary closure to reject precisely the
sources on which no such return occurs. A fixed list of recovery
windows has no such coverage proof.

## Combining rotations stays affine

For a fixed cut of one cycle, every rotated point has the form

    x_r = (3^r x+N(prefix_r))/2^(A_r).

Consequently any combination y=sum alpha_r x_r+beta with coefficients
in Z[1/6] is itself H_w(x)=u_w x+v_w with coefficients in Z[1/6].
If it gives a literal target of the same totals, it satisfies the
same whole-word affine conjugacy equation. Combining rotations can
escape a prescribed finite pool or the requirement of one common
map on all background blocks. It does not escape affine conjugation
of the complete word.

The bounded two-rotation proposal N(t)=N(w_r)+N(w_s)-cDelta has
an exact finite failure already for

    w = PPPQQPPQPPQQJPPPQQQPPQQQPPPQQQPPPQQQPPQ,

where these are block letters. This word has K=96, A=153, Delta>0,
and gcd(N(w),Delta)=1. For every rotation pair, including equal
rotations, and every integer |c|<=7, no decoded target saves exits.
The [research checker](evidence/coupled_cycles.py) enumerates that
entire finite candidate set. Even c cannot give an odd numerator.
This is a failure of that bounded candidate family on a rational
source. It does not refute the ordinary-only supplier, unbounded
coefficients or larger source-dependent operations.

## Closed-source charge beyond a repeated background

[[theory/g0_cycles/L2447_equal_total_mixture_exclusion/_index|The
equal-total mixture exclusion]] supplies a direct contradiction for
an unbounded class that contains JP defects. If complete blocks U,V
have the same k,a and numerator difference e, put b=2^a, c=3^k and

    S_t=sum_(i=0)^(t-1)b^i c^(t-1-i).

For a mixed source of t blocks, N(source)=N(U)S_t+eW, where W is
a proper positive subsum of S_t. Ordinary closure forces S_t to
divide eW. If gcd(e,S_t)=1, this contradicts 0<W<S_t. In particular
a difference consisting only of factors two and three works at every t.

For U=P^r Q^s and V=P^i J P^j Q^s, i+j+1=r, one has
e=2^(3i+1)3^(2j+3s). Hence every mixed cyclic word over these two
fixed complete run blocks is excluded. One defect in any repeated
fixed-run background is excluded at every number of runs, with no
height or finite-period threshold. More generally one adjacent
exchange of exponents differing by one in any proper power cannot
produce an ordinary cycle word, even across a cyclic copy boundary.

This closed-source obstruction coexists with arbitrarily long ordinary
open paths of precisely that shape, including j>=1. For example take
L copies of PPQQ and replace the first P in one interior copy by J.
For its full exponent word of totals K,A choose

    x = (2^A-N(w))(3^K)^(-1) mod 2^(A+1),
    x = 10 mod27.

The Chinese remainder theorem supplies arbitrarily large positive
integers x. The first congruence realizes every prescribed valuation;
the second supplies an initial Q-endpoint residue x+5=15 mod27.
Every subsequent valley has that same residue. In u=x+5 the normal
PPQQ map has slope 59049/65536<1 and positive bounded translation;
the exceptional JPQQ map has the same slope and another fixed
translation. For sufficiently large x, all forward valleys decrease
and stay above any prescribed floor. Thus the inverse parser accepts
arbitrarily many increasing valleys with a single j=1 exception.
The research evidence constructs and reverses 65- and 128-row examples.
No height-independent local rejection follows even after excluding
the JQ case. The full closed-source charge excludes these words for
a reason unavailable on their open paths.

Several distinct charges can be handled by
[[theory/g0_cycles/L2448_bounded_charge_rigidity/_index|bounded-charge
rigidity]]. If equal-total blocks have numerators n+e q_j with
integral charges spanning an interval of width less than b=2^a,
and gcd(e,S_t)=1, closure forces their chosen charges all equal.
Indeed W/S_t is an integer j between the charges; reduction of
sum_i(q_i-j)b^i c^(t-1-i)=0 modulo b forces q_0=j, and iteration
forces every digit to equal j. This keeps the complete nonconstant
charge instead of treating it as a proper zero-one subsum.

For every fixed r,s with positive conductor, this excludes all
mixtures of P^rQ^s and the words P^iJP^(r-1-i)Q^s, allowing
different defect positions in different blocks. Take e=2*3^(3s)
and charges zero and 8^i9^(r-1-i); their width is at most
9^(r-1)<3^(2r+3s)<2^(3r+5s).

It also crosses unequal individual run lengths by using larger
equal-total blocks. For example the full eighteen-word alphabet
containing two P and two Q blocks in any order, with at most one
P replaced by J, has numerator range [148813,215389]. With e=2
its charge width is 33288<65536=b. Thus any mixed concatenation
of these blocks is excluded at arbitrary length. In particular,
PPQQ, PQPQ and JPQQ can be combined in any nonconstant order:
individual run lengths vary, and a defect can be followed by P.
The proof gives further explicit parameter ranges.

For an arbitrary nonperiodic background, equal-total blocks with
the required width are not supplied. Arbitrary unequal-total
blocks need not have the common factor S_t. The width itself is
essential to this inference: the formal charges (0,b+c) have
W=bS_2 despite being distinct. This arithmetic counterexample
is not an asserted pair of source words or an ordinary countercycle.
These are the exact remaining inputs to extending the charge route.

There is also a necessary arithmetic condition on this partition.
If a source of totals K,A has t>=2 equal-total blocks, then t
divides both K and A. For a P/J/Q source with R copies of P or J
and S copies of Q, K=2R+3S and A=3R+5S. The coefficient matrix
has determinant one, so gcd(K,A)=gcd(R,S). Coprime total counts
cannot admit such a nontrivial partition, at any cyclic cut. They
require a different ordinary-source operation; a larger fixed-block
alphabet does not remove this limitation.

## Standing and the next link

All results here are author-recorded. The cluster construction,
equal-total mixture exclusion and bounded-charge rigidity have complete proofs at their stated
scope. The JP witness refutes the permanent local obstruction, and
the two-rotation example refutes only its finite candidate family.
None supplies whole-source coverage for arbitrary nonperiodic JP
backgrounds, other defects or nonbinary words.

The next fold construction must track recovery states through arbitrary
P/Q continuation without imposing a fixed recovery length. The direct
alternative must control a nonconstant full charge on the actual source,
rather than substitute a common geometric factor it does not possess.
These are live constructions within the whole-source folding frame.
Both retain positive 3x-1 and 5x+1 controls, H19 nesting, normalized
aliases and arbitrary finite ordinary paths. The one-exit base still
supplies the sign-specific step in the least-exit whole-target sketch.
