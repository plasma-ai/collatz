---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals
desc: "Signed full-conductor residuals, adaptive binary-carry cancellation and admissible descent, and the remaining arbitrary-word decomposition problem."
tags: []
sources: []
created: 2026-10-24T17:50:00Z
updated: 2026-10-26T14:42:23Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals

***

The target remains
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of
nontrivial positive integer cycles]]. Signed sums give a way to retain
nonvanishing before asking for a size estimate. Explicit constructions
cover a two-period grid and, with bounded integer coefficients, every
binary copy-end decoration of a base satisfying the stated size bound.
Uniform coverage of arbitrary words remains open.

## Certificate and full-target implication

For a word $w$ with positive conductor $\Delta=2^A-3^K$, write its
rotation values as $x_j=\rho_j/\Delta$. All $\rho_j$ and
$\Delta$ are odd. Choose an odd set of distinct indices $J$ and signs
$\epsilon_j\in\{-1,1\}$. Then

$$
R=\sum_{j\in J}\epsilon_jx_j
   =\frac{N}{\Delta},\qquad
N=\sum_{j\in J}\epsilon_j\rho_j
$$

has odd numerator and is nonzero. If $|N|<\Delta$, full conductor
divisibility is impossible. On an integer cycle every $x_j$ is an odd
integer, so $R$ would be an odd integer of absolute value at least one.
This is the exact point at which one orbit's integrality is consumed.

More generally, integer coefficients $h_j$ with odd sum make
$\sum_j h_j\rho_j$ odd. The same certificate is valid whenever its
absolute value is below $\Delta$. This broader class allows repeated
integer coefficients at one coordinate; it is distinct from requiring
distinct indices and coefficients $\pm1$. The explicit adaptive
construction below uses this broader class.

Without coefficient control, existence of this broader certificate
merely restates nonintegrality. In fact
$\gcd(\rho_0,\ldots,\rho_{K-1})=\gcd(\rho_0,\Delta)=g$:
the recurrence propagates the right-hand divisor through all rotations,
and any adjacent recurrence shows that the left-hand gcd divides
$\Delta$. Bezout coefficients give $\sum_jh_j\rho_j=g$.
Since $g$ and every $\rho_j$ are odd, $\sum_jh_j$ is odd, and
the value is $g/\Delta=1/q$, where $q$ is the reduced denominator.
It is below one exactly when the word is nonintegral. A useful supplier
therefore needs a controlled construction or an admissible descent,
not this unrestricted existence statement alone.

The coordinate list may also include the block quotients
$a_i=(x_{s_i}+1)/2^{k_i}$. The block equation gives
$3^{k_i}a_i=1+2^{\ell_i}x_{s_{i+1}}$, so each quotient has an odd
numerator over $\Delta$ and is an odd integer whenever the orbit is
integral. The same odd-support argument applies to this extended list.

A sufficient uniform assertion is that every primitive nontrivial word
with positive conductor has such a sum in the extended list. Its
conditional implication to L526 is immediate from the preceding argument;
the assertion itself is open. It is not a known strict weakening of L526.
An exhaustive search for the finite sign patterns is a uniform algorithm
if the assertion is true; naming that algorithm supplies no size proof.

The whole argument has three links: encode a hypothetical cycle by its
word and full divisibility; construct an odd-support sum with absolute
value below one; contradict its odd integrality. The first and last links
are proved. The middle link is proved only on stated families.

[[theory/models_computation/L5460_unit_shift_odd_residual/_index|A literal unit translation]]
also accepts a nonzero residual with even coefficient sum and magnitude
below two. An exponent-one edge converts it to the required odd residual
at a maximum-coefficient cost of three. Exact collisions do not meet
that input. The
[[research/models_computation/odd_coset_residuals/_index|additive theorem-interface analysis]]
retains this repair and the limits of the concentration import:
[[theory/models_computation/L5461_one_block_concentration_failure/_index|an infinite one-block family]]
has exponentially small point and unit-scale concentration even after
adjoining its block quotient, while concentrated integer controls keep
the nonzero parity gaps. An integer-only premise or a constructive
high/low-concentration dichotomy remains open.

[[theory/g0_cycles/L1060_signed_block_and_motif_calibration/_index|L1060
calibrates the extended list for every nontrivial one- and two-block word
and for all repeated motifs]]. Effective logarithmic tails leave complete
finite remainders, which explicit odd signed sums close. This uses the
residual mechanism rather than assuming the known exclusions. It retains
the qualification on L328's published source and proves no unrestricted
rotation-only coverage.

Deterministic largest differencing also gives exact odd signed certificates
on four fixed counterwords: L1057's retained word; the L1058 block word
$(9,2),(18,18),(27,12)$; and the words $UV$ and $U^2V$ for
$U=(2301,1346)$ and $V=(3631,2124)$. Their respective support
sizes are 305, 53, 5931 and 8233. The research entry point reconstructs
the signs and checks $0<|N|<\Delta$ with no denominator assumption.
These are finite examples showing that the two earlier counterfamilies'
displayed members do not defeat the signed selector; no general success
or fixed-support guarantee for largest differencing follows.

## Scope of algebraic word surgery

[[theory/g0_cycles/L1059_s_local_cycle_transfer/_index|L1059 gives the
exact localization criterion for polynomial transfers]]. With
$S=\mathbb Z[1/6]$ and reduced $x=r/q$, one has
$S+Sx=q^{-1}S$ and $S[x]=\mathbb Z[1/(6q)]$. A new prime
in the target denominator prevents such a transfer. The named input
$(2,1),(2,1),(2,2)$ does admit a correction of its eliminated forcing
$-17$: the quotient substitution
$a'_0=3(a_0-1)/2$, $a'_2=6a_2-9$ realizes the literal word
$(4,2),(2,2)$, with the full conductor unchanged and one fewer block.
The same rule fails at $(2,1),(2,1),(1,3)$, where the target requires
the denominator prime 11 absent from the input.

These are statements about rational-word polynomial expressions. They
do not classify integer-only operations with additional divisibility,
branch conditions or different allowed divisions. A descent to the trivial
cycle also needs an argument excluding nontrivial lifts; the constant map
to 1 is never a contradiction on its own.

## A constructed cancellation beyond single block quotients

[[theory/g0_cycles/L1062_five_term_decorated_cycle_certificate/_index|L1062
constructs a five-term residual for a two-period decoration of a base
word]]. With its notation, the scaled values form a grid
$C+F_i+G_h$. Dividing the distinguished row by two is part of the
literal word construction. The five original coordinates

$$
R=z_{0,1}+z_{0,3}-z_{p-1,2}-z_{p-2,2}+z_{p-3,2}
$$

cancel the constant and first-order parts. What remains is the sum of
two positive second differences, with the explicit bound

$$
0<R<\frac32\frac{\rho(v)}{2^a}
       \left(1-\frac{3^{2t}}{2^{2a}}\right).
$$

For a mechanical base with
$0<a\log2-t\log3<1/t$, this upper bound is below one. The
construction is independent of the reduced denominator and works for
every $p\ge4$; the full word length and block count are unbounded.

[[theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/_index|The
near-critical L1052 family has minima growing faster than word length
and eventually has every block quotient above one]]. L1062 supplies
five-term certificates on that same regime. Thus neither a large minimum
nor an almost full conductor gcd is, by itself, an obstruction to a
bounded signed support. Counting possible sums does not prove absence
of a structured cancellation.

This changes the available operation, not the known status of those
words: L1052 already proves that they are nonintegral. The useful new
feature is an explicit small residual in the original coordinates, with
a bound that does not inspect the reduced denominator.

## Adaptive binary-carry cancellation and admissible descent

[[theory/g0_cycles/L1063_binary_carry_residual_or_descent/_index|L1063
handles every binary copy-end decoration of a contracting base]],
provided $c(1-u)\le1$, where $u=3^t/2^a$ and $c=\rho(v)/2^a$.
The decoration need not be a pulse train or have a separated grid.
For any cyclic binary sequence $b$, the scaled coordinates obey

$$
y_{j+1}=uy_j+c(1+b_j),\qquad y_j=2^{b_j}x_j.
$$

For nonconstant $b$, the periodic response lies strictly between
$c/(1-u)$ and $2c/(1-u)$, so every increment has magnitude below
$c$. At a local pattern $(s,s,1-s)$ the forcing cancels:

$$
R=y_{j+2}-2y_{j+1}+y_j
 =(u-1)(y_{j+1}-y_j),\qquad 0<|R|<c(1-u).
$$

In original coordinates its coefficients are $(1,-2,2)$ for `001`
and $(2,-4,1)$ for `110`. Their sum is odd. This selects a nonzero
full-conductor residual using three actual coordinates and coefficients
bounded by four, uniformly in the decoration's length and arrangement.

A cyclic binary sequence lacking both patterns is constant or alternating.
An integral decorated cycle then gives an integral cycle on the shorter
admissible base word. For alternation, orient $b_0=0,b_1=1$; the
base value is exactly $(x_0+2x_1)/3$. Its reduced denominator is prime
to 3, which justifies the integer division. This is an integer-only
descent with a literal target word. It does not assert that arbitrary
rational values descend to integers.

For a mechanical base, consecutive ordered rotation numerators differ
by a single $\{2,3\}$-unit. Full base-conductor divisibility forces
that conductor to be one after reducing any repeated base. The only
positive integral base is therefore the point 1. Its alternating lift
has a coordinate below one, so only the constant decoration of the
all-2 word survives. The sufficient near-critical condition
$0<a\log2-t\log3\le3/t$ ensures $c(1-u)<1$.

This also repairs a concrete perturbation of L1062. At $(t,a,p)=(41,65,4)$,
flip $b_0$ from 1 to 0. The old fixed five indices give a residual
between 10 and 11. The actual pattern $b_6b_7b_8=001$ instead gives
$x_6-2x_7+2x_8$ between $0.02$ and $0.03$. The full conductor is
unchanged and all original odd rotations still exceed one. L1063's
evidence reconstructs the literal modified word and both expressions.

## A coprime-cell carry test

A repeated-copy parsing has an arithmetic limitation: if there are $d$
copies, each of length $t$ and total exponent $a$, then $d$ divides
both $K$ and $A$. In a coprime cell it can have only one copy, whose
cyclic copy-end decoration is constant. Thus extending that parsing to
all words is not a uniform supplier by itself.

[[theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/_index|L1064
closes an elementary interior-carry family in every coprime cell]].
Take the mechanical base of length $K$, exponent $A$, and move one
exponent unit between adjacent letters, preserving positivity. With
$\alpha^K=2$, its normalized word polynomial is
$S+\alpha^j$ or $S-\alpha^j/2$, where
$S=1+\alpha+\cdots+\alpha^{K-1}$ and $(\alpha-1)S=1$.
Explicit multipliers give

$$
f_+=1-\alpha^j+\alpha^{j+1},\qquad
f_-=1-\alpha+\alpha^{K-j}.
$$

Admissibility bounds $j+1\le A-K$ in the first case and
$K-j\le A-K$ in the second. These position bounds make the norm
exponentially smaller than the conductor outside an effective finite
remainder. The first-positive-cell norm bound is $(5/2)^K$ for
$K\ge9$; L328's qualified logarithm estimate excludes $K\ge500$,
and exact full divisibility excludes all 89423 remaining interior carries.
The cyclic boundary carry collapses to a monomial. This is a complete
family exclusion with unbounded block count, not a finite-success claim.

[[theory/g0_cycles/L1065_intercept_run_cycle_exclusion/_index|L1065
extends this to one interval in the intercept permutation]]. Raise
$E_j=\lfloor jA/K\rfloor$ when $Aj\bmod K$ lies in
$[s,s+L)$, with $0<s<s+L\le K-1$. For
$p=K-s-L$, $q=K-s$, its normalized polynomial is
$1-\alpha^p+\alpha^q$. Under the necessary integer-cycle bound
$K<A<2K$, admissibility is exactly $1\le p<q\le A-K$.
The same norm estimate and qualified L328 tail leave 4,347,724 pairs
in 305 coprime cells, all excluded exactly. This allows an unbounded
number of raised prefixes, but only a three-term staircase difference.
It does not cover arbitrary temporal runs or higher staircase complexity.

The simple coprime word $(2,1,1,2,2)$ has $\Delta=13$ and
$\rho=373$, and is not a rotation of its mechanical base. Its sparse
certificate has norm 3. The arithmetic parsing limitation is therefore
met by a different operation on that first test.

The restrictions on the carry shape remain substantial. If two mechanical
prefixes are raised, the multiplier instead gives
$1+(\alpha-1)(\alpha^{j_1}+\alpha^{j_2})$; admissibility at the
end of a run of raised prefixes does not impose the one-carry position
bound on each prefix separately. A bound for each fixed number of
carries would still need a uniform reduction in that number to reach
L526. No such reduction is proved.

## Remaining selection and size input

An arbitrary word need not have the two-period decoration or the separated
grid. L1063 removes that grid requirement but still assumes repetitions
of one base, altered only at copy boundaries. It does not supply such a
decomposition for arbitrary words. A general descent also needs an
argument excluding nontrivial lifts from the trivial descended cycle;
the mechanical-base case supplies that argument explicitly.

The size hypotheses are essential for the particular residuals:
the base $(10,1,1,1,1,1,1,1,1,2)$ with $p=4$ gives a residual larger
than one in L1062, and decoration $(0,0,1)$ gives a local L1063 residual
above 16. Neither example refutes other certificates on those words.

A possible extension is to find approximate separated grids in the actual
cycle coordinates. If each of the five actual values differs from its
grid value by at most $\eta$, the residual changes by at most
$5\eta$. A grid residual satisfying $|R|+5\eta<1$ would therefore
give a valid certificate, with nonvanishing still supplied by parity.
The missing input for this alternative is a uniform way to select those
coordinates and bound their errors from the word. L1063 solves a different,
exact selection problem within its copy-end class.

Fixed-coordinate repairs must also handle the cyclic carry response. For
an arbitrary binary decoration $b$ of $d$ copies of a fixed contracting
base, the scaled recurrence remains
$y_{j+1}=uy_j+c(1+b_j)$. Flipping one bit at position $h$ changes a
linear form $\sum_j\alpha_j y_j$ by exactly

$$
\frac{c\,\delta b_h}{1-u^d}
\sum_j\alpha_j u^{(j-1-h)\bmod d}.
$$

This follows by summing the periodic response of that one forcing term.
When the bit flip avoids the selected coordinates, their scaling factors
stay fixed and the formula also controls the signed sum of original
coordinates. A small base margin does not automatically make this error
small: the cyclic exponents can cross their wrap points. A proof using
approximate grids must control this explicit response or choose different
coordinates after the change. The local L1063 rule supplies adaptive
selection for arbitrary binary changes at copy ends; it does not assume
that the fixed five coordinates remain small.

The weighted-pair failure in L1057 and the positive-mass failure in L1058
do not refute this signed construction. They also do not supply uniform
coverage for it. The open link is an arbitrary-word decomposition or an
operation that replaces the repeated-base hypothesis while retaining the
nonzero full-conductor residual and a uniform bound below one. Interior
changes make the normalized forcing vary; L1064 covers one elementary
interior carry in coprime cells. Arbitrarily many changed prefixes and
noncoprime whole-conductor coverage are not supplied by that theorem.
The local second-difference identity and the one-carry norm bound do not
alone provide a well-founded descent through arbitrary carry patterns.

## Variable forcing and the alternating comparison

[[theory/g0_cycles/L1061_bounded_forcing_carry_residual/_index|L1061
retains a quantitative repair for changing copy numerators]]. For

$$
y_{j+1}=uy_j+c(1+b_j)+\epsilon_j,\qquad
0\le\epsilon_j\le\eta,
$$

the 001/110 residual obeys
$|R|\le(1-u)(c+\eta)+\eta$, with its odd full-conductor
numerator unchanged. Zero or one positive interior prefix carry in each
mechanical copy gives $\eta<2/3$. For $t\ge5$ and
$0<a\log2-t\log3\le7/(10t)$, the bound is below $149/150$.
This controls arbitrarily many copies and allows their carry positions
to vary.

For constant decoration, integer closure forces all copy types equal.
For alternation, it forces the type constant on each parity, by forcing
widths below one in the two-step contraction. This reduces to a pair of
types. The reduction alone does not exclude that pair; it is not a
common-base instance of L1063 unless the types are equal.

The constant-decoration reduction also needs its noncoprime case.
Let $g=\gcd(a,t)>1$ and write the mechanical base as $u^g$,
where $u$ has coprime totals $(t_0,a_0)$. Under nontrivial integer
closure, $a<2t$. A positive prefix carry at a copy boundary would
subtract one from the first letter 1 of $u$, so every admissible carry
is inside exactly one copy. The $g$ boundary values then satisfy a
common contraction with multiplier $U=3^{t_0}/2^{a_0}<1$ and
forcing $c$, except for the changed copy with forcing $c+d$.
At its interior prefix $p$,

$$
d=\frac{3^{t_0-1-p}2^{\lfloor pa_0/t_0\rfloor}}{2^{a_0}}
<\frac13.
$$

Every cyclic boundary value lies in
$[c/(1-U),(c+d)/(1-U)]$. The recurrence therefore bounds each
adjacent difference by $d<1/3$. If these values are integers, all
are equal, contradicting the nonconstant forcing. This proves the
required noncoprime one-carry exclusion on the original orbit. The
unmodified base is covered by L1063 and the coprime changed base by
L1064. Together with L1066 below, this closes the specific near-critical
one-positive-carry-per-copy class of L1061, with L1064's source
qualification retained. It does not enlarge L1066's hypotheses or
remove the separate arbitrary-word gap.

[[theory/g0_cycles/L1066_alternating_binary_prefix_crossing/_index|L1066
excludes this remainder by an exact comparison of the two trajectories]].
In fact let each copy have any binary prefix increments $d_0(i),d_1(i)$,
zero at its endpoints, and retain the final decorations $+1,-1$.
For a positive base $v$ and the actual rotation values, put

$$
z_i=2^{d_0(i)}x_i-2^{1+d_1(i)}x_{t+i}.
$$

Then $z_0>0$, $z_t=-z_0$, and

$$
2^{v_i}z_{i+1}=3z_i+2^{d_0(i)}-2^{1+d_1(i)}.
$$

A zero would force equal odd rational states, hence identical halves,
contradicting their exponent totals $a+1$ and $a-1$. At a positive-to-negative
crossing the relative dyadic exponent is $h\in\{1,2\}$ and
$R=x_i-2^h x_{t+i}$ satisfies $0<3R<2^h-1$. Thus $R$ has
an odd full-conductor numerator and lies strictly between zero and one.
This closes the alternating case uniformly in the number and positions
of binary prefix changes, without a mechanical or near-critical premise.

The representation remains restrictive: both totals are even, so it
cannot cover coprime cells. The proved binary comparison does not supply
the missing arbitrary-word selection rule.

## Height-two unit exceptions and literal folding

For prefix heights in $\{0,1,2\}$, a positive-to-negative crossing
can have $h=3$, with $0<R<7/3$. The candidate $(R-1)/2$ is
strictly between $-1/2$ and $2/3$ and would be integral on an integer
orbit. It certifies nonintegrality unless $R=1$.
[[theory/g0_cycles/L1067_height_two_unit_fold_supplier/_index|L1067's
refutation]] identifies this exception exactly and tests a literal repair.
Writing $D=2^a-3^t$ and $M=2^a+3^t$, one has

$$
R=1\text{ at a crossing}\quad\Longleftrightarrow\quad M\mid\rho(w).
$$

Indeed $z_0=(2r_1-r_0)/M$, and one unit comparison propagates
integrality of every $z_i$: the recurrence makes each value dyadic,
whereas its denominator is odd. Conversely, integral comparisons
exclude every crossing except $h=3,R=1$. The unit branch therefore
cancels the plus factor from the numerator. It leaves divisibility by
$D$ undecided. This is a uniform dichotomy for the height-two class,
not an exclusion of that class.

An explicit $(t,a)=(9,15)$ unit word does admit a repair:
$x_9-2$ is the start of the literal word
$(1,2,1,1,3,2,1,1,3)$. Repeating that target twice retains the full
original conductor; removing its repetition then halves the period.
The transformation preserves integrality and the target's exact
positive odd-word realization.

The corresponding bounded affine supplier is false. L1067 gives a
primitive height-two word with $(t,a)=(23,37)$, all states greater
than 5 and sole crossing $R=1$, for which no
$\sigma2^kx_j+b$, $\sigma\in\{-1,1\}$, $0\le k\le3$,
$b\in\mathbb Z$, is the start of a word with length $t$ and total
$a$. The exact shorter-numerator bounds make the finite refutation
complete, without imposing an arbitrary translation cutoff.

The broken link is the construction of an admissible shorter word after
the plus factor cancels. Integral comparison coordinates do not give
that construction. This failure does not exclude larger coefficients,
other target totals or conditional integer-only divisions. No uniform
selection rule for those operations is proved; increasing a fixed scale
bound would be another finite ladder.

[[theory/g0_cycles/L1069_half_arc_conductor_split/_index|The exact
half-arc split]] reconstructs the remaining coordinates from a sum
sequence with variable forcing and twisted endpoint. It does not
produce a shorter periodic word. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/_index|shift-crossing
analysis]] also extends the small-discrepancy exclusion to cyclic
shifts of any order with integral average exponent, and records the
coprime and quadratic limits of that repair.
[[theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/_index|Normalizing
the half sum]] does produce a literal half-length cycle when the
absolute half discrepancy is constant and the averaging denominator
is coprime to the smaller conductor. Full integrality passes to that
target, and positivity excludes nontrivial lifts of 1. At changing
heights the same normalization is not a literal odd step; removing
its factors 2 and 3 also fails as a local map-preservation repair.
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|changing-height
argument]] constructs a padded excursion correction and explicit dyadic
quotient targets for the two larger rational witnesses. Affine coefficient
reconstruction is classified by reduced-denominator divisibility; choosing
a useful literal target from the full integer source remains open.
An integral sum coordinate alone cannot supply that target.

## Exact limits and the next minimal tests

The direct two-prefix extension of the one-carry norm bound is false.
In the lower mechanical word with $(K,A)=(41,65)$, raise prefixes
12 and 13, equivalently increase zero-based letter 11 by one and
decrease letter 13 by one. The literal word is admissible and every
rotation exceeds one. For $\alpha^{41}=2$, its fixed unit multiple is

$$
f=1-\alpha^{39}+\alpha^{40}-\alpha^{15}+\alpha^{16},
\qquad
|N(f)|=570974888453669833
 >\Delta=420491770248316829.
$$

This refutes strict norm smallness for this representative. It does not
refute a tail estimate plus finite exceptions, an additive representative
$f+(\alpha^A-3)g$, or an integer-only word operation. Applying the
single-prefix admissibility bound separately inside a run is invalid:
only the end of the run has that bound. Multiplication by another
algebraic integer cannot lower the odd norm.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/additive_norm_representatives/_index|An
explicit additive representative]] repairs this exact word: division by
$\alpha^3-1$, a unit modulo $\beta$, gives a literal original-order
$hP+\beta g$ identity of norm $81567841207667119<\Delta$.
The same analysis treats a reducible $(6,10)$ fixture and records the
failure of a specified temporal-run multiplier/divisor repair. The
estimate uniform in the number and arrangement of changed prefixes
remains open. A fixed-carry-count ladder alone does not prove L526.

Counting subset sums cannot simply prohibit exact vanishing. The word
$(1,1,1,2,2,2,1,1,1,5,1,1,2,2)$ has reduced denominator 79 and

$$
-x_0-x_3+x_4-x_6-x_7+x_9
 =\frac{-385-1487+1135-673-1049+2459}{79}=0.
$$

It even satisfies $79\sum_jx_j=12986<2^{14}$. The support has
even size. This exact failure leaves the odd-support supplier open;
it prevents replacing the missing nonzero residual by a claim that
all signed vanishing relations are impossible.

A literal repeated-base representation has $K=td$, $A=ad$, so its
copy count divides $\gcd(A,K)$. Coprime totals therefore force a
single copy. Three fixed bridge tests use the retained valuation list in
L1057's `evidence/assets/word.json`: the unchanged list, a fresh copy
with zero-based entries 195 and 264 swapped, and another fresh copy with
entries 155 and 147 swapped. The swaps are independent. Each has
$(A,K,m)=(485,306,110)$, positive conductor and every rotation above
one. A uniform representation must handle such coprime inputs without
assuming a nontrivial repeated base. Signed certificates on these words
would not by themselves imply the weighted-pair-or-positive-sum union.

All three of these fixtures in fact have the same small raw triple
$x_{159}-x_{187}+x_{167}\in(-1,0)$. The double swap
$(155,147),(149,145)$, applied to a fresh canonical word, does too.
Thus large fixed staircase norms, or a 305-term certificate returned
by largest differencing, do not imply that three-term certificates
are unavailable. However the triple swap adding $(185,135)$ defeats
every raw signed triple, even allowing repeated indices. Its minimum
mixed-sign absolute value is $x_{147}-x_{183}+x_{196}>20$.
Every coordinate exceeds one, so the same-sign cases fail as well.
The evidence exhausts the nearest third term for every pair, preserving
the full conductor rather than using a numerical tolerance.
The triple-swapped word nevertheless has
$0<x_{137}+x_{241}-x_{139}-2x_{94}<1/3$, an odd four-point
residual verified in the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/_index|shift-crossing
analysis]]. Thus the raw-triple failure is not a failure of all
bounded-support residuals.

The more structured selector
$(x_{p+L}-x_p)-(2x_{q+L}-x_q)$ also fails on all five fixtures,
over every cyclic length $1\le L<K$ and pairs of windows with the
same exponent sum. These failures are specific to the stated forms.
On the canonical word, the literal-offset expression
$x_{129}-8x_{182}-1$ supplies a nonzero certificate after its exact
factors $2^7 3^4$ are removed from the numerator.

For additive algebraic representatives, an energy heuristic is not a
pointwise obstruction. Relative norms also retain the conductor:
if $d\mid K$ and $\gamma=\alpha^d$ in a coprime cell, then

$$
N_{\mathbb Q(\alpha)/\mathbb Q(\gamma)}(\alpha^A-3)
=\pm(\gamma^A-3^d),\qquad
|N_{\mathbb Q(\gamma)/\mathbb Q}(\gamma^A-3^d)|=\Delta.
$$

The tower law preserves the final absolute norm of the chosen
representative; it does not reduce that norm. For arbitrary totals,
the finite free algebra in the [full sketch](_index.md) gives the whole
conductor without a field hypothesis. Its nonzero elements can have
zero determinant norm, so the field nonvanishing argument cannot be
transplanted. For example the word $(1,2,2,1,2,2)$ has
$\Delta=295$ and
$P=z^5+2z^4+8z^3+32z^2+64z+256$ in $z^6=2^{10}$,
with norm zero: $P$ factors as $(z^2+2z+8)(z^3+32)$, while
$z^6-2^{10}=(z^3-32)(z^3+32)$, explaining the zero determinant.
The elementary additive nonvanishing repair
$P+c(z-3)$ for some $0\le c\le K$ supplies no norm-size estimate.

The [research evidence](evidence/_index.md) reconstructs these exact
failure witnesses and fixture words. It establishes no new arbitrary-word
coverage or weighted-pair absence.
