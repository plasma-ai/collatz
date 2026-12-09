---
name: research/cofactor_approximation/kernel_selection
title: "Binary relation selection"
desc: "Finite height exclusion, exact spanning obstructions and the unresolved useful signed-selector supplier."
tags: []
sources: []
created: 2026-10-28T18:13:52Z
updated: 2026-12-09T06:46:49Z
---

# Binary relation selection

[[research/cofactor_approximation/_index|..]]

[[research/cofactor_approximation/kernel_selection/evidence/_index|evidence/]]: Exact finite kernel, trap recovery and noncollision stress tests.

[[research/cofactor_approximation/kernel_selection/width_repair/_index|width_repair/]]: Constructive discrepancy bounds, actual-source costs, and the unresolved uniform selection input.

***

The target remains [[theory/models_computation/L9252_binary_block_positive_exclusion/_index|GE_bin]],
the exclusion of one positive ordinary source with an infinite binary-block
code. Write x=36v-5, b=115v-9, p=243, q=128, rho=p/q. The original
clock is retained throughout. For degree d=2m+1 define M[j-1,i] as
epsilon_(i+j)-epsilon_i. A selected integer kernel vector has H=sum|gamma_i|,
G=sum gamma_i rho^i and an ordinary integer N divisible by q^m, with
|N-kappa G|<=H rho^(-m), kappa>=106. Thus 106|G|>H rho^(-m) implies
v_0>=[q^m-H rho^(-m)]/(115|G|). A uniform supplier of useful vectors
with degree at most 2m+1 and subexponential H would exclude every source.

[[theory/models_computation/L9253_binary_block_finite_height/_index|L9253]]
supplies the complete trap and finite-recurrence proof, giving the finite
source floor v_0>10^100 for any infinite chain. It is not the uniform supplier.
Full rational kernel spanning by vectors of height C^m, C<128^3/243^2,
at every sufficiently large m would also suffice: the trapped endpoint vector
then lies in the row space, giving bounded linear complexity, a frozen binary
recurrence, eventual periodicity and the ordinary-integer contradiction.
That eventual hypothesis, denoted BHS, is open.

[[theory/models_computation/L9254_binary_kernel_all_length_spanning/_index|L9254]]
refutes the corresponding all-length spanning assertion by an exact large
quotient order. It leaves useful signed selection intact.
[[theory/models_computation/L9255_binary_kernel_positive_relation/_index|L9255]]
refutes the nonnegative-selector shortcut. Signed selection remains necessary.
[[theory/models_computation/L9256_two_marker_binary_selector/_index|L9256]]
constructs useful signed selectors even for a family with no equal or
complementary windows. None of these implications settles general selection.

## Trap recovery and controls

The tempting one-parameter inclusion X:Lambda_(m+1)->Lambda_m is false:
the source permits degree 2m+3 and its shift has degree 2m+4, outside the
target's degree 2m+1. Even the zero tape gives this domain counterexample.
With two parameters the correct inclusion is

~~~text
X Lambda(m+1,d-1) subset Lambda(m,d).
~~~

Here Lambda(m,d) imposes m constant columns and degree at most d. On a
chain, if the source relation has its first two columns equal,
q<w,X gamma>=p<w,gamma>. This identity is true; it supplies neither compatible
integer representatives of the successive quotient functionals nor their
prescribed binary defects. Those are the missing inputs in the proposed
gluing theorem. They are unproved here, not known false.

First test on the ternary chain 3b'=4b+eps, b_0=1:

| m | kernel rank | rank of vectors below the trap budget | dimension of their annihilator |
| --- | --- | --- | --- |
| 12 | 15 | 14 | 12 |
| 20 | 23 | 22 | 20 |
| 28 | 31 | 30 | 28 |

After imposing a trial recurrence with coprime 2<=q<=6 and q<p<=2q+1,
the only compatible tested pair is p/q=4/3, and it recovers b_0=1. This is
a successful finite recovery test. Before those additional equations, the
annihilator has dimension m, not one: it does not itself identify the source.
No inference from one finite trap to an infinite chain has been proved.

The D=2,3,4 alphabet test at m=12,20,32 confirms the distinction between
random words and planted actual ceiling chains. At m=32 the maximum reduced
spanning norms for random words are 45,68,96. For the respective positive
chains in base (D+1)/D they are 46,35670415,16697904194616. The last two
rates are about 0.543 and 0.951, against log(27/16)=0.523 and
log(64/25)=0.940. All reported kernels had exact membership and full rational
rank checked. These finite observations do not give an asymptotic law.

## 6. Native controls and ordinary integrality

The direct control cycles are: 5->7->10->5 for 3x-1, and
1->3->8->4->2->1 plus 13->33->83->208->104->52->26->13 for 5x+1.

For the signed 3-map the same parity blocks have constants -287,-251 and
multiplier 243/128. After the actual congruence normalization x=36v+5,
128v'=243v+9-eps; with b=115v+9 this becomes
128b'=243b-115eps. The signed tape is {0,-1}. Its periodic fixed points
and physical positivity must be treated with this changed offset. The known
native cycles are not in the prescribed two-block language. No all-orbits
conclusion for the signed map follows from this restricted-language argument.

For the five-map, the block constants are 1187,1087 and p=3125,q=128.
After an actual normalization x=100v+29, the recurrence is
128v'=3125v+880+eps. With b=2997v+880 it becomes
128b'=3125b+2997eps. Now q^3/p^2<1: even a nonzero integer relation of
norm one cannot have the proposed exponentially decaying spanning allowance.
The finite-height hypotheses and BHS consumer do not exclude its control
cycles or its general possible divergence.

Integrality is used when N and I are ordinary integers divisible by q^m
and q^N. These assertions do not turn a 2-adic integer into an ordinary one.
Positivity is used in the periodic contradiction and to show I!=0 after
the recurrence extension has actually been proved binary. The real and
2-adic sums of an arbitrary aperiodic tape are never identified. All source
height estimates use the same v_0 and clock zero; x=36v-5=36z+31 still has
v=z+1. This supplies no unearned same-original cofactor payment.

## Shifts and neighboring scales

Keep the degree and the number of matching columns as separate parameters.
If gamma has m constant columns, then X^s gamma has m-s constant columns,
for 0<=s<m, because its column j is the old column j+s. Its l1 norm is
unchanged and its geometric evaluation is rho^s G. Consequently

~~~text
|G(X^s gamma)| rho^(m-s) / ||X^s gamma||_1
    = |G(gamma)| rho^m / ||gamma||_1.                     (13)
~~~

Thus the repair "shift until the geometric term dominates the tail" is
false as an improvement rule when the consumed matching columns are charged.
This does not rule out combinations of shifts: coefficient cancellation may
reduce their norm. In fact the explicit construction below uses such
cancellation. Nor does it change a fixed-origin estimate into a later-origin
estimate: inserting zero coefficients still refers to the same source.

An exact counterexample to a generic shift escape uses the ordinary positive
ternary control 3 b_(j+1)=4 b_j+epsilon_j, b_0=106, with epsilon chosen
in {0,1,2} to make the next endpoint integral. Its real tail has width 2.
At m=20,28,36,44 the computed independent short sets have ranks 22,30,38,46
inside kernels of ranks 23,31,39,47. Each satisfies N=0 exactly and

~~~text
106 |G| <= 2 H (4/3)^(-m).
~~~

Shifting each vector by 3 preserves this failed selection inequality exactly.
The rational signal ratios are retained in evidence/assets/selection_fixtures.json. Moreover,
any linear combination of these vectors still annihilates the actual endpoint
functional N and hence still fails the sufficient nonzero test. This is a
control of the proposed argument, not a binary GE_bin counterexample.

**Standing:** the shift identity and its limitation are proved. A generic
alphabet-independent escape from a trapped short span is false. Binary
partial-span separation at rho=243/128 remains open.

### 9.2 Nearby scales: a finite recovery test, not a spacing theorem

The periodic-prefix/terminal-defect construction was tested at period 61,
for window sizes 57 through 66. Two continuations after the defect were used,
one zero and one pseudorandom. The period is retained in the JSON, so the
first case can be read without a random generator. Exact kernel membership
and full rational rank were checked for every computed spanning set.

For the zero continuation the largest l1 norms in the computed spanning sets
at m=60,61,62,63,66 were respectively

~~~text
2056743242528084842499034693938,
3390799853708893273249846681659,
99139799747,
10852837,
9912.
~~~

The random continuation shows the same qualitative recovery. These are
**upper bounds supplied by the computed bases**, not lower bounds for the
successive minima, and certainly not an asymptotic statement. The large
quotient order at m=9371 is warranted by L9254's separate exact argument, not by these LLL measurements.

Every case in this nearby-scale test already has a useful relation of norm
2 from equal windows. Thus the test supports the possibility that expensive
spanning directions can disappear at nearby scales, but it does not test a
case in which useful selection itself fails. No theorem bounds the number,
spacing, or duration of expensive scales. It would also be wrong to apply
the finite-prefix recurrence-freezing argument to isolated good scales:
that argument requires a sufficiently long consecutive interval of scales.

**Standing:** the finite upper bounds and their custody are checked; any
uniform scale-spacing or good-interval supplier is open. The test does not
refute this repair, but neither does it supply it.
## Remaining separation problem

The needed assertion is about the partial span of short integer relations,
allowing much longer complementary directions: some short gamma must satisfy
106|G|>H rho^(-m) along unbounded original-clock windows. Its binary
alphabet and particular geometric functional are essential; the ternary
ordinary-chain control defeats arguments based on dimension alone.

The two-marker formula handles a structured family, not an exhaustive
decomposition of arbitrary binary words. Nearby-scale recovery is a finite
observation, not a bound on the spacing of expensive scales. Compatible
integral representatives and binary defects are still missing from a uniform
trap-recovery theorem. These are open inputs, not disproved ones.

Lagarias's Divergent Trajectories Conjecture implies GE_bin, and his
Periodicity Conjecture implies the Divergent Trajectories Conjecture; the
[[research/cofactor_approximation/kernel_selection/width_repair/_index|width argument]]
records the exact source and direction. No converse is established. No
additional recognized implication for the spanning supplier is established here. The resemblance to
Mahler's base-3/2 Z-number problem is an analogy, not an implication or a
proof of independence. Unrestricted original-preserving capture is equivalent
to the target convergence conjecture; these restricted statements have no
independently confirmed strictly weaker status.

## Verification

All results and diagnostics here are author-recorded. Run
`uv run --no-sync python wiki/research/cofactor_approximation/kernel_selection/evidence/main.py`
for the finite alphabet, trap-recovery, neighboring-scale and noncollision
checks. Exact kernel membership and rank are checked; LLL norms are upper
bounds only. The check does not certify the conditional infinite arguments.

The [[research/cofactor_approximation/kernel_selection/width_repair/_index|width repair]]
provides the arbitrary-continuation first-defect construction, a general
discrepancy lemma, and its exact actual-source obstruction. It also records
why decreasing cutoffs do not preserve short spans and what the conditional
source-recovery tests still assume. Uniform useful selection stays open.
