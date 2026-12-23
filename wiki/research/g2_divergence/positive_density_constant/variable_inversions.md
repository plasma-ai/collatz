---
name: research/g2_divergence/positive_density_constant/variable_inversions
title: "Variable odd counts in the inverse tree"
desc: |
  A report on the variable-count argument for visits to one.
  The finite timed count and the natural density use different last steps.
tags: []
sources: []
created: 2026-12-20T04:11:06Z
updated: 2026-12-22T20:57:32Z
---

# Variable odd counts in the inverse tree

[[research/g2_divergence/positive_density_constant/_index|..]]

***

Six working proofs give explicit bounds for visits to one.
Write $\rho$ for natural density among all positive integers and
$A(N)$ for the count of odd $v\in(N/3,N)$ meeting the deadlines
$\lfloor10.42818\ln v\rfloor$ ordinary steps and
$\lfloor3.47606\ln v\rfloor$ odd returns.

The [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/adaptive|adaptive argument]]
uses the first count to select the second duration. The remaining
precision determines which of 165 continuations are available.
Under its [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/inputs|input hypotheses]]
the bounds are
$$
 \rho>2^{-25908},\qquad A(N)\ge\lfloor N/2^{26102}\rfloor
 \quad(N\in\mathbb Z_{>0}).
$$
Both require the starting deficits and binary likelihood estimates.
The first uses a central mass and prefix shape assumed separately
on the accepted family. The second uses a visit pack with discrepancy
at most $13119$ at level at least $135000$.

The two-test argument, *A timed Collatz density bound with
exponent 42,802*, gives
$$
 \rho>2^{-42608},\qquad A(N)\ge\lfloor N/2^{42802}\rfloor
 \quad(N\in\mathbb Z_{>0}).
$$
It compares all eighteen unit classes modulo 27. At each of six
precisions it permits either of two receiver tests. The first
prepares 1028 binary positions and conditions on 600 trits.
The second prepares 800 positions and conditions on 456 trits.
Both use threshold $4.352$ on a calendar with two wider windows.

## One bound for discarded openings

For some steps in the comparison, a 57-position opening permits
many choices for each prescribed final class. Some choices have
to be discarded. Counting their odd endpoints together gives
at most 13009 discards per input, across all initial mark counts
and all classes. No one coordinate of the transfer vector carries
more than a sixth of its sum. This turns the bound on the number
discarded into a bound on the weight lost. The resulting deficit
at 4091 trits and 44795 shortcuts clears the required value by
more than $.13866$ bits.

A separate GPT-6 reader, independent of the source writers and
the GPT-6 card author, read the eighteen-class argument and the
supporting clock, calendar, receiver and opening arguments. The
reader inspected the programs and checked the final arithmetic
on the saved entry. That reading did not regenerate the starting
tables or flows, run the full replay or derive the outside laws.
The reader raised a scale issue. The level uses $N/((9/4)t)$.
Taking $\log_2 N\ge448532$ leaves two bits for the conversion
and lets the proof keep the discrepancy bound $26119$. The
direct tree estimate covers the intervening scales.

The card author derived the [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/eighteen|comparison and count]],
including the combined loss and the placement of spare doublings.
The [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/early|calendar calculations]]
and [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/native|preparation estimates]]
give the steps from the external analytic inputs to the lower
thresholds. L14009 states the implication from the precise
receiver, support, expansion and counting hypotheses. In
particular the pointwise counting input must cover the union.

## A comparison on the six units modulo nine

The earlier text *A Collatz density bound with exponent
49,132* gives the following conditional estimates.
$$
 \rho>2^{-48938},\qquad A(N)\ge\lfloor N/2^{49132}\rfloor
 \quad(N\in\mathbb Z_{>0}).
$$
The two clauses use the same six receiver sets at the score
threshold $4.755$. The limiting clause keeps the earlier central
mass hypothesis. The timed clause requires a visit pack with
$2D-B\le26119$ on every accepted extension, where $D$ is the
number of odd inversions and $B$ is the shortcut length. The
earlier pack allowed $70499$.

For each initial mark count, opening words can prescribe any
one of the six final residues. The main comparison therefore
uses the mean of six output densities. A convex hull of positive
vectors controls the loss for every conditional binary bias.
Summing the opening estimates before grouping by the total
number of marks gives a geometric average over the remaining
precisions. At 4149 trits and 51212 shortcuts the certified
deficit exceeds the required $423.689075$ bits by just over
$.00826$. The tree then retains more than $1/12$ of the mass
after failures are removed.

A separate GPT-6 reader, independent of the source writers and
the GPT-6 card author, read the six-state comparison, opening
counts, deletion bounds, tilted variance and tree and deadline
arguments, and inspected the relevant code without executing it.
The reader identified a clock issue in the working text. Spending
the spare doublings before the first five would leave too little
time for the separate opening tests. They can be spent after the
full comparison, since doubling permutes the two unit digits.
The reader recovered both exponents with that correction. The
external score, expansion, support and forecast statements were
taken as hypotheses.

The card author derived the [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/six|whole-word comparison]]
and [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/deadline|count from the shorter pack]]
and replayed the finite checks. The comparison uses a single
reference measure across opening counts, even when several
different opening words work on one input.

The previous calculation using four variance tests gives
$\rho>2^{-97425}$ and $A(N)\ge\lfloor N/2^{97619}\rfloor$
under its own hypotheses.

## Four variance tests and both output digits

The working text *The exponent 97,619 with both deadlines* lets
the inverse path choose among six receiver precisions. Its
[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/receivers|score estimates and forecast hypotheses]]
use a threshold of $4.755$ and must hold for every extension of
an accepted residue. The older forecast implication at $5.765$
does not by itself give these inputs.

The [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/variance|calculation]] begins with four tests
on the same failure set and transfers bounds on the first 600 trits
using both nested sets and quantiles. The sweep keeps the unused
binary positions intact and lets a word choose either unit output
digit. At 6860 trits the failure deficit exceeds the requirement
by just over $.0184$ bits. The [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/segments|sum over path segments]]
leaves more than $1/12$ of the original mass after failed crossings
are removed. The reciprocal sum costs less than $97352.2689$ bits.
The two counts add 72 and 266 bits respectively.

For this extension a separate GPT-6 reader, independent of the
working text and the GPT-6 card author, read the main proof,
the receiver estimates including the two cuts, both starting
calculations, the four-bit comparison, the integer lift, the
window and mask estimates and both paired tree arguments. The
reader traced the variable precision through the two counts,
compared the earlier inputs with `Offers`, `LateInput` and
`ActiveClock`, and inspected selected code. The reader recovered
both costs without executing the certificates. The card author
derived the transfer from the stated score bounds, the sweep
inequality, the retained mass and both costs, and ran the finite
calculation. The stronger forecast implication and the upstream
score estimates remain hypotheses.

## Keeping the opening trits

With the previous full score set the density exponent is $140795$
and the timed exponent is $140989$.

The working text *Keeping the trits in the opening step* uses
[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/nested|ten nested sets]] at 600 trits.
They measure how often a further 1800 trits give a sufficient
score. This uses the score bounds and the two local lift laws
for each set. Both forecasts must hold on the entire score set.

The [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/opening|main inverse path]] begins with five
doublings. Short tests on the original law control the cost of
initial smoothing. An extra low mark on most slices improves
the expansion bound, and replacing the entropy function by a
tangent near zero charges for the cutoff only once. At 7073 trits
and 147436 shortcuts the resulting deficit is $690.953125$ bits.
The [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/paired|paired tree]] splits two side branches
after revealing their common next trit. More than $1/20$ of the
original mass remains after discarding failures. The reciprocal
sum costs less than $140722.977695$ bits. Timed counting adds
266 bits and taking the limit adds 72.

## Starting with five odd inversions

The earlier working text *A variable number of odd inversions in a
Collatz density bound* uses the selected family alone. It gives
$$
 \rho>2^{-164039},\qquad A(N)\ge\lfloor N/2^{164233}\rfloor .
$$

The [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/inputs|numerical and forecast hypotheses]] concern
one set of residues modulo $3^{2400}$. At a fixed inverse duration
a row can spend several different numbers of ternary digits. For
each choice, charge the relative entropy of its observed frequency
against its expansion weight. Minimizing the resulting sum gives
[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/sweep|the adaptive recurrence]]. The
[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/five|five-mark comparison]] and
[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/headers|header calculation]] allow a bound of
$48490392/65536$ bits on the deficit of failures on each unit
digit at 7108 trits and 170686 shortcuts.

At $Q=3^{7108}$ stop the tree from five at $24Q$.
A [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/tree|power mean of order $-16$]] controls a process
with uniform extra digits. For actual paths, sum the bad events
over possible starting integers. This retains more than $1/20$
of the mass on paths with at most $10\log_2(24Q)$ secondary edges
and mass at most $2^{75}u^{-.94125}$ each. Rejecting impossible
four-step returns shows that failures take less than $.418/24$.
The remaining mass exceeds $1/32$. The
[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_proof|reciprocal sum]] of the resulting incomparable
lifts costs less than $163966.896395$ bits.
Visit packs add 266 bits for the timed count. A
[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/band|direct count]] covers smaller scales. The
[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/limit|harmonic argument]] instead adds 72 bits in
the limit.

## Reading and scope

The working notes do not identify the writers or their models.
A separate GPT-6 mathematical reader read the variable-count,
five-mark, tree, direct-count and header arguments in full, the
policy discussion and scalar checks, the numerical and limiting
sections of the threshold analysis, and the statements of
`Timed`, `at_level`, `Offers` and `VisitPack.count`. The reader
worked independently of the GPT-6 card author and took no part
in writing the notes. The reader recovered both costs and the
overlap of the two finite ranges, without running certificates.

For the exponent $140795$ the reader also read the opening and its
scalar checks, the header gap and averaging arguments, the nested
sets, the paired tree, both window comparisons, the tangent
argument and the selection and offer statements. The reader
recovered the costs for that proof and checked where the common
score set enters both forecasts. This reading did not include
a replay of the finite calculations.

The card author read those arguments and the supporting harmonic
count and reconstructed the implication in
[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|L14009]]. The [[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/evidence/_index|finite checks]]
include all four recurrences and the depth-20 tree calculations.

This report carries no tier or verification record. It does not
supply a check of the external development, a bound for every
target or a proof of density one.
