---
name: research/models_computation/tao_power_rate
title: A power rate in the density frame
desc: Conditional power density through joint mixing; positive weighted phases and odd-core cancellation, with exact obstructions and open uniform estimates.
tags: []
sources: []
created: 2026-10-24T10:51:25Z
updated: 2026-12-26T05:14:24Z
---

# A power rate in the density frame

[[research/models_computation/_index|..]]

[[research/models_computation/tao_power_rate/arithmetic_limits|arithmetic_limits]]: An effective pairwise depth bound, a fixed-description count and exact staircase witnesses leave the growing common-frequency budget open.

[[research/models_computation/tao_power_rate/biased_affine_overlaps|biased_affine_overlaps]]: A report on a bounded high moment of the Hellinger affinity
over all odd slopes and translations modulo a power of two.
When the current slope is one, a run of equal letters affects
the next displacement through its length and odd count.

[[research/models_computation/tao_power_rate/component_minimum|component_minimum]]: The least member coprime to three determines the minimum odd count in each sufficiently high dyadic interval. A bound on arithmetic progressions measures how rarely a unit fails to save one odd step.

[[research/models_computation/tao_power_rate/conditional_entropy|conditional_entropy]]: Exact-size digit entropy gives a positive equivalent mixing interface; coherent posterior packets and tilted composition fibers isolate the remaining actual-law estimate.

[[research/models_computation/tao_power_rate/evidence/_index|evidence/]]: Exact binomial and cyclic identities, complex phase compositions and finite integer passage diagnostics; no asymptotic certificate.

[[research/models_computation/tao_power_rate/exact_cycle_denominators|exact_cycle_denominators]]: In the two-period family of L14497, exponentially many
classes attain the largest allowed reduced denominator.
After the forced factors are removed, one free block gives
the distribution of the remaining cancellation.

[[research/models_computation/tao_power_rate/first_missing_binary_extension|first_missing_binary_extension]]: A report on recognizing positive integers in a tree of
binary inputs. Two nearby depths at which the first
missing extensions pass a size test force all intervening
input digits to vanish, once the depths are large enough.

[[research/models_computation/tao_power_rate/fixed_height_fourier|fixed_height_fourier]]: Exact composition windows retain the mixing target; polynomially probable overlapping long triangles rule out a local exponential overlap charge.

[[research/models_computation/tao_power_rate/fixed_ternary_addresses|fixed_ternary_addresses]]: A report on the pointwise limits of Syracuse offset masses
for geometric gaps. Counting lists by their excess makes it
possible to sum the weights of first visits to minus one.

[[research/models_computation/tao_power_rate/late_integer_mergers|late_integer_mergers]]: A report on the last equal-count merger of a random parity word.
A short block determines the displacement at its start. A longer
block tests how long the pair can avoid a meeting. The same cost
also gives a deterministic restriction on two fixed starts.

[[research/models_computation/tao_power_rate/matching_word_numerators|matching_word_numerators]]: A report on weighted pairs of parity words of different
lengths and counts. A prescribed nonzero difference of
numerators after scaling has bounded total weight over all
lengths and count differences.

[[research/models_computation/tao_power_rate/meeting_time_densities|meeting_time_densities]]: Two midpoints share one endpoint. Counting their meetings with a bounded time difference recovers each cycle length's share of the positive integers.

[[research/models_computation/tao_power_rate/overlap_continuation|overlap_continuation]]: An exact central-fiber restart retains an exponentially growing quotient core; finite counts locate later white marks but leave uniform decay open.

[[research/models_computation/tao_power_rate/paired_delay|paired_delay]]: At each sufficiently large binary length, exponentially many pairs in each branch resist every smaller synchronized partner coprime to three for a linear number of steps beyond their length.

[[research/models_computation/tao_power_rate/phase_and_passage_tests|phase_and_passage_tests]]: Finite head-phase and integer-passage tests distinguish actual joint mixing from height-only countermodels and generic operator contraction.

[[research/models_computation/tao_power_rate/pitman_endpoints|pitman_endpoints]]: A report on how the full Pitman path of the odd count can
determine a shortcut endpoint even when it leaves the starting
integer ambiguous. The last different step has to take one
walk to a strict new minimum.

[[research/models_computation/tao_power_rate/quotient_core_bounds|quotient_core_bounds]]: An exact hypergeometric restart narrows the actual growing-core question; finite certificates and a gauge obstruction leave its uniform rate open.

[[research/models_computation/tao_power_rate/reached_energy|reached_energy]]: An exact loss identity, a necessary profile for failure of joint mixing, and finite actual-frequency tests of an open late-phase observation.

[[research/models_computation/tao_power_rate/recovery_from_large_divisors|recovery_from_large_divisors]]: A report on how many large divisors of successive odd sites
determine the first site when the numbers of halvings are
hidden. A merger gives the sharp obstruction below the
threshold. The bound at the threshold is ineffective.

[[research/models_computation/tao_power_rate/sharp_modular_lines|sharp_modular_lines]]: A report on sharp maximal bounds for lines with first direction
coordinate one. A separate list of slopes in each other coordinate
gives a weighted bound at prime powers and the exact constant for
cosets of the powers of three modulo powers of two.

[[research/models_computation/tao_power_rate/stationary_affine_families|stationary_affine_families]]: A report on the joint law of finitely many affine starts under
the shortcut map. The argument allows a biased bit when all
parities agree. It distinguishes identical lines from lines that
agree forever on one prescribed input.

[[research/models_computation/tao_power_rate/tree_and_pinning|tree_and_pinning]]: Exact permutation and pinning mechanisms retain their narrower scopes; the missing step is a uniform common-frequency lower tail or weighted description bound.

[[research/models_computation/tao_power_rate/two_syracuse_atoms|two_syracuse_atoms]]: A report on two ways to bound the first-visit tree at minus one.
Keeping the displacement of each word in the tree locates the second
largest atom, including its changes of address at small depths.

***

## Target and route

The target is $\overline d_{\log}\{N\text{ odd}:
\operatorname{Syr}_{\min}(N)>K\}\leq CK^{-\theta}$ for some
$\theta>0$. The estimate holds with $\theta=781/10000$ by
[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|L13708(a)(iii)]]
at tier 0, using L13632 and L13707(a) with ineffective onset.
Indeed, the shortcut and Syracuse minima agree on odd starts. Between
successive odd sites the values after the first step decrease to the
next odd site. The count $A(X)$ of these exceptional odd starts through
$X$ is thus at most $E_1(X,K)\ll XK^{-\theta}$. Partial summation gives
$$
 \sum_{\substack{x\le X,\ x\ {\rm odd}\\ \operatorname{Syr}_{\min}(x)>K}}
 \frac1x=\frac{A(X)}X+\int_1^X\frac{A(t)}{t^2}\,dt
 \ll (1+\log X)K^{-\theta}.
$$

A power bound alone does not prove convergence of every orbit.
The joint mixing route to such a bound remains open.

1. [[theory/models_computation/tao_power_rate/notation|Define the joint offset-size law and the stopped black-triangle exploration]].
2. Obtain a uniform estimate using one frequency at all encountered conductors. Alternatives are [[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|an entry-potential bound below 2n]], [[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/_index|exponential decay of the exact weighted white-point expectation]], [[theory/models_computation/tao_power_rate/L1162_uniform_odd_core_decay/_index|a twisted odd-core estimate with uniform core growth]], and [[theory/models_computation/tao_power_rate/L1168_reached_energy_observation/_index|a late phase observation on actual reached energy]]. **Gap:** none of these uniform inputs is proved.
3. The potential alternative uses [[theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_index|the predictable-process mixing bridge]]; the weighted alternative directly bounds the paired character majorant. Either gives exponential size-twisted Fourier decay (H); the [[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/_index|odd-core renewal bridge]] supplies a third conditional route. The original [[theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget/_index|sparse-crossing budget (SC)]] remains another sufficient open input.
4. Use [[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|the proved conditional density theorem]] to get a power rate. Its proof coarsens a finite predecessor sum before extending the scalar renewal sum.

The [[theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/_index|quadratic path theorem]]
gives another precise sufficient input in step 2: a uniform linear lower
bound on relative entropy plus unmarked phase occupation under the
original paired-height walk. It constructs an actual terminal-conditioned
path with sublinear values of both costs if (H) fails. The remaining
[[research/models_computation/tao_power_rate/reached_energy|entropy bound]]
is open. The [[research/models_computation/tao_power_rate/tree_and_pinning|tree and pinning comparison]]
explains how the local mechanisms meet that global gap.

All new proofs are author-recorded, without independent review. The relation
of (SC) or (H) to the strength of the density target is unknown; neither is
advertised as a strictly weaker keystone.

The [[research/models_computation/tao_power_rate/conditional_entropy|exact-size entropy route]]
gives a positive formulation equivalent to (H) at the level of existence
of an exponential rate. Generic posterior contraction is false even with
the actual exact-size posterior fixed. The remaining supplier concerns
the actual composition field above a necessary entropy threshold; its
uniform estimate remains open.

The [[research/models_computation/tao_power_rate/fixed_height_fourier|fixed-height Fourier route]]
replaces the entropy window by an equivalent Fourier interface for (H).
Its local exponential charge for overlapping triangles is false even on
the central fiber with typical slopes, by L1179. The full marked-white
lower tail remains open and requires a global argument.

## What moves the arithmetic link

[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_index|The fixed-crossing theorem]] gives the depth budget
$n\log3+o(n)$ for every fixed number of entries. Its Subspace-Theorem argument
controls every fixed collection with separated heights. Left maximality also
closes the full three-corner size budget when the top heights are not separated.
The probability argument then shows, for each fixed $R$,
$\Pr(W_n\leq n/200, R_n\leq R)\leq C_R e^{-c_Rn}$.

The obstruction is the quantifier order: the exceptional subspaces and
thresholds depend on $R$. Substituting $R(n)$, or splitting a chain into
bounded groups and paying $n\log3$ per group, does not close (SC).
The margin between $\log3$ and $\log4$ allows a weaker coefficient in (SC).
Uniform overshoot moments and predictable drift estimates make that weaker
coefficient sufficient. Thus the outstanding step is arithmetic uniformity,
not a logarithmic error from the size window.

## Exact recurrences and what their failures require

At a black entry in column $c$, the correct conductor is $N=n-2c+2$,
not necessarily that of the original maximal corner. Its remaining depth
is the valuation of the centered numerator. Deleting the columns through
that entry and translating its top to row zero gives
[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|an exact conductor-decreasing Bellman recurrence]]
for a relaxation of the stopped chains. It includes a fixed cost per
entry. A Chernoff estimate reduces the required initial rectangle to
absolute top height $4n$, although recursive states need not satisfy
$H\leq4N$.

The same argument supplies the desired depth budget in a genuine
non-cancellation sector. What it does not control is a growing number of
transitions with an unusually small signed numerator after cancellation.
[[theory/models_computation/tao_power_rate/L1155_two_crossing_resonance/_index|A genuine two-entry resonance]]
has depth at least $n\log_2 3+\log_2 n-O_\epsilon(1)$, even though both
original corners have column one. Thus bounded entry costs cannot give
the exact leading coefficient $\log_2 3$, and a corner-slope test does not
certify absence of cancellation. A fixed margin
$\log_2 3<\beta<2$ remains available.

[[theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction/_index|A stronger obstruction excludes finite valuation-profile potentials]].
Even arbitrary dependence on level and height, together with the valuations
of finitely many centered-residue lifts, a fixed multiple of the logarithmic
residue size, and finitely many low binary and ternary digits, forces an
initial coefficient at least four. Its proof switches between **separate**
frequencies with equal profiles. It is a method obstruction, not a chain
counterexample.

The probability alternative keeps $G_n(\xi)=\mathbb E2^{-W_n}$ at the
original frequency. [[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/_index|Its positive kernel]]
retains every Pascal probability and gives
$|\Phi_n(\xi,\tau)|\leq G_n(\xi)^{\epsilon^3/\log2}$.
An exact dynamic program encloses $G_n$ by dyadic fractions.
[[theory/models_computation/tao_power_rate/L1157_white_mark_kernel/finite_samples|The finite samples]]
distinguish this weighted objective from large relaxed-chain scores, without
establishing an asymptotic exponent. Fixed-length block norms tend to one,
so a contraction argument must track the conductor consumed by long black runs.

Geometry and all fixed-count budgets alone do not supply that argument.
[[theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel/_index|A separated-triangle countermodel]]
passes those budgets even after clipping. Each corner is individually
integer-realizable, and all realizing frequencies agree through conductor
$n^{9/10}$; nevertheless its white-point weight is at least
$\exp(-o(n))$. The next ternary digits are deliberately incompatible.
The exact missing input is therefore common-frequency compatibility at
the actual entry conductors, uniformly as the number of entries grows.

## Determined phases and the cost before a late trap

[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/_index|The determined-phase reduction]]
keeps only marked white points after the height reaches
`ceil(n log_2 3)+L`. At this global cutoff a binary block reads the color
exactly. A proposed local cutoff is false: at
`n=6,j=2,xi=347,L=8,A=11` the unreduced block is zero but the actual
phase `1/243` is white. A second exact example shows that a marked path
can leave a black triangle through its sloping edge while below its top.
The [[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/phase_reading|phase account]]
records the correct carry and both counterexamples.

The reduced expectation `D_n` has uniform exponential decay if and only
if the original positive majorant `G_n` does. The reading reformulation
therefore leaves the missing probability estimate. Keeping only columns
after `t` gives the exact reset

    R_(n,t)(xi)=E G_(n-2t)(xi 2^(-B_t)).

Its supremum is bounded below by `p_t max G_(n-2t)`, with
`p_t` comparable to `t^(-1/2)`, because a worst suffix can be aligned
on the central prefix atom. Dropping the prefix weight therefore gives
at most polynomial improvement of the worst suffix. A repair must retain
the white marks paid while reaching that suffix. The
[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/finite_samples|exact finite enclosures]]
retain late-lift examples for testing such an inequality; no uniform
exponent follows from their values.

The [[research/models_computation/tao_power_rate/arithmetic_limits|capacity and logarithm diagnoses]]
remain scoped: the capacity-only restart schedule sums to `2n` but
need not have a compatible frequency, and the proposed logarithm estimate
still depends on an uncontrolled vertical gap. Counting the available
binary input bits gives no randomness at a fixed frequency.

## Cancellation within a fixed height

The positive majorant discards phase cancellation before it averages.
An alternative keeps the complex height coefficients
`c_n(A;u)=E[e(-uX_n/3^n)1_(A_n=A)]`. A sufficient input is

    sum_A |c_n(A;u)|<=C u^kappa r^n,
    1/3<r<1,       0<=kappa<-log(r)/log(3),

uniformly over all positive odd cores `u` prime to three. It may be
weakened to the corresponding all-twist bound. The
[[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/_index|first-crossing theorem]]
then proves (H) with exponent

    min(-log r-kappa log 3,
        -log r-(log_2 3)log((1+r)/(2r)))>0.

It separates the geometric walk at the first height above the ordinary
frequency's power of two. Its exact size reset is `A_n=k+A'_ell`.
This derivation uses no numerical certificate from the unrefereed source
that motivated the decomposition. The fixed-rate choice
`r=log_2 3-1` is [[theory/models_computation/tao_power_rate/L1162_uniform_odd_core_decay/_index|an open claim]],
requiring both fast fixed-core decay and a core-growth exponent below
approximately `0.48808`. The
[[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_index|necessary joint-rate ceiling]]
forces that core exponent to be at least approximately `0.43803` and
every exponent in (H) to be at most I(log_2 3), approximately `0.05497947`.
This proves neither an upper estimate in the remaining core interval nor
attainment of the rate ceiling. Existence of some admissible pair `r,kappa`
is equivalent to (H); no strict weakening is claimed.

The exact doubling, column cancellation and inverse-dyadic tail identities
propagate an existing estimate to reciprocal dyadic cores but do not
start the needed estimate at odd cores.
[[theory/models_computation/tao_power_rate/L1163_column_cancellation_countermodel/_index|An explicit scalar countermodel]]
satisfies the column identities, complete geometric size envelopes and
superpolynomial row decay, while failing every exponential rate. Its
coefficients are not the actual Syracuse law. An unrestricted height-norm
example uses astronomically high inputs and does not refute a bound on
reachable heights. These two tests identify information a repair must use.

The [[theory/models_computation/tao_power_rate/L1164_height_transfer_countermodel/_index|exact height-transfer countermodel]]
also satisfies every split inequality, superpolynomial decay and linear
formal Fourier energy without an exponential bound. It omits the actual
head phase. The [[research/models_computation/tao_power_rate/phase_and_passage_tests|head-mass and phase tests]]
retain that phase and separate the weighted mass B_k from the remaining
coherence factor. No separate exponential coherence factor is needed
when B_k is already small; a uniform tradeoff remains open.

The [[theory/models_computation/tao_power_rate/L1168_reached_energy_observation/_index|reached-energy identity]]
gives W_j<=5(E_(j-1)-E_(j+1)), where W_j weights the actual quadratic
height mass by |1-g_j|^2. A positive late phase fraction, above an
exponential energy threshold, would imply (H). The
[[theory/models_computation/tao_power_rate/L1169_coherent_early_heads/_index|actual coherent early heads]]
exclude demanding such a conclusion before a split below (log_2 3)n/2.
If (H) fails, the reached-energy theorem gives a sequence of actual
vectors with subexponential terminal energy, almost constant adjacent
height values, and phase concentration near zero at heights 2j+o(n)
for almost all columns. Excluding this simultaneous actual profile is
open; the [[research/models_computation/tao_power_rate/reached_energy|finite tests]]
do not establish a uniform observation.

The [[theory/models_computation/tao_power_rate/L1166_multiplicative_character_bound/_index|multiplicative-character inequality]]
uses the head offset to randomize the tail frequency. Its exponential
consequence still requires atom and collision upper bounds. It does not
provide the additive coefficients controlled by fine oscillation.

## Collision energy has a different scale

[[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_index|The stationary law is absolutely continuous but not in L2]].
Its collision energy `T_n=3^n P(X=Xprime mod 3^n)` has increments
with strictly positive lower limit, so `T_n>=c n-C` for some `c>0`.
The absolute-continuity deduction consumes Tao's fine-scale theorem at
its recorded source standing; branch overlap gives the collision result.
No fitted increment is a premise. This prevents decay of the whole L2
fine-level energy. It does not refute exponential L1 oscillation or a
largest-coefficient bound, since there are exponentially many frequencies.

## Sharp cutoffs in the renewal step

[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|The conditional density theorem]]
smooths its renewal sum with a Gaussian, and some smoothing is
necessary. This section is an author-recorded deduction, without
independent review. Let $Z=a\log2-\log3$ be the size step of L1150,
with $\Pr(a=j)=2^{-j}$ for $j\geq1$, $\mu=2\log2-\log3$ and
$F(z)=\mathbb Ee^{-zZ}=3^z/(2^{1+z}-1)$, analytic for
$\operatorname{Re}z>-1$. Put $U(t)=\sum_{k\geq0}\Pr(S_k\leq t)$ and
$\Delta(t)=U(t)-t/\mu-C_0$ with $C_0=\mathbb EZ^2/(2\mu^2)$.

The value $S_k=A\log2-k\log3$, with $A$ the sum of the first $k$
steps $a$, determines the pair $(A,k)$, so the renewal measure is
purely atomic. Its atom at $k\mu$, where $A=2k$, has mass
$\binom{2k-1}{k-1}4^{-k}$, asymptotic to $(4\pi k)^{-1/2}$ by
Stirling. $\Delta$ jumps by that mass there, so $|\Delta(k\mu)|$ or the
left limit $|\Delta(k\mu-)|$ is at least half of it. Hence $\Delta(t)$
is not $o(t^{-1/2})$, and no sharp cutoff has an exponentially small
error. That part is elementary.

The windowed Landau-type criterion of the
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Lean
development that proves the Riemann hypothesis for Dirichlet
L-functions]], stated as `Deduction.landau_window` (statement read at
the cleanup commit its card names, not its proof, and nothing built
here; it lies outside the five theorems the corpus accepts from that
development, and no record covers it), adds both signs, conditionally
on that criterion. Chernoff gives
$U(t)\leq e^{\lambda t}/(1-F(\lambda))$ for $0<\lambda<1$, which
supplies the criterion's growth hypothesis. For
$0<\operatorname{Re}z<1$,

    int_0^inf Delta(u) e^(-zu) du
      = 1/(z(1-F(z))) - 1/(mu z^2) - C_0/z -
        int_(-inf)^0 U(u) e^(-zu) du.

The left side is analytic for $\operatorname{Re}z>0$ and the last term
for $\operatorname{Re}z<1$. The choice of $C_0$ removes the pole at
zero, so the transform of $g=\pm e^u\Delta(u)$ is meromorphic on
$\operatorname{Re}s>0$, with poles at $s=\rho+1$ for the nonzero roots
$\rho$ of $F=1$ in $-1<\operatorname{Re}\rho<0$. These poles are simple,
with nonzero residues: a double root would satisfy
$2\cdot2^\rho-3^\rho=1$ and $2\log2\cdot2^\rho=\log3\cdot3^\rho$, which
fix $2^\rho$ and $3^\rho$ as positive reals, force $\rho$ real by the
irrationality of $\log3/\log2$, and are then incompatible. None is
real, since convexity gives $F>1$ on $(-1,0)$.

If $\Delta\leq e^{-\epsilon t}$ held on $[T,(1+\delta)T]$ for
arbitrarily large $T$, with $0<\epsilon<1$ and $\delta>0$, then
$R(u)=e^{(1-\epsilon)u}$ would meet the window hypothesis at
$\theta=1-\epsilon$, and every root would have
$\operatorname{Re}\rho\leq-\epsilon$. The roots in L1150's proof have
real parts tending to zero, and those real parts are negative, because
$|F(z)|\leq F(\operatorname{Re}z)<1$ for $0<\operatorname{Re}z<1$ and,
by the irrationality of $\log3/\log2$, $F(it)=1$ only at $t=0$. The
same argument applies to $-\Delta$. So, given that criterion, every
window $[T,(1+\delta)T]$ with $T$ large contains points where
$\Delta>e^{-\epsilon t}$ and points where $\Delta<-e^{-\epsilon t}$.
Given that criterion, no one-sided exponentially small bound holds for
the sharp cutoff. This shows that some smoothing
is necessary, not that Gaussian smoothing in particular is.

## Failures and repairs

| Step | Exact failure | Repair or remaining input |
| --- | --- | --- |
| Triangle budget without height control | False: two vertical periodic translates already exceed $n\log3+O(1)$ | Restrict height to $O(n)$ outside an exponential probability exception. |
| Three-triangle budget with no error | False by the exact constant-excess family | Keep the $\eta n$ error; this family does not refute (SC). |
| Global zero-free strip for the size renewal transform | False: high-frequency roots approach the imaginary axis | Shift only a fixed low-frequency contour; Gaussian smoothing suppresses the rest. |
| Exponentially small error for the sharp-cutoff renewal function | False two-sided, since the renewal measure is atomic; false one-sided too, given the development's windowed Landau-type criterion, which the corpus has not accepted | Keep a smoothed test function, as L1150 does. |
| Gaussian cutoff at distance $L^{0.95}$ with variance $O(L)$ | Gives $e^{-\Theta(L^{0.9})}$, not a power of $e^L$ | Fixed linear interior margins give a power error and still cover bulk intervals. |
| Unlimited fine predecessor sum | Large-time offset and CRT bounds unproved | Keep finite times until residue coarsening; extend only the scalar renewal sum. |
| Untwisted Fourier decay substituted for joint decay | Does not justify the size-dependent test | Retain the size twist, or prove a direct integrated weighted estimate. |
| Fixed-dimensional Subspace Theorem used for growing chains | Uniform thresholds unproved | A dimension-uniform depth estimate or a probability-weighted replacement. |
| Exact coefficient $\log_2 3$ with bounded entry cost | False even for two actual entries by L1155 | Keep a positive linear margin below coefficient two. |
| Large difference of corner slopes excludes cancellation | False: L1155 has corner-column difference zero and strong cancellation | Compare the actual signed terms, including numerators and carry. |
| Fixed valuation-profile potential | False as a below-two supersolution by L1156 | Retain frequency information outside that profile, potentially at growing precision. |
| Fixed-length positive-kernel contraction | False: block norms tend to one by L1157 | Control the complete conductor-dependent product. |
| Geometry, fixed-count budgets and common conductor $n^{9/10}$ force exponential weight decay | False in L1158's explicit model | Use compatibility at all actual entry conductors; do not substitute separate corner frequencies. |
| L2 fine-level energy decays | False by L1159's collision increments | Retain an L1 or largest-coefficient estimate. |
| A local binary cutoff makes the color exact | False by L1160's carry example | A global cutoff repairs the identity; the probability estimate stays open. |
| A path below the top remains black | False by L1160's sloping-edge example | Keep actual colors in the stopped exploration. |
| An unweighted prefix improves every worst suffix exponentially | False by L1160's central atom | Charge prefix marks and suffix alignment jointly. |
| Column cancellation and size envelopes bootstrap exponential decay | False by L1163's scalar model | Use actual phases within depths and across child frequencies. |
| Uniform strict fixed-block contraction on all heights | False by L1163's high-height input | Restrict to reachable coefficient vectors with actual weights. |
| A linear height tilt after absolute values gives a gain | Jensen cancels the gain at the mean height | Retain cancellation or another property of actual inputs. |
| Compact linear-width height plateau obeys every split inequality | False at n=20, k=10, xi=2^60 | Use L1164's exact geometric-height model. |
| Height transport, superpolynomial decay and linear Fourier energy force exponential peaks | False by L1164 | Retain the actual coupled head phases. |
| Passage test functions generically avoid the difficult frequency lines | False even for growing m by L1165 | Estimate the pairing with the actual discrepancy or use an additional property of the bad basin. |
| Generic passage contraction on all fine signed inputs | False: almost disjoint rows remain at admissible scales | Restrict using an actual-law property; a coarse zero projection alone is insufficient. |
| A max-atom bound for V_N alone gives exponential multiplicative decay | Missing collision upper bound | Prove the atom bound together with T_N=O(N), or atom bounds for both V_N and X_N. |
| Every actual early head has exponential unweighted energy | False below split (log_2 3)n/2 by L1169 | Use a later split or retain an appropriate head/tail pairing. |
| Pairwise effective logarithms sum to a sparse budget | Cumulative core and transition heights uncontrolled | Bound their total cost or use actual phase energy. |
| A fixed-description interval count gives a global polynomial frequency count | Transition integers and the one-point remainder are not controlled | Count compatible integer descriptions or bound their actual coefficients. |
| Next entry depth alone is the exponent in the core recurrence | False for an actual retained two-entry chain | Use the full top rise, next depth plus white gap, as in L1173. |
| Every permutation average has a positive early-head charge | False for the actual family in L1172 | Charge the full word, retaining the later blocks. |
| Full height-fiber variance forces the same tree-orbit variance | False even in a two-letter example | Treat the distinct averaging operators separately. |
| Exact positive killing preserves polynomial exit rarity | False for general killed chains | Retain terminal survival factors and their entropy cost; actual Syracuse bounds remain open. |
| Full composition averaging gives a uniform local row deficit | False below block fraction log_2(3)/2 by L1171's coherent rows | Use one common frequency and actual reachability in the full product. |

The [[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/budget_limits|exact counterexample families]] and their executable
checks are retained. Floating-point collision counts, sampled Fourier maxima,
and fitted rates are not premises or certified asymptotic evidence.

## Next hard tests

The positive route asks whether a single primitive frequency can repeatedly
refill the remaining depth enough to approach `2n` on `o(n)` actual
entries. A compatible construction would refute the deterministic sparse
budget; L1158 is not one. The probability estimate must charge the prefix
weight and aligned suffix together. Its first test is L1160's exact
late-lift family: replacing the weighted prefix by a probability law
fails the central-atom test. Growing conductor precision falls outside
L1156's fixed-profile obstruction, but no cumulative bound is proved.

The cancellation route asks for a quantitative lower phase observation
on the actual vectors in L1168, or a proof that its subexponential-energy
failure profile is impossible. The first tests preserve one frequency:
full small-conductor censuses, compatible lifts, and late dyadic traps.
They leave the uniform estimate open. A further argument must price
transitions between nearly zero-phase regions using the actual recurrence,
while allowing L1169's coherent early heads. Replacing surviving energy
by the unconditional height law is unsupported when energy is already
exponentially small. This does not reuse the excluded finite-L2 stationary
density closure.

Direct size-weighted oscillation after Gaussian integration remains
possible only with additional structure. The
[[theory/models_computation/tao_power_rate/L1165_passage_operator_obstruction/_index|exact passage operator]]
defeats both generic spectral avoidance and generic fine-input contraction.
The still-open bilinear pairing must use the actual correlated input, or
a newly proved property of the particular bad basin.
None of these failures establishes a permanent logarithmic window loss
at every mixing rate or rules out every exponential L1 oscillation rate.

## Controls, integrality, and the stronger convergence route

For 3x-1 the joint offset changes to $-X_n$, so the Fourier and triangle laws
are unchanged after negating frequency. The density conclusion is compatible
with its bounded cycles. For 5x+1, $\log(4/5)<0$ defeats downward first
passage; the determined-phase cutoff also requires `log_2(base)<2`,
and the odd-core bridge has a negative cold-term exponent at base five; its geometric-word entropy also falls below the residue-space growth
needed for fine oscillation. That entropy comparison alone does not rule out
every positive decay exponent for the largest Fourier coefficient.
The separate conditioned-height argument in L1167 does exclude a positive
uniform exponent for the base-five joint twist family.

Positive integrality enters the valuation cylinders, inverse ancestor count,
last-step CRT lower bound, and harmonic sums. The arithmetic budgets use
integer residues. No density assertion is silently promoted to a statement
about a single orbit.

For a separate route from a power rate to full convergence, let $b$ be a
least nonconvergent start and choose an iterate $a\leq3b+1$ prime to three.
Predecessors of $a$ have minimum at least $b$; use the strict threshold
$K=b-1$ when applying the bad-set bound. A sufficiently strong, effective
polynomial lower bound for their density could then conflict with the upper
bound. For an odd such $a$, [[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795 at tier 0]]
gives a lower bound of order $1/a$ for the lower density.
For $a$ comparable to $b$ this is too small to contradict the upper
bound of order $(b-1)^{-781/10000}$.
