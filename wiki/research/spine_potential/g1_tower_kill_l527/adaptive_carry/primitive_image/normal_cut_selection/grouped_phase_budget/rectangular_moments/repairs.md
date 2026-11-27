---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/repairs
desc: Exact limits of diagonal contact pricing, fixed-direction smoothing, finite-prefix promotion and unrestricted endpoint relaxation.
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/repairs

***

These failures qualify the [whole argument](_index.md). Each is restricted
to the displayed assertion. All finite comparisons are exact rational
calculations; decimal logarithms below are only a readable display.

## Correlated contacts

For the notation of L3213, the proposed bound

$$
\tau_c\le\sum_i\frac{(RY)_iG_*^{-1}(RY)_i^t}{S_{ii}} \tag{1}
$$

is false on the original sources of the two deterministic words. The
exact source-composed correction divided by the right side is greater
than one:

| Complete block | Ratio, approximately | Two largest innovation fractions | Largest squared contact correlation |
| --- | ---: | --- | ---: |
| Thue--Morse 40 to 80 | 61.325109 | contacts 78 and 79: 0.736197, 0.121132 | 0.999647904 |
| Shallow burst 120 to 170 | 26.206158 | contacts 169 and 168: 0.312524, 0.121847 | 0.995045633 |

The largest correlations occur respectively between contacts 79 and 67,
and 151 and 121. The evidence reconstructs $S,RY$, eliminates them
together, and verifies the positive innovation sum against the complete
Schur correction. This refutes constant one in (1), not every estimate
with a depth-dependent factor or a complete-group selection.

The loss persists at intermediate rectangular degree: the correction
exceeds its diagonal surrogate by factors approximately 7.508484 at
$(N,D)=(80,50)$ and 11.408338 at $(170,106)$. The exact repair is to
retain conditional residuals and conditional variances together.

Separated metric bounds can also obscure contraction. The exact block
comparisons using the original paid normal charts are:

| Block | $\log_2\sqrt{\tau}$ | Certified $C_2$ upper bound | Product of separate dyadic bounds | Actual $\log_2 C_1$ |
| --- | ---: | --- | --- | ---: |
| Thue--Morse 40 to 80 | -10.176982 | $2^{-10}$ | $2^{28}$ | -9.759751 |
| Shallow burst 120 to 170 | -29.028201 | $2^{-29}$ | $2^{-14}$ | -28.349967 |
| Thue--Morse 80 to 84 | 1.070206 | $2^2$ | $2^7$ | 0.545970 |
| Actual 27, 20 to 40 | -0.337580 | 1 | $2^8$ | 0.310345 |

The short expanding block excludes an unqualified contraction at every
normal-cut transition. The cofinal grouped estimate can select other cuts.

## Repairing only retained directions

L3214 gives exact full-contact polynomial smoothing. Positive box,
binomial and products-of-box filters reduce l1 cost, without changing the
primitive images or their source horizon. But every possible lift of an
image $(a,b)$ costs at least $|a|$. In a fixed image chart this gives
an exact operator floor. It can be computed on the old polygon vertices,
just like the full operator.

| Block | Best tested smoothing saving, bits | Upper bound on the saving of any lift with the same image chart, bits |
| --- | ---: | ---: |
| Thue--Morse 40 to 80 | 1.094925 | 1.097928 |
| Shallow burst 120 to 170 | 0.706094 | 0.763365 |
| Actual 27, 20 to 40 | 1.332924 | 1.938063 |

The separate one-extra-degree optimization enumerates every two-line
vertex of the rational lift fiber. The eight Thue--Morse directions at
cuts 40,80,120,190 save approximately 0.060567 to 1.639690 bits. The six
burst directions at cuts 120,170,326 save 0.403223 to 1.904224 bits.
The eight actual-27 directions at cuts 12,20,40,60 save 0.134612 to
1.601372 bits. All clearings, primitive contents, guards and source
valuations are checked. There is no proved accumulation law.

The same-image floor does not apply after selecting new primitive
directions. Optimizing the larger coefficient space and reselecting
directions explains the larger gains of the rectangular table. At
intermediate degree no silent columns exist in the tested cases, so
unsigned single-column corrections cannot account for these gains.

## Finite prefixes do not change the quantifiers

For old and new paired gains $G(n),G(m)$, complete transport satisfies

$$
C(n,m)\ge\frac{G(n)}{G(m)}\ge\frac{G(n)}{\Psi(m)},\qquad
\Psi(m)=\rho_m^++1+\sum_{j\le m}c_j(2/3)^j.       \tag{2}
$$

Here $\rho_m^+$ is the least positive realizer of the later full prefix.
At least one form in any independent pair has nonzero value there, and
the full coefficient evaluation bound proves $G(m)\le\Psi(m)$.
Transporting a pair of old cost at most $s$ gives a pair of new cost
at most $Cs$, proving the other inequality. Under an actual integer
word one may replace $\rho_m^+$ by $M$.

If a proposed supplier on this block is
$\log_2C\le B(n)-b\Phi+A\ell$, (2) implies the necessary payment

$$
b\Phi\le B(n)+A\ell+\log_2(\Psi(m)/G(n)).        \tag{3}
$$

This is a necessary inequality, not a reverse estimate. The required
supplier is cofinal and existential on each fixed actual integer H1
orbit. Extending an arbitrary finite word by a formal growing-depth tail
does not make that word an integer H1 orbit, or require the cofinal
selection to include a specified finite block. Eventual H1 thresholds
are not conditions on every extendible finite block.

An explicit check begins with the entire 149-letter orbit of 16063 to
its first visit to 1, then appends $1^{16}0\,1^{17}0\cdots$. It keeps
old $N=24,H=40$. The later cut 80 has horizon 139 and is within the
actual prefix; cuts 160,240,320 lie in the formal continuation. The
corresponding full operator logarithms are approximately 2.78671,
-71.68412, -98.74137, -118.56523; contained good disjoint phase
masses are 24,51,91,139. Only the first of these cuts carries the
original-integer interpretation. Early selected windows include depth
one. These finite data refute no eventual or cofinal supplier.

The distinction between a finite-prefix charge and a charge seeing the
least realizer is not a dichotomy: $B(P)=(\rho_H^+(P))^2\le2^{2H}$
is an everywhere finite prefix function, including on the orbit of 1.
Its finiteness is not an exclusion theorem. Finiteness of a charge defined
as a supremum over future costs could contain the hard step; this does
not apply automatically to every explicit old-chart charge.

Least positive residues tend to infinity exactly when the consistent
2-adic source is not a positive integer: they are nondecreasing, and a
bounded sequence eventually stabilizes. This says nothing comparable
about arbitrary growth of $\Psi$. For the actual cycle $M=1$, the
word is $(10)^\infty$, $c_j=2^{j-1}$ for $j\ge1$, and the real
carry partial sums diverge. That cycle fails H1; it diagnoses the missing
hypothesis in an inference from carry growth alone.

Uniform saturation $G\asymp M$ after $H\gtrsim2\log_2M$ is not a
consequence of a ceiling and transport. On the same frontier, the norm
$h(a,b)=R|a|+|b|$ has paired gain at most $Q/R$, with arbitrarily
large $R$, even if $Q>M^2$. This is a countermodel to that inference,
not a carry-word counterexample. L3215 proves a scoped saturation result
for the fully relaxed endpoint norm by a separate explicit construction.

A finite scan cannot rule out all bounded or sublinear old-prefix charges.
Likewise an excursion estimate restricted to real carry at most $M+1$
does not close L527: a subpolynomial nondecreasing carry can exceed that
threshold permanently. The complete-source estimate remains open without
either inference.

## Maximum relaxation and remaining repair

L3215 determines exactly what happens at $D=N-1$: the norm collapses
to its two endpoint carry sums and its guarded gain saturates the known
positive-integer ceiling. The exact two-term construction gives ceiling
30.725188874 at $M=27,N=40,H=67$, with relative deficit approximately
$1.87382\cdot10^{-18}$, and ceiling 16796.697186 at
$M=16063,N=80,H=139$, with relative deficit approximately
$2.24530\cdot10^{-37}$. All comparisons use exact rationals.

This endpoint limit does not bound every intermediate-degree construction.
The concrete repair retains signed contacts at $D=\lfloor5N/8\rfloor$
and seeks a complete source-weighted conditional-innovation estimate.
That input is unknown here. No estimate follows from rank, independent
contact pricing or finite shortest-vector samples.
