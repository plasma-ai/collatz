---
name: research/g0_cycles/nonaffine_words/source_seams
desc: "Exact class controls, failed universal barriers, and conditional asynchronous seams and rounded-mean folds."
tags: []
sources: []
created: 2026-10-27T20:47:01Z
updated: 2026-10-27T22:23:33Z
---

# research/g0_cycles/nonaffine_words/source_seams

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/source_seams/evidence/_index|evidence/]]: Exact input reconstruction, class ranges, prefix graphs, seam defects and native rounded-mean controls.

***

These are author-recorded research calculations. No independent examination,
new verification tier or solution of L526 is claimed. The target is a supplier
of a positive nontrivial literal integer cycle of smaller original rank
(actual primitive odd period, odd maximum), from a hypothetical least ordinary
countercycle. That supplier remains open. The
[[theory/g0_cycles/L2801_four_state_closure_component/_index|four-state conditional constructor]]
and [[research/g0_cycles/nonaffine_words/quotient_images/_index|quotient-image construction]]
remain available; neither their finite recognition tests nor the calculations
here establish uniform source coverage.

All computations are rerun by `evidence/main.py`. The saved words and affine
certificate are exact inputs in `evidence/assets/`; JSON result files named
below are disposable products under `evidence/output/`. No saved success
output serves as verification. The affine witness was found by a deterministic
two-half search; the retained check reconstructs it directly.

## Denominator transport: retain the arithmetic lemma, not the universal scope assertion

**Proved, with explicit hypotheses.** If the source reduced denominator is d
and every target phase belongs to d^(-1) Z[1/M], then its reduced denominator
b divides both d M^t, for some finite t, and |D'|. In particular,
gcd(M,D')=1 implies b|gcd(d,|D'|). Affine states over Z[1/M], and finite
linear combinations of source phases, meet the first premise. For polynomial
degree h the correct source factor is d^h. Compositions of affine relations
have the same conclusion with the union of the coefficient primes. A chain
preserves a class-divisibility condition only when its actual denominator
conditions warrant it at every stage.

The letter identity F_f H=H' F_e gives

    lambda' = lambda 2^(e-f),
    mu' = (3mu+1-lambda)/2^f.

This recursion is correct. It does not characterize every state-dependent
non-affine operation, nor say which guarded state walks exist.

**False extensions, exact counterexamples.** All the following are positive
literal rational unit cycles and have actual period one:

    word (3): X=1/5;
    word (4): Y=1/13=(5/13)X;
    word (7): Z=1/125=X^3.

The first source is the least positive cycle of class dividing 5 other than 1:
the only period-one candidates in that class are 1 and 1/5. The affine target
has smaller maximum but introduces prime 13 through its coefficient ring.
The cubic target has smaller maximum and retains prime support {5} while
raising its valuation. Thus arbitrary coefficient rings do not preserve the
class, and preservation of prime support is insufficient for the fixed-class
divisibility. The affine map has an exact inverse X=(13/5)Y; the polynomial
identity is asserted only on this literal fixed point, not as a global branch
conjugacy. Both pass `evidence/util/class_checks.py` under `python -O`.

## Rational class minima: true class minima exist, but the saved words are not certified minima

**Proved with a fixed class.** Assume the positive class-dividing-c set,
with 1 removed, is nonempty. Because cM is a positive integer, it has a least
(K,M). No strictly lower nontrivial target in the same class-dividing-c set
exists. Affine relations with coefficients prime to D' cannot supply one.
This is a legitimate rational control for that class-preserving operation.
The nonempty assumption must concern a cycle other than 1: the existence of
the fixed point 1 alone does not supply this minimum.

It does not cover every quotient denominator, polynomial degree, or arbitrary
chain. The least cycle of 3x+c here means the image of this exact rational set,
with the scaled ordinary fixed point c removed; it is not an unqualified
changed-forcing nonconstant-cycle statement.

**Exact period and total certificates.**
Both range endpoints and the ordinary minimum bound must be exact. `evidence/util/class_checks.py --classes` rechecks both saved words without
any floating-point decision:

    lower A' = bit_length(3^K'),
    upper A' = bit_length((3+d)^K') - 1.

For class-one exclusion, log r >= (r-1)/r and the cycle product imply

    min X <= K' 2^a / (3(2^a-3^K')),

with the largest right side at the smallest admissible a. Checking every odd
integer through the resulting floor suffices. Every tested seed descends below
itself. Explicit failure exceptions, not Python assertions, protect the check.

| Saved counts | Exact class data | Other pairs checked | Ordinary seed bound |
| --- | --- | ---: | ---: |
| (41,65) | 44835377399, primality also checked by trial division | 29099 | 1199 |
| (306,485) | the saved 439-bit class, not asserted prime | 20539500 | 99831 |

The results imply that a least nontrivial member of either class-dividing set
has exactly the saved K,A. Existence is witnessed by the saved word. They do
**not** prove that the saved word minimizes maximum among those counts.

The lower minimum estimate strengthens without further enumeration:
S_i>=i gives

    C_w >= sum_i 3^(K-1-i) 2^i = 3^K-2^K,
    min X_i >= (3^K-2^K)/D.

Thus every word at the respective counts has minimum greater than 86.738 and
977.744. `exact_class_results.json` retains the exact fractions and complete
class integers. The displayed decimals are informative only. These are valid
lower bounds on the actual, unspecified class minima.

**False: the saved (41,65) word must be rejected by every descent language.**
The following explicit target refutes it:

    source 11224111111211122222212124112111212111151
    target 21321213121212212111121221241211112311211

Both have primitive period 41, total 65 and reduced denominator
d=44835377399. Their maxima are

    M = 356408567665507/d,
    M'= 185818474390615/d < M.

There is a closed dyadic-affine state walk. Start with

    H_0(x)=33076448222 x - 36993133542137

and use the recursion in the denominator-transport section with the displayed source and target
exponents. All 41 slopes and constants belong to Z[1/2], every literal target
edge and the final seam hold, and X_i=(Y_i-mu_i)/lambda_i at every phase.
The slopes never vanish. The script checks primitive periods rather than
presented lengths and retains every state in `same_class_descent.json`.

Construction: a deterministic two-half search imposes cancellation of
D/d=19*29*17021, then checks exact target class and maximum. Once a target is
found, choose lambda_0 modulo d from its numerator divided by the source
numerator, and propagate the state recursion. This is a counterexample to the
universal rejection inference. It imports a searched rational target and is
not a uniform ordinary-source supplier.

## Source-dependent guards: absence from a denominator bound is not blindness of an operation

**Proved narrow statement.** If ell does not divide D', the ell-adic
valuation of the target denominator is zero. Deleting an ell factor from a
source denominator therefore does not change that component of the necessary
target-denominator bound.

**False inference.** It does not follow that source-dependent coefficients,
domain guards, or selection rules cannot use ell-integrality. For example,
for an integer x let r=x mod ell and use

    H_r(x)=(x-r)/ell,       x=ell H_r(x)+r.

This is an affine relation after the state chooses r. It is integral on the
integer source. On x=n/ell, ell not dividing n, no integer r gives an integral
output; the output has denominator ell^2. Source integrality is directly read
by a guarded relation. Positivity, cycle closure and rank do not follow from
this example and are not claimed.

There is a second independent defect: a lower-original-rank target may have
the same K,A and a smaller maximum. Then D'=D, so every source determinant
prime divides D'. The class check tests all other pairs but intentionally omits this one.
The exact (41,65) descent above realizes this omitted case. Those factors are
not clean for all permitted lower-rank targets. Counts alone cannot classify
maximum descent.

Consequently a universal obstruction to relation-based descent has not been established. Necessary denominator bounds do not imply blindness of a guarded operation.

## Integer-prefix repair: integer-prefix guards within the affine mechanism

This attempts the recognition link, not a stronger transport lemma. For a
prefix u of t odd exponents, S=sum(u), let C_u be its carry. Exact valuations
on a positive ordinary source imply

    X_i = r_u + 2^(S+1) z,  z>=0,
    r_u = 3^(-t)(2^S-C_u) mod 2^(S+1),  1<=r_u<2^(S+1).

The odd terminal phase supplies 2^S modulo 2^(S+1); this explains the extra
bit. Hence X_i>=r_u is a proved ordinary-only bound. It uses a finite prefix
and the positive integer lattice, rather than a single absolute minimum or
the target denominator bound. It can distinguish a rational class whose
primes do not appear in smaller-count determinants.

Exact first tests in `prefix_bounds.json`:

| Source | Earliest failing prefix at any phase | Depth sufficient at every phase |
| --- | ---: | ---: |
| saved (41,65) word | 6 | 11 |
| saved (306,485) word | 8 | 21 |
| long p=186793 source | 2 | 6 |
| denominator-14303 minimum | 5 | 8 |
| true denominator-1631 word | 2 | 5 |
| denominator-233 local word | 2 | 5 |

For example, the first phase of the saved 41-word is
50144474174977/d, less than its six-exponent least positive residue 2759.
The ordinary fixed point 1 satisfies its prefix bounds. A nontrivial ordinary
source uses max(3,r_u), so that extra nontrivial-source premise must not be
applied to the fixed point itself.

**Proved conditional consumer.** In the held state graph, replace the
context comparison at x>=3 by x>=L_i=max(3,r_u). If H(x)=alpha x+beta,
a source prefix F(x)=a x+b with a>=alpha and

    L_i(a-alpha)+b-beta > 0

proves H(X_i)<F(X_i). With a closed state walk, the original literal closure,
denominator-six ordinary admission, maximum decrease and nontriviality
arguments still apply. This stays within the affine-state framework.

**First repair failed on the declared controls.** The six-prefix bound and
six-step comparison were inserted into the original 414-state graph. None of
the seven-normalizer hole, denominator-14303 minimum, forcing-295 normalized
word, U_12 target, or the 41/306 words gained an accepted walk. U_12 itself
retains its existing accepted construction.

**Second repair also failed on those controls.** Local positivity of every
state at x=3 is unnecessary when full closure already implies it: for a
positive unit source D>0, any closed target word with the same counts and
positive exponents has Y=C_target/D>0. Removing that local restriction gives
641 states in the same (a,b) box; the prefix comparison still found no new
accepted word. The exact unrestricted walk test now identifies the failure:
the seven-normalizer hole, denominator14303, U_12 target, and saved 41/306
words have no closed walk in this box even with all maximum guards removed.
The forcing295 word has closed walks, but none passes the tested comparisons.
Thus changing those bounds alone cannot repair the five algebraic rejections
in this graph. This is not an all-graph obstruction.

Both probes, literal target checks, native controls and witnesses are in
`evidence/util/prefix_context.py`, `prefix_context_results.json` and
`prefix_full_closure_results.json`. The probes passed with optimization.
No new uniform language-recognition theorem is inferred.

There is a precise limit to the prefix reformulation. Along repeated copies
of any positive periodic rational word, the canonical residues are
nondecreasing. If they were bounded above by its real source value forever,
they would eventually stabilize at an integer with the same residues modulo
arbitrarily high powers of two; that integer would equal the rational source.
Thus all-prefix bounds characterize the needed integrality. This observation
does not make the uniform supplier easier by itself. The useful proposed tool
is the finite bound in a contextual inequality; its tests here did not advance
uniform coverage.

## Other tested mechanisms and controls

**Determinant-residue forcing: tested; arithmetic separation succeeds, closure
supply remains open.** On the unit negative cycle through -17, D=-139 and
X=(-17,-25,-37,-55,-41,-61,-91). Canonical residue quotients with the three
lifts -1,0,1 give only seeds -2,-1,0, which reach fixed -1 or 0. They do not
supply the requested (-5,-7) target. The target-aware residues 678 and 948 at
the first two phases give exactly -5,-7 and literal inverse rows, but import
the desired target. Every positive rational source with denominator139 is
excluded from the integer residue domain. A literal positive class139 control
through 11/139 was generated, of odd period74; its leastness is not proved.
There is no need to assume leastness for this domain test. The tested natural
residue rule fails as a selector, while the general guarded selector remains
unknown; the denominator observation does not prohibit it.

**Next clean class: bounded first test only, open.** At (971,1539), trial
division below100000 finds factor167 and leaves a 1522-bit cofactor. The small
factor is dirty: 167 divides 2^13-3^2=8183. No absorption word or complete
clean-pair certificate for the cofactor has been established. A larger census
would strengthen the family of rational controls, not supply ordinary
recognition, so it was not substituted for the attack on that link. The
unbounded high-minimum class assertion remains conjectural.

**Baker/block-bound blindness: the proposed shortcut fails.** The held
Hercher transcription's Lemma8 uses actual integrality: k consecutive odd
shortcut steps give x+1=2^k a with a a positive integer, hence x>=2^k-1.
For normalized rational x=N/d the identical divisibility gives only
x+1>=2^k/d. The rational cycle with word (1,3), first phase 5/7, already
violates the ordinary bound at k=2. This is an exact re-derivation, not a
premise imported from an unreviewed source. The two large saved words happen
to pass the run-length bound at every phase, but that does not make the whole
ladder class-blind. The retained L119 statement remains a conditional
method-stall result; its full Baker and computational premises have not been
re-proved here. No new block-count ceiling is claimed.

Native integer controls remain intact. The prefix graph, with affine offsets
and prefix residues evaluated for the actual forcing, gives no accepted strict
walk on 3x-1 through5 or17, 3x+5 through23, or the retained forcing295 source.
Their literal integer states satisfy their prefix bounds. The sign reflection
covers the negative unit controls. In particular (-5,-7) is not “the least
negative class-1 cycle” without excluding the fixed point -1 and specifying
an appropriate negative-domain rank; the least-class argument is a positive-domain theorem.
For multiplier five the automatic denominator intersection changes as well:
2^A-5^K need not be prime to3, so denominator-six states cannot simply carry
over. The known native 13-to17 descent does not support a universal exclusion.


## Count conservation and the exact seam defect

**Proved.** Write the full source and target branch maps, for odd multiplier m
and forcing delta, as

    F_w(x)=(m^K x+delta C_w)/2^A,
    F_v(y)=(m^k y+delta C_v)/2^a.

For an initial state H_0(x)=lambda x+beta with lambda nonzero, the unique
affine H_end satisfying F_v H_0=H_end F_w has

    lambda_end=lambda m^(k-K) 2^(A-a),
    beta_end=(m^k beta+delta C_v)/2^a
             -lambda_end delta C_w/2^A.

For m=3 or5, returning to the same affine state as a function forces k=K and
a=A. This remains true when transitions consume and emit whole blocks. It
concerns presented counts only: a target presentation may have a shorter
primitive root. It is not a prohibition of primitive-period descent.

The tested repair allows a state reset only at the actual source fixed point
X=C_w delta/D. The closing condition is

    H_end(x)-H_0(x)=gamma(x-X),

where gamma=lambda_end-lambda. On an integer source, this vanishing relation
has localized coefficients whenever gamma does. Thus a source-dependent seam
can genuinely bypass equality of presented counts. This is a source-dependent
reanchoring mechanism; no global affine conjugacy is asserted.

**Exact successful controls, with literal cycles and inverse base rows checked:**

| Source / target | H_0 | H_end | Actual periods |
| --- | --- | --- | --- |
| unit negative -17 to -5 | x+12 | (256x+3137)/243 | 7 to2 |
| 3x-1 through17 to5 | x-12 | (256x-3137)/243 | 7 to2 |
| 5x+1 through13 to17 | x+4 | x+4 | 3 to3, maximum83 to43 |
| 5x+1 through17 to the (1,3) cycle | x-16 | (4x-63)/5 | 3 to2 |
| forcing295 source through977 to1121 | x+144 | (32x-997)/27 | 6 to3 |

For example, the first state difference is 13(x+17)/243. The forcing295
example has difference 5(x-977)/27. Its target maximum rises from2567 to2891,
but its actual period falls, as required by the original lexicographic rank.
All target phases, valuations and the seam are literal. These controls were
already known as cycles; the calculation establishes the exact asynchronous seam
representation, not discovery of the cycles.

The prime186793 control also admits a seam with full cancellation. For
w=(1^12,2,3,7), X=14455403/(13*186793), choose

    H_0(x)=186793x-1111954,
    v=(4), Y=1/13,
    H_end(x)=(195866656768x-1165967990243)/4782969.

The states have coefficients in Z[1/6], H_end(X)=H_0(X)=1/13, and the inverse
X=(Y+1111954)/186793 is exact. The whole source is recovered from its word
and that base point. Source denominator13*186793 drops to13, actual period15
to1. This is a rational control; it does not infer a nontrivial integer
specialization. The target is the already retained quotient-image fixed point.

**False: integrality of the source makes a proposed reset close.** At the
actual source point the seam defect is exactly

    R=H_end(X)-H_0(X)
     =(delta C_v-(2^a-m^k)H_0(X))/2^a.

Adding gamma(x-X) changes no value at X, so it cannot alter a nonzero R.
For the ordinary source X=1, w=(2), proposed v=(3), H_0=x, one has H_end=x/2
and R=-1/2. Both states have localized coefficients, but the target fixed point
is1/5. Adding the constant1/2 would close the value only by changing the branch
forcing from1 to5. This is an exact failure of the unrestricted reset argument;
it is not a counterexample on the hypothetical nontrivial-source domain.

If X is an integer and lambda,beta belong to Z[1/(2m)], then a closed target
lies both in that ring and in (1/D')Z, D'=2^a-m^k coprime to2m. It is therefore
an integer. Conversely the displayed R=0 equation still demands the full
target cancellation D'|delta C_v. Source integrality and a formally legal
vanishing reset alone do not supply the target word or this cancellation.
The relaxed seam is a valid conditional construction; its uniform supplier is
**open**, at precisely this target-word selection step.

## Determinant-factor repair: integer averages need not be literal words

The next attempt chose a factor of D as the smaller target determinant, so
source arithmetic might force target admission. This was tested on two halves
u,v each with counts(k,a), where

    D=(2^a-3^k)(2^a+3^k)=d_minus d_plus,
    C_uv=3^k C_u+2^a C_v.

Ordinary full cancellation is equivalent to BOTH

    d_minus | C_u+C_v,       d_plus | C_u-C_v.

The factors are odd and coprime. Retaining only the first congruence loses a
part of the full source conductor. Even when it makes the averaged block's
fixed point an integer, the average carry need not come from a literal word.

**Exact failure of the projected fold.** Take

    u=(1,1,3), v=(1,3,1), C_u=19, C_v=31,
    C_uv=1505, D=295, d_minus=5, d_plus=59.

Under forcing59 this is the primitive integer cycle

    (301,481,751,289,463,181).

The source has literal positive closure, target-factor admission
5|C_uv, and forcing prime to5. The averaged carry is25 and the averaged
block map fixes the odd integer295. But the complete six-word (3,5) carry
set is {19,23,29,31,37,49}; it contains neither25 nor any multiple of5.
No literal integer target with those counts exists at this forcing. Actual
iteration sends295 to59 and then fixes59. The formal average does not supply
the target's word, nontriviality or primitive period.

This is changed-forcing scope. The normalized source cancels the factor5 but
retains59; it does not satisfy the full ordinary unit condition295|1505.
The example therefore refutes projected target-factor admission as a supplier,
not the full-unit statement.

**Proved repair at an explicit carry-width hypothesis.** Full cancellation
does give a useful second constraint. Both carries are odd, so
d_plus|(C_u-C_v) forces either equality or |C_u-C_v|>=2d_plus. Across all
positive exponent words of counts(k,a), the exact carry width is

    W(k,a)=(2^(a-k)-1)(2*3^(k-1)-2^k).

The minimum is3^k-2^k (all surplus exponent in the last letter), and the
maximum is3^(k-1)(1+2^(a-k+1))-2^a (all surplus in the first).
Thus W<2d_plus forces C_u=C_v. Equal carries with fixed counts give the same
rational fixed point and hence the same exact valuation word, so u=v. Such a
source presentation is repeated and cannot be the chosen primitive source.
This uses full source cancellation and actual primitivity. It neither assumes
that every source has balanced halves nor counts a repetition as smaller.

Exact examples of the sufficient inequality are half-counts(3,5),(4,7),(5,8),
with widths30,266,910 versus2d_plus=118,418,998. It fails at(6,10), where
the two quantities are6330 and3506; the finite search at those counts still
finds no pair with difference2d_plus. That absence is only the stated finite
test, not a general strengthening of the width bound.

## The full-factor test, a failed parity repair, and a successful repair

At half-counts(7,12) the exact search finds

    u=(1,1,2,1,1,3,3), C_u=2963,
    v=(4,1,2,1,1,1,2), C_v=15529,
    C_v-C_u=12566=2d_plus, d_plus=6283, d_minus=1909.

Clearing the complete normalized denominator gives forcing83 and the
primitive period14 cycle

    (485,769,1195,917,1417,2167,823,
     319,65,139,125,229,385,619).

Here the plus factor really cancels; opposite phases differ by2*83. Their
mean402 is an integer, but it is even, as is its carry9246. An odd-cycle
word cannot have that carry. This shows that the second factor's cancellation
does not by itself repair the word-admission step when the width hypothesis
fails. Again, the remaining normalized denominator83 keeps this outside the
ordinary unit-source premise.

The first parity repair, taking the odd part201, also fails the rank test:
201 ->343 ->139 joins the original period14 cycle. Literal return has been
recovered, but no smaller original rank has been obtained.

The second parity repair succeeds on this control. Choose either nearest odd
integer401 or403 to the source-derived mean402 and iterate the native map.
The seed403 gives

    403 ->323 ->263,
    263 ->109 ->205 ->349 ->565 ->889 ->1375 ->263.

The target word is(3,1,1,1,1,1,4), with actual period7, total12 and maximum1375,
below the original period14 and maximum2167. The seed401 reaches the same
target with a longer transient. Every edge, nontriviality and original rank
were checked. The source-only procedure searched at most2K literal edges from
each seed, then admitted only a nonconstant cycle of lower original rank. It
used no target word as an input.

The inverse is also exact when the cut, rounding branch and transient word
are retained. The two transient exponents from403 are(2,2), so from263,

    seed=(16*263-83*7)/9=403,
    mean=seed-1=402,
    source_base=(2^13*402-83*2963)/6283=485.

The original source word then reconstructs all fourteen phases. The script
checks the corresponding inverse for every closed seed in the declared test,
including the rejected constant and same-rank outputs. This is a literal
integer, positive, full-forcing changed-period construction on its native
control, not just formal averaged closure.

The test on the forcing59 source remains rejected: its mean295 is already odd
and reaches only the fixed point59. Thus the tested nearest-odd recipe is not
a forcing-independent universal supplier. No bound on its transients, no
nontrivial-return theorem, and no uniform rank decrease on ordinary sources
has been proved. In particular its use of balanced halves covers only a case
of the source domain; the odd/coprime-count sources have not been covered or excluded.
The p=186793 and native sign/multiplier controls were addressed by the seam
tests above; none is silently treated as having balanced primitive halves.

## Standing and continuation

The automatic seam-closing premise is false. The target-factor-only fold is
false. The full two-factor identity and the carry-width primitive exclusion
are proved at their stated scope. The oddpart repair fails on a saved native
cycle by returning to the original primitive cycle. Nearest-odd rounding is a
tested successful control construction with exact forward and inverse rows,
but its ordinary nontrivial-return and original-rank supplier remains open.

The useful next question is whether full unit source cancellation can select
a literal rounding/return branch and bound its actual primitive period, rather
than merely making the average integral. This is exactly the hard coupling
ordinary descent requires. The forcing59 and83 examples distinguish formal closure,
odd admission, actual return and strict rank, so a proposed argument has a
specific test at each transition. They do not establish uniform coverage,
and the count-restricted fold cannot replace the whole L526 sketch.


The [[research/g0_cycles/nonaffine_words/literal_returns/_index|literal-return
construction]] handles arbitrary source cuts with an exact inverse. It also
provides multiplier-power weighted means whose auxiliary denominators clear
to integer outputs. Its full-prime control changes primitive period 15 to 5;
the ordinary selection link remains open under the same original rank.
