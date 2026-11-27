---
name: research/g0_cycles/synchronous_mixing
title: Synchronous orbit mixtures and cyclic prefix modules
desc: >-
  Literal orbit mixing preserves integrality under a denominator condition.
  Positive mixing is rigid on adjacent-exponent words. A primitive
  three-block rational word blocks signed block descent over the full
  admissible coefficient ring, even under finite composition and repetition.
  The integer-only supplier remains open.
tags: []
sources: []
created: 2026-10-25T00:09:38Z
updated: 2026-10-26T06:06:41Z
---

# Synchronous orbit mixtures and cyclic prefix modules

[[research/g0_cycles/_index|..]]

[[research/g0_cycles/synchronous_mixing/evidence/_index|evidence/]]: Exact finite cells, literal mixture coefficients, modular annihilators and control cycles for synchronous phase mixing.

***

## Target, notation and whole implication

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526,
exclusion of every nontrivial positive integer shortcut cycle]]. This attempt
constructs literal target orbits from mixtures of source phases. The conditional
integrality and descent arguments below are complete, as are the stated
obstructions. The uniform supplier is missing. All new mathematics is
author-recorded; it has no independent review or formal warrant.

Write a positive accelerated word as e=(e_0,...,e_(K-1)), e_i>=1, with
A=sum e_i and D=2^A-3^K>0. Its unique rational periodic states are

    rho_i=sum_(h=0)^(K-1) 3^(K-1-h) 2^(e_i+...+e_(i+h-1)),
    x_i=rho_i/D,                 2^e_i x_(i+1)=3x_i+1.

Empty prefix sums are zero and indices are cyclic. The numerator and conductor
are odd and prime to three. Thus every x_i is an odd rational 2-adic unit,
and e_i is the exact valuation of 3x_i+1. Full D|rho_i is the condition
that the word describes one positive integer cycle; it propagates to every
phase. Rational periodicity alone does not provide it. Let m(e) count
positions with e_i>1, the nonempty even runs in the shortcut word.

The proposed whole argument is the following.

1. A nontrivial integer countercycle has a primitive odd word and all odd
   states at least 3. Its product identity gives
   2^A=product_i(3+1/x_i)<4^K, hence A<2K. Choose a countercycle of
   least primitive block count m.
2. The existing
   [[theory/g0_cycles/L1136_unit_offset_pair_supplier/_calibration|one/two-block
   calibration for the literal-unit certificate family]] excludes m<=2 with
   its stated L328/Rhin premise. The logarithmic source proof is not
   rederived here. **[GAP 1]** Mixing alone has not supplied a new complete
   proof of those base cases. The six-word test below is a diagnostic, not
   a replacement for that qualified full calibration.
3. For a positive target word v with the same K,A, solve the exact prefix
   system M_e c=b_v with coefficient denominators coprime to D. The
   denominator-intersection proof below makes its target one positive odd
   integer orbit whenever the source is integral. Its target cannot be a
   repetition of the trivial word (2), since A<2K. If m(v)<m(e), its
   primitive block count is smaller, contradicting the chosen minimum.
4. **[GAP 2]** A supplier producing such v,c for every hypothetical
   nontrivial positive integer cycle with m>=3 would therefore prove L526,
   conditional on the stated base calibration. Conversely L526 makes that
   supplier vacuous on its integer domain: it is equivalent there, not a
   known strictly weaker keystone. The proposed tool is exact feasibility in
   cyclic prefix modules, coupled to a decrease of the block count.
5. The stronger supplier on all primitive positive rational words is false.
   The three-block word below has no lower-block target over the full
   coefficient ring allowed by the denominator argument. This remains true
   under finite chains and repeated presentations. These failures supply no
   integer countercycle and do not decide the integer-only supplier.
6. A nonnegative mixture with two distinct supported phases would instead
   lower the largest odd value, giving a least-maximum contradiction.
   **[GAP 3]** Its all-word supplier is false uniformly on primitive words
   with two adjacent exponent values, even for arbitrary real coefficients.
   Signed coefficients repair some instances but not the maximum rank in
   the complete K=3,A=5 cell.

The proof changes the prospective sufficient step, not the standing of L526.
The exact failures identify what a different operation must add: use full
integer closure beyond denominator intersection, or change the cyclic module
through a correction whose integrality and decrease are separately proved.

## Literal mixtures and the integrality proof

For i>=0 put E_j(i)=sum_(h=0)^(i-1)e_(j+h mod K), V(i)=sum_(h<i)v_h,
and b_e=(2^E_0(i))_(0<=i<K). Define the K by K integer matrix

    M_e(i,j)=2^E_j(i).

Its row zero is all ones. No invertibility is assumed in the consumer.
The condition M_e c=b_v is (M). It extends to every nonnegative i because
E_j(i+K)=E_j(i)+A and V(i+K)=V(i)+A. In particular sum_j c_j=1 and
sum_j w_ij=1. The exact weight evolution is

    w_(i+1,j)=2^(e_(i+j)-v_i) w_ij.

Therefore

    2^v_i z_(i+1)
      =sum_j w_ij 2^e_(i+j) x_(i+j+1)
      =3 z_i+sum_j w_ij
      =3 z_i+1.

Both the weights and the source states are K-periodic, hence so is z.
This proves z_i=rho_i(v)/D, positive because v is a positive word and D>0.
Suppose now that every source state is an integer. Each z_i has a reduced
denominator supported on coefficient denominators and 2. It also has a
reduced denominator dividing D. Since the former is coprime to D, z_i is
an integer. The literal recurrence with v_i>=1 then forces every z_i odd,
and consequently v_i is its exact valuation. This is one actual orbit,
not a collection of rational or 2-adic points.

In particular Z[1/6] coefficients are admissible for multiplier three.
More generally write R_D={a/b in Q:gcd(b,D)=1}. This full ring is admissible.
It is important not to infer admissibility when a coefficient denominator
shares a prime with D; extra cancellation would then need a separate proof.

If c>=0, every positive c_j stays positive at every row. Two distinct phases
of a primitive cycle have distinct odd values. Thus support on at least two
phases makes z_i strictly smaller than max x for every i. A nontrivial source
has all x_i>=3, so every convex target is also nontrivial. This proves the
maximum-descent consumer. The signed consumer instead uses A<2K and fewer
blocks; it does not claim a maximum bound.

## Uniform obstruction to positive mixing

Suppose all source exponents belong to {a,a+1}. Summing the weight evolution
and using both consecutive row masses gives

    2^v_i=sum_j w_ij 2^e_(i+j).

For nonnegative weights this is a convex average in [2^a,2^(a+1)]. The only
integer powers of two in this interval are its two endpoints. Equality at an
endpoint requires every supported source exponent to equal that endpoint's
exponent. This holds for every i, so every pair of supported cyclic shifts
has the same entire exponent sequence. If e is primitive, only one phase
can be supported. Repeated presentations allow duplicates of that same
phase, which still produce the identical state and no strict descent.

This proof covers all positive real coefficients, not only a finite denominator
or support range. It blocks a named all-word supplier; a conditional rule using
information peculiar to integer cycles remains outside that conclusion.

## Small-cell tests and the first repair

At K=3,A=5 the one- and two-block words are, up to rotation,

    a=(1,1,3),   x(a)=(19,31,49)/5,
    b=(1,2,2),   x(b)=(23,37,29)/5.

Their matrices and inverses are

    M_a = [[1,1,1],[2,2,8],[4,16,16]],
    M_a^-1 = [[4/3,0,-1/12],[0,-1/6,1/12],[-1/3,1/6,0]],

    M_b = [[1,1,1],[2,4,4],[8,16,8]],
    M_b^-1 = [[2,-1/2,0],[-1,0,1/8],[0,1/2,-1/8]].

There are exactly six positive words in this cell. Complete solution of (M)
shows that all nontrivial positive mixtures from a go to rotations of b;
c=(2/3,1/3,0) gives the displayed orientation. These coefficients are not
dyadic but lie in Z[1/6], and their output maximum drops from 49/5 to 37/5.
From b every nonnegative solution is a single shift. Allowing arbitrary
signed rational coefficients cannot lower its maximum: every target has
maximum either 37/5 or 49/5. Thus the signed maximum-rank repair fails too.

The signed block-rank repair succeeds on this fixture:

    source b, target a, c=(1,-1/2,1/2).

It increases the maximum but lowers m from 2 to 1. This is an admissible
conditional map on integer sources, not a new proof of all one-block
exclusions. It motivates the next whole-word test.

## Enlarging the coefficient ring is a real, but incomplete, repair

The word e_7=(1,1,2,2,2,2,2), with (K,A,D)=(7,12,1909), has a left
annihilator modulo 11:

    lambda_i=5^i mod 11,   lambda^T M_e7=0.

Every same-cell target with m<5 has lambda^T b_v nonzero modulo 11.
The complete 462-word cell verifies this; only the seven source rotations
pass that modular test. Thus even signed Z[1/6] coefficients cannot lower
m on this example. It would be wrong to treat that as an obstruction to
every integer-preserving coefficient choice.

Indeed 11 is coprime to D. The larger admissible ring R_D supplies the
one-block target (1,1,1,1,1,1,6) with

    c=(21/11,-10/11,-5/176,21/176,-5/44,21/44,-5/11).

The exact prefix equations and literal target recurrence hold. The repair
uses a genuine additional allowed denominator, not an appeal to approximate
real weights. Its failure point is the distinct next example, where the
obstructing prime is a factor of D itself.

## A primitive three-block terminal object over R_D

Take

    w=(1,1,2,2,1,2,2,2),   K=8, A=13,
    D=2^13-3^8=1631=7*233, rho(w)=12377.

This is a primitive positive rational word with m=5 and gcd(rho,D)=1.
It is not an integer cycle. Its exact states are

    (12377,19381,29887,22823,17525,27103,20735,15959)/1631.

Let lambda_i=2^i mod7, i=0,...,7. Direct integer arithmetic gives

    lambda^T M_w=0 mod7.                              (A7)

Every coefficient in R_D has a defined reduction modulo 7, so any accessible
prefix vector must satisfy lambda^T b_v=0. The same-cell one/two-block
words comprise 8 one-block words and choose(8,2)*4=112 two-block words.
Their complete residue distribution is

    m=1: residue 3 occurs 3 times, 5 occurs 3, 6 occurs 2;
    m=2: residue 1 occurs 6 times, 2 occurs 12, 3 occurs 33,
         4 occurs 6, 5 occurs 33, 6 occurs 22.

In particular none has residue zero. This exact finite obstruction is complete
for the proposed target set, not a cutoff on coefficients or linear solvers.

There is nevertheless an admissible signed reduction to three blocks:

    v_*=(1,1,1,1,2,3,1,3),
    c=(3/2,0,-1/4,1/4,-1/2,-1/4,3/4,-1/2).

These dyadic coefficients solve M_w c=b_v*. The target states are

    (8833,14065,21913,33685,51343,38915,14797,23011)/1631.

The target has the same left annihilator (A7). It is primitive because
(K,A)=(8,13) is coprime. Hence v_* itself, not merely the five-block source,
refutes the proposed all-rational strict block-reduction supplier: m=3 and
every smaller m target is forbidden over the full admissible ring R_D.
Its states are positive and its denominator is nontrivial. No hypothetical
integer orbit is presented as a counterexample.

## Why repetitions and finite chains do not escape

Let C act on a column y by

    C(y_0,...,y_(K-1))=(y_1,...,y_(K-1),2^A y_0).

Then C^K=2^A I, and the jth column of M_e is
C^j b_e / 2^E_0(j). Consequently its R_D column span is invariant under C
and C^-1. More explicitly,

    C column_j(M_e)=2^e_j column_(j+1 mod K)(M_e).

If b_v belongs to this span, every column of M_v does too, because it is
C^j b_v divided by the dyadic unit 2^V(j). Thus the target's entire cyclic
span is contained in the source's span. A finite chain can only shrink the
span. The annihilator (A7) survives every such chain, irrespective of signs,
coefficient sizes, intermediate block counts or intermediate maxima. A final
one/two-block target is impossible.

If e is presented r times, the starting-phase columns indexed by j and j+K
are identical in every prefix row. Aggregate their initial coefficients.
Their prefix powers satisfy E_j(i+K)=E_j(i)+A. Whenever row masses equal one,
this forces V(i+K)=V(i)+A and hence v_(i+K)=v_i. Repetition cannot create a
new primitive target in this operation. In the obstruction cell gcd(A,K)=1,
so every target has primitive length K and there is no hidden shorter period.
This rules out the named repetition repair at all r, not just r=2 or 3.

## Affine corrections and the boundary of this obstruction

The initial positive-mixture proposal fixed every row mass at one to preserve
literal +1. One can instead allow arbitrary row masses r_i and add a
translation d_i. The required correction is then

    2^v_i d_(i+1)-3d_i = 1-r_i.                       (T)

Solving (T) over Q alone supplies no integer descent: its periodic solution
has a denominator dividing D. The choice c=0 recovers the target cycle
equation in d, exposing that issue.
[[research/g0_cycles/affine_reconstruction/_index|The exact affine construction]]
characterizes admissible reconstruction by target-denominator divisibility
and repairs the mod-7 witness above. It also gives primitive rational
obstructions to block descent and maximum descent, with their repetition,
finite-chain and changing-slope scopes stated separately. Thus the present
cyclic-module obstruction does not extend to arbitrary translations. The
integer-only decreasing-target supplier remains open.

The mod-7 obstruction is specifically an extra cyclic component. With
P_e(z)=sum_i 2^E_0(i) z^(K-1-i), it reads P_e(4)=0 mod7. The literal
closure component is z=3; P_w(3)=rho(w)=1 mod7. Since beta(4)=4-3=1,
adding beta*g can change the obstructing component without changing the
z=3 congruence. This explains exactly why the additive-norm correction
is outside the present failure. It does not prove that the corrected element
has a nonzero small determinant norm. This distinction supplies an input to
additive representative selection, not a construction with the required norm
bound.

## Controls and source standing

The literal mixture identity works algebraically for multiplier p and forcing
b, replacing D with 2^A-p^K. Integer preservation requires coefficient
denominators coprime to that conductor; Z[1/6] is not automatically an
admissible ring for p=5.

The actual 5x+1 odd cycles (13,33,83), exponents (1,1,5), and (17,43,27),
exponents (1,3,3), are explicitly accepted. The coefficients (4/5,1/5,0)
map the former to the latter and decrease its maximum. The signed reverse
map (1,-1/4,1/4) lowers its block count and returns the former. Thus an
individual valid descent does not imply a uniform exclusion; the necessary
base cases and supplier cannot be transferred to multiplier five.

The positive 3x-1 cycles through 5 and 17, the negative 3x+1 cycles through
-1,-5,-17, and the trivial positive 3x+1 cycle are recomputed literally.
Positive integer minimality and the +1 base calibration are used only in
the target's domain. Repetitions of the trivial cycle have identical phases
and never produce a strict convex decrease.

All displayed algebra and finite obstructions are source-free author
arguments. The only imported premise in the whole-target implication is the
qualified small-block calibration explicitly linked above. No theorem asserting
nonintegrality of arbitrary words is obtained.

## Failure analysis and remaining input

The consumer genuinely preserves the literal +1 and one integer orbit. Its
failure is the missing uniform supply of a decreasing target. Adjacent-exponent
rigidity kills the positive proposal. Switching to signed coefficients and the
block rank works on the first diagnostic. Enlarging the coefficient ring repairs
the mod-11 example. The mod-7 three-block word then defeats that full ring.
Repetition only duplicates columns, and composition can only shrink the cyclic
module, so neither supplies an escape, even with temporary increases in block
count or maximum. These are separate tested repairs, not a general prohibition
on orbit surgery.

There is no concrete closing correction within this synchronous linear class.
For arbitrary translations, the fixed-source, fixed-target construction is
settled by the linked denominator criterion; a uniform nontrivial target
with a strict well-founded decrease is still missing. Solving (T) rationally
does not supply it. Full-conductor additive representative selection can change the extra
mod-7 component; nonvanishing and strict smallness of its determinant norm
remain independent open conditions. Likewise,
[[theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/_index|the conditional
constant-magnitude half-sum fold]] is a different literal operation with its
own gcd hypothesis and primitive-period decrease. Its changing-magnitude
extension is not decided by these counterexamples.

## Executable evidence and verification scope

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/synchronous_mixing/evidence/main.py
```

The [entry point](evidence/main.py) uses exact integers and fractions and the
shared repository checker. Default and `--quick` check the same full finite
scope: all six K=3,A=5 words, all 462 K=7,A=12 words, all 120 one/two-block
K=8,A=13 targets, the displayed matrices and coefficients, both annihilators,
the exact rational states, and the signed and multiplier controls. All required
witnesses are embedded in the script. It writes no output files and normally
runs in under one second with well below 2 GiB. Every failure exits nonzero,
including under optimized Python.

The finite checks establish the stated complete finite exclusions. The proofs
of adjacent-exponent rigidity, arbitrary finite-chain inclusion and arbitrary
repetition are the written arguments above; sample matrix identities do not
replace them. This is author evidence, not independent mathematical review.

The [[research/g0_cycles/changing_mass_trace/_index|changing-mass trace construction]] specializes the
consumer with an explicit source-based clock. Its return symmetrization gives
the complete positive cone for shorter clocks, and its support-cover family
obstructs shortening beyond the adjacent-exponent class.
