---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/failures
desc: "Exact failures of parity, boundary complementation, crossing, ordinary order, centered rounding and quadratic-character repairs."
tags: []
sources: []
created: 2026-10-27T10:00:13Z
updated: 2026-10-27T13:11:42Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/failures

***

These failures constrain the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/_index|unit weighted-count sketch]].
None supplies a counterexample to its full ordinary literal-unit
source implication. Each broader input below is distinguished from
that still-open input.

## Two-lap parity and primitive periods

For legal normalized half paths $p:x\to y$ and $p':y\to x$,
their concatenated word has

$$
2^x\rho(w)=3^tN(p)+2^aN(p').
$$

This follows by splitting the ordinary numerator sum at $t$ and
telescoping the path heights. Since $D$ and $M$ are coprime and both
odd, ordinary forcing-$d$ closure is equivalent to

$$
D\mid d(N(p)+N(p')),\qquad M\mid d(N(p)-N(p')).
$$

On boundary paths, $\kappa(p)_i=H_i-p_i$ satisfies
$N(p)+N(\kappa p)=F$. Restrict to paths for which both $p$ and
$\kappa p$ are legal. When $D\mid dF$, half-swap and
$(p,p')\mapsto(\kappa p',\kappa p)$ are commuting involutions on
the full-pair domain. The swap fixes doubled periodic targets; the
second fixes the twisted pairs $(p,\kappa p)$. Their product is free
if some height is positive. Their parity relations do not require a
target fixed point: all full terms may be twisted pairs.

The complete $(t,a,d)=(3,5,59)$ cell has 36 rooted full words and no
ordinary half word. Thirty rootings have nonconstant height. At
positive initial height their $(|\Sigma_{00}|,|\Sigma_{0H}|)$ values
are $(0,1)$ at fourteen rootings and $(0,2)$ at eight; the remaining
eight rootings have initial height zero. The $(4,7,11)$ cell has eight
full words, all nonconstant, and no half word: six rootings have
$(0,1)$ and two have initial height zero. In every one of these
nonconstant strips the entire changed-forcing full-pair domain is the
second involution's fixed set, with no swap fixed term. The same
strip's unit full-pair domain is empty. The evidence checks both
involutions, their fixed terms and these complete counts. Empty unit
domains do not evaluate a hypothetical unit-source identity.

**False primitive shortcut.** A twisted word need not be primitive
merely because it is not $t$-periodic. At forcing 11, the primitive
word $(1,1,2,2,1,1,3,3)$ repeated three times gives a length-24,
total-42 twisted ordinary word with nonconstant height and unequal
twelve-letter halves. Its primitive period is eight. Generally an
imprimitive nonconstant twisted word can have odd repetition
multiplicity dividing $\gcd(t,a)$; an even multiplicity would make
it $t$-periodic and force zero discrepancy. Conversely, filtering the
full-pair domain for primitive full words deletes every doubled target
fixed point. Thus neither the unrestricted nor the primitive-only
parity count gives the missing implication without new arithmetic.

**False minimum-root shortcut.** At forcing 59 the minimum-rooted
word $(1,1,2,2,2,2)$ has values
$(221,361,571,443,347,275)$, normalized $\alpha=(2,1,2)$,
$H=(1,0,1)$ and $F=75$. Its two twisted boundary pairs starting at
zero have numerators $(29,46)$ and $(37,38)$. Both are positively
oriented, so minimum-rooting does not force a unique contribution or
an odd count. These cycles already have globally least nontrivial
primitive period in the forcing-59 map. Nor does a minimum force
the sign of the normalized difference: the forcing-499 word
$(1,1,1,2,1,2,3,1,2,2)$ starts at its minimum 8797 but has
$U_0=17>0$. Rooting at a minimum and choosing globally least
primitive period are separate operations; neither supplies these
missing parity assertions.

The affine residue image is also exact: a half path acts as
$R\mapsto\epsilon R+2^{-a}N(p)$ modulo $DM$, with
$\epsilon=1\pmod D$ and $\epsilon=-1\pmod M$. This identifies
translations modulo $D$ and reflections modulo $M$. It is a Chinese
remainder decomposition, not statistical independence of legal path
labels. No probability or conditioning argument follows from it.
In particular a numerator-density heuristic cannot determine the
strength of the source-to-target implication or justify conditioning
on a hypothetical ordinary unit source.

## Interior targets break pointwise complementation

The boundary identity is strict in the interior:

$$
2^q+2^{H-q}<1+2^H\qquad(0<q<H).
$$

More generally, $2^q+2^{q'}=1+2^H$ for integer $q,q'\in[0,H]$
forces the two boundary values when $H>0$: the odd right side requires
one exponent zero, and the other must be $H$. Thus an interior target
does not have a literal complementary forcing in general.

Rotate the forcing-47 word
$(1,1,1,1,2,1,2,1,3,2,1,2,5,1,1,3)$ by four places. It gives

$$
\alpha=(2,1,2,1,3,2,1,2),\qquad
H=(0,3,3,2,4,2,1,1),\quad D=9823.
$$

There are 312 legal periodic strip paths and seven ordinary targets.
For $q=(0,0,1,0,1,0,0,0)$ the target value is 143, but the proposed
complementary forcing is $(1,8,7,4,15,4,2,2)$, containing non-powers
of two. All seven targets fail literal pointwise complementation.
This is consistent with the broader boundary-sufficiency refutation
[[theory/g0_cycles/L2129_boundary_height_sufficiency/_index|L2129]].

The signed interior identity
[[theory/g0_cycles/L2832_interior_signed_cut_identity/_index|L2832]]
repairs the representation, but not its nonzero evaluation. Its exact
strip counts are:

| Forcing and cell | Clearing factor $K$ | Legal periodic paths | Ordinary targets |
| --- | ---: | ---: | ---: |
| $59$, $(3,5)$ | 3 | 7 | 0 |
| $11$, $(4,7)$ | 1 | 4 | 0 |
| $24917$, $(10,16)$ | 7 | 50 | 0 |
| $47$, $(8,14)$, displayed cut | 105 | 312 | 7 |
| $1753$, $(6,10)$ | 15 | 79 | 0 |

At the forcing-47 target just displayed, the baseline is 439 and
the cut sum is $-2907608$, giving
$47\cdot29887=9823\cdot439-2907608$.
At forcing 1753, $\gcd(K,D)=5$. Reducing the cleared weight modulo
$D$ instead of $KD$ falsely accepts four paths. For the first,
$q=(1,2,0,0,0,1)$, $N(q)=4366=59\cdot74$ is not divisible by
295, although $KN(q)$ is. Its exact baseline and cut sum are
$142210/3$ and $-18991156/3$.

**Open input.** These exact weights still need an argument that some
legal periodic target survives for a full ordinary unit source. The
factor-clearing identity cannot supply that argument by itself.

## One switch, multiple switches and numerator inversion

Follow the source path $\ell$ up to a cut $j$ and $r$ thereafter,
with a legal periodic seam. The boundary case of L2832 gives

$$
dN(q)=DP_0+C_jU_j.
$$

Since $\gcd(C_j,D)=1$, its target is ordinary precisely when
$D\mid U_j$. Sharing a height at the cut makes the splice legal;
it does not supply this divisibility. Switching tails preserves the
sum of the two numerators modulo $D$, while preserving full $M$
closure would additionally require $M\mid d\Delta$, where
$\Delta$ is the change in one half numerator.

There is even a conditional obstruction to this single-cut repair.
Every unit source value of length $2t$, total $2a$ is at most

$$
X_{\max}=
\frac{3^{2t-1}+2^{2a-2t+1}(3^{2t-1}-2^{2t-1})}{DM}.
$$

Indeed each prefix exponent of length $j\ge1$ is at most
$2a-2t+j$, because all remaining letters are positive; summing this
bound in the rotated numerator gives the formula. At a zero-height
cut of a primitive source, $U_j$ is a nonzero difference of two
source values. If $X_{\max}<D$, then $0<|U_j|<D$, so this cut
cannot produce a target. The bounds at $(4,7)$ and $(6,10)$ are
$265739/9823<47$ and $17965567/103427<295$ respectively.

Several boundary switches give

$$
dN(q)=DP_0+\sum_{j=1}^t(\epsilon_j-\epsilon_{j-1})C_jU_j,
\qquad \epsilon_i\in\{0,1\},\quad\epsilon_0=0,\quad\epsilon_t=1.
$$

The nonzero coefficients alternate in sign and their sum is one;
legality further restricts the switches. Arbitrary integer linear
combinations or a gcd calculation do not provide such coefficients.
Interior interpolation enlarges the allowed coefficient set exactly
as L2832 states; no nonzero theorem for that enlargement is proved.

There is an exact inverse of the legal numerator label. Given $Z_0=N$,
set $q_i=\nu_2(Z_i)$ and, before the last position,

$$
Z_{i+1}=\frac{Z_i-3^{t-1-i}2^{q_i}}{2^{\alpha_i}}.
$$

Require positive integer residuals, $0\le q_i\le H_i$, the final
residual $Z_{t-1}=2^{q_{t-1}}$, and all positive target letters
including the periodic seam. This reconstructs a legal target
uniquely: the valuations $A_i+q_i$ of its numerator terms strictly
increase because the letters are positive, so at each step the first
term has the unique least valuation. Conversely every accepted
decoding telescopes to the claimed numerator.
For ordinary $S=F/D$, every target satisfies $0<N<F$, so all unit
targets can be checked by decoding $DR$ for $1\le R<S$. This is a
finite exact membership test, not a theorem that some candidate
decodes. It leaves the same existence gap.

**False uniform size shortcut.** The ordinary-sum profile
$\alpha=(4,3,1,1,1,1)$, $H=(3,2,0,3,3,3)$ has
$D=1319$, $M=2777$ and $F=59355=45D$. Its 105 legal periodic
paths contain no target. The legal twisted boundary differences are
exactly $g\in\{-36235,-28459,28459,36235\}$, all with
$|g|>M$. Thus a bound $|g|<M$ cannot be inferred from ordinary sum
and an empty target strip. This profile does not satisfy the full
ordinary unit-source condition. Exact residue decoding is available,
but the missing full-source exclusion is still arithmetic rather
than this absolute-value estimate.

## Ordinary order and centered rounding

For a periodic ordinary sum $S_i$, a normalized unit state $R$ has
the partial transition

$$
q=\nu_2(R),\qquad R'=(3R+2^q)/2^{\alpha_i},
$$

restricted to ordinary integers in $(0,S_i)$, allowed heights and
positive letters. A full source gives a two-cycle of the $t$-step
return $\Phi$, whereas a fixed point gives a target. If $\Phi$ were
nondecreasing it could have no source two-cycle.

**False broad order input.** The explicit profile in
`evidence/assets/witnesses.json` with $t=29,a=46,S_0=27327$ has
$\Phi(2741)=2876$ and $\Phi(2742)=2734$. Both are literal ordinary
unit paths. The signs of $\Phi(R)-R$ change from $135$ to $-8$
across adjacent allowed integers, so discrete interpolation does not
produce a fixed point.

**False disjointness repair.** The other retained profile has
$S_0=12891$, $\Phi(10958)=10784$ and $\Phi(11019)=10772$,
with all 58 initial odd values distinct. These paths do not have
complementary normalized sum. Equal exponent totals alone also fail:
ordinary six-step unit paths with total ten send 2037 to 1457 and
2039 to 1453. None of these examples is a full ordinary unit source.
The complementary sum requirement in L2831 lies outside these
counterexamples and is the tested repair.

**False centered-rounding input.** Setting $R_i=(S_i+z_i)/2$, with
$z_i=0$ at even $S_i$ and $z_i=\pm1$ at odd $S_i$, would require

$$
\frac{1+2^{H_i}+2^{\alpha_i}z_{i+1}-3z_i}{2}=2^{q_i}.
$$

At $\alpha=(1,1,3,2)$, $H=(1,1,1,0)$ and $S=(5,9,15,6)$,
the last state is forced to be 3, whose next normalized value is
$(3\cdot3+1)/4=5/2$. No rounding choice repairs that edge. This
refutes a construction from ordinary $S$ alone, not the same-source
unit implication or a construction with more general carries.

The graph obstruction
[[theory/g0_cycles/L2133_normalized_source_flow_obstruction/_index|L2133]]
also remains: the source's normalized half-flow has weights
$(1/2,1/2)$, and an integral loop must lie in another component.
Arithmetic counts can range over other values; the flow alone cannot
round them into existence.

## Quadratic characters and the retained repair

For coprime adjacent ordinary values, reducing $2^e y=3x+d$ gives

$$
\left(\frac yx\right)=\left(\frac dx\right)\left(\frac2x\right)^e,
\qquad
\left(\frac xy\right)=\left(\frac{-3}y\right)\left(\frac dy\right).
$$

At unit forcing the forcing symbols are one. Replacing literal one
by these character conditions is false even with least primitive
period: [[theory/g0_cycles/L2833_least_cycle_jacobi_selector/_index|L2833]]
gives a globally least nontrivial forcing-1753 cycle with every
forcing symbol one and no ordinary half target. The tested character
selector is therefore closed; this does not rule out untested higher
characters or other arithmetic invariants.

The credible continuation is the exact itinerary residue and integer
endpoint-sum defect of L2830. Coarse boundary parity is insufficient:
for $w=(4,1,1,1,2,1)$, $S=27$, $r=37\pmod {128}$, the reversal
interval is $(343/27,27/2)$. Initial boundary parity admits 13, but
13 has first unit exponent three instead of the required four.
The full residue rejects it. The joint recurrence in L2836 retains the
endpoint defect and bounds the unit reversal count by one. Its remaining
task is to exclude that last residue on the exactly sum-closed face.

## Prefix additions, defect cones and cyclic carries

[[theory/g0_cycles/L2837_both_half_noaddition_reversal_exclusion/_index|No additions in the two selected halves]]
does not exclude reversal uniformly in positive forcing. The exact
forcing-7 pair has 34 distinct initial odd values, a primitive
nonconstant-height word, canonical starts, sum closure and differences
$-55,47$. It is not a full source. The same word has integral periodic
unit sum but no unit reversal; no-addition failed to control the terminal
residue under multiplication by the forcing.

[[theory/g0_cycles/L2838_canonical_unit_defect_wedge/_index|The canonical unit wedge]]
also fails: 58 distinct initial values give defect $-66$ and differences
$23,-121$. Its periodic sum is nonintegral. L2836's exact identity
$dF=DS_0-2^a\varepsilon$ and lift congruence show that this witness
cannot be moved to $\varepsilon=0$ by ordinary positive lifts. Thus
exact sum closure is a substantive repair; a sign neighborhood is not.
Even on sum-closed unit pairs, neither internal defect has a fixed sign.

The stronger all-cyclic-cut no-addition condition is characterized by
[[theory/g0_cycles/L2839_cyclic_noaddition_characterization/_index|L2839]]:
below mean exponent two it selects $d=1$, or $d=7$ with no letter two.
Its reversal-exclusion implication remains open. Any function solely of
the addition array is constant within a unit cell, so the sum of additions
has no nonzero unit-source contribution. This narrow weight limitation
does not exclude weights on prefix digits or cyclic residues.

The linear cyclic-carry weight of
[[theory/g0_cycles/L2840_cyclic_residue_phase_identity/_index|L2840]]
is $-D\lambda$, where full source integrality is $M\mid\lambda$.
It supplies a conductor test without a target or a proved nonzero
source term. No-addition does not force these different carries to have
one sign: an ordinary-unit-sum word has carries from $-2$ to $4$ but
nonordinary full source. A cone that uses full source integrality is
not refuted by that example.

Finally,
[[theory/g0_cycles/L2841_variable_sum_half_reversal_exclusion/_index|the scalar variable-forcing induction]]
fails on a positive integer six-cycle with forcing $1+2^H$ and
differences $7,-7$. The original unit difference is nonordinary, so a
repair would have to retain that coordinate. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|joint-defect continuation]]
keeps every witness, first test and the exact open phase input.

There is no general homogeneous-count barrier: a conditional identity
$N_{\rm source}=2N_{\rm target}$ would suffice from source existence,
even though the empty configuration also satisfies it. The failure of
half-swap parity is specific to its surviving paired source terms. No
such stronger identity has been constructed here.
