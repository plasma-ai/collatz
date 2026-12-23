---
name: theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses
desc: |
  Discard starts exiting by a quarter of the binary log of
  each height cutoff. One signed measure gives the constant
  term in the reciprocal masses of all remaining labels.
  Continuing the old exits gives vanishing total error
  under a condition on the two cutoffs. Concentration on
  one nonordinary label remains open.
tags: []
sources: []
id: L14192
statement: |
  On positive integers use T(2u)=u, T(2u+1)=3u+2. For an integer
  Y>=3 stop at the first hit of {1,2}, first exit above Y or first
  repeat, including time zero. Let F_Y(x) be *, the actual landing
  or the cycle minimum respectively. Let Pi_Y sum masses by label.
  Retain x<=Y staying through floor((log_2 Y)/4) steps in [1,Y].
  Sum 1/x by label on these starts and on those among them above
  Y/2 to give A_Y and H_Y respectively. Let rho=ln(4/3), v(x)
  be the state at the first global minimum of 2^(j/128) T^j x
  for j>=0 and pi its limiting law for uniform x through X as
  X tends to infinity. There is a fixed finite signed measure xi
  on the positive integers, given by (9) in the proof, such that
  for every fixed a>0 as Y tends to infinity H_Y differs from
  rho Pi_Y pi by O_a((ln Y)^(-a)) and A_Y differs from
  Pi_Y((ln Y) pi+xi) by o(1), in the sum of absolute masses.
  For integers B>=K>=3 let P sum old labels by fixing * and cycle
  minima and sending each landing z to F_B(z). Uniformly as K
  tends to infinity in the same norm, H_B-P H_K is
  O_a((ln K)^(-a)) and A_B-P A_K-ln(B/K) H_B/rho is o(1).
  For fixed 0<epsilon<1 and ln K>=(ln B)^epsilon the vector
  P(A_K+ln(B/K) H_K/rho) differs from A_B by o(1). Its maximum
  outside * differs by o(1) from the maximum unfiltered
  reciprocal mass outside * through B, with empty maximum zero.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L13897, L14115]
created: 2026-12-22T22:24:36Z
updated: 2026-12-22T22:29:17Z
---

# theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_proof|_proof]]: Cancel a residue bias on the surviving binary classes.
Keep the two exit dates in the reciprocal and logarithmic
balances. The limiting law of the tilted minimum then
identifies the common correction at all heights.

[[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/evidence/_index|evidence/]]: Check both layer identities by label at 18 height cutoffs,
using rational arithmetic and prime valuations for the
logarithmic weights.

***

**After early exits are removed, the same signed measure gives the
constant term at every height cutoff. It cancels when the labels
of the smaller box are continued into the larger one.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers. For an
integer $Y\ge3$ stop at the first visit to $\{1,2\}$, first site
above $Y$ or first repeat. The label $F_Y(x)$ is respectively
$*$, the actual landing above $Y$ or the least site of the cycle.
Include date zero, so $F_Y(x)=x$ for $x>Y$. Write
$\Pi_Y=(F_Y)_*$ for summation of masses by label.

For integers $B\ge K\ge3$ let $P$ sum the labels at $K$ by fixing
$*$ and the old cycle minima and sending each old landing $z$ to
$F_B(z)$. Thus $P\Pi_K=\Pi_B$. Write $\|\cdot\|_1$ for the sum
of absolute masses, $\Delta_z$ for unit mass at $z$, $\log$ for
$\log_2$ and $\ln$ for the natural logarithm. Put
$$
 \tau_Y(x)=\inf\{j\ge0:T^j x>Y\},\qquad \inf\varnothing=\infty,
 \qquad m_Y=\lfloor(\log Y)/4\rfloor,\qquad \rho=\ln(4/3).
$$
Using brackets for indicators, set
$$
 f_Y(x)=[\tau_Y(x)>m_Y]\Delta_{F_Y(x)},\qquad
 A_Y=\sum_{x\le Y}\frac{f_Y(x)}x,\qquad
 H_Y=\sum_{Y/2<x\le Y}\frac{f_Y(x)}x .
$$
Both sums retain the ordinary label.

For every fixed $a>0$, uniformly over $B\ge K$ as $K\to\infty$,
$$
 \begin{aligned}
 \|H_B-PH_K\|_1&\ll_a(\ln K)^{-a},\\
 \|A_B-PA_K-\rho^{-1}\ln(B/K)H_B\|_1&=o(1).
 \end{aligned}                                                   \tag{1}
$$
For fixed $0<\epsilon<1$, uniformly when $\ln K\ge(\ln B)^\epsilon$,
$$
 \left\|A_B-P\left(A_K+\frac{\ln(B/K)}{\rho}H_K\right)\right\|_1
                   =o(1).                                      \tag{2}
$$
Under this same restriction the maximum outside $*$ of the
transported vector in (2) differs by $o(1)$ from
$$
       \max_{z\ne *}\sum_{\substack{x\le B\\F_B(x)=z}}\frac1x ,
$$
with empty maximum zero. The sum in this maximum is unfiltered.

Let $v(x)$ be the site at the first global minimum of
$2^{j/128}T^j x$ over integers $j\ge0$, and $\pi$ its limiting
law for uniform starts through $X$ as $X\to\infty$. For one
fixed signed measure $\xi\in\ell^1$ on the positive integers,
given by [[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_proof|(9) in the proof]],
we have as $Y\to\infty$
$$
 \begin{aligned}
 \|H_Y-\rho\Pi_Y\pi\|_1&\ll_a(\ln Y)^{-a},\\
 \|A_Y-\Pi_Y((\ln Y)\pi+\xi)\|_1&=o(1).
 \end{aligned}                                                   \tag{3}
$$

## What it says

In (2) all starting weights are computed through $K$. Only the
old landings need further iteration. This works even for
$K=\lceil\exp((\ln B)^\epsilon)\rceil$. The norm bounds allow
a different choice of signs on all the final labels for every
pair of cutoffs. No bound on the number of old exits merging
into one new label is needed.

## What it does not give

The unrestricted formula (1) uses the larger box's top half.
Removing the filters in (2) can leave a positive error already
at $B=K^2$. Also, a fixed start missing one would force a
nonordinary label of mass comparable to $\ln B$ at every
large $B$. Such concentration is compatible with (3).

## Comparison

[[theory/models_computation/tao_power_rate/L13824_reciprocal_minima_at_a_cut/_index|L13824 (1)]]
restricts the starts for norms of order above one while keeping
the final partition.
[[theory/models_computation/tao_power_rate/L13825_entropy_of_cut_components/_index|L13825]]
gives a scalar entropy limit with a term from early exits.
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (1)]]
compares normalized reciprocal masses at a common shortcut date.
For a fixed finite target set,
[[theory/models_computation/tao_power_rate/L14183_first_entries_by_residue_class/_index|L14183]]
gives the limit at each hit label as the first-entry date grows.
For this map it splits that mass equally among classes of each
fixed modulus up to errors summable over the dates.

The size balance in
[[theory/models_computation/moving_scale_hubs/L5284_predecessor_size_flux/_index|L5284]]
keeps a root correction. The grouping in
[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_index|L5286]]
discards internal cycles. The
[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_proof|signed sums in L14039 (3) and (4)]]
use a fixed date's odd count or a full component. Here both the
survival test and the label partition change with the cutoff.
The common correction in (3) gives vanishing absolute error
after continuation, before any normalization.

## Standing

Proved, tier 0, recorded by Plasma AI. The statement and argument
come from working notes on reciprocal masses in finite boxes.
A separate Astra reader checked the draft argument, including
the progression estimates, the two exit layers and the common
signed correction. The author of this card derived the balances,
the fixed measure and the uniform comparison from the four
inputs below. Their stated estimates are taken at tier 0
without rederiving their proofs. No independent verification
record or formal proof is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
gives cancellation modulo three on each surviving progression.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a)]]
gives the probability law $\pi$, its support and convergence
for uniform starts.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
counts strict arrivals in a fixed odd binary class and identifies
their normalization with the head masses.
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]]
bounds late high sites through the first tilted minimum in
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_proof|equation (2) of its proof]].

## How to verify

In the [[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/_proof|proof]]
check the interval restriction in (4),
the order of the sums in (5), the layer terms in (7) and the two
successive limits in (8). From the repository root run

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/evidence/main.py
~~~

The [[theory/models_computation/tao_power_rate/L14192_transport_of_filtered_reciprocal_masses/evidence/_index|finite checks]]
test both balances in (7) separately at each sampled label.
The limits require the paper argument.

## Roadmap

The transport estimates and the maximum comparison are proved
on the stated inputs. Ruling out one nonordinary label of order
$\ln B$ after continuation remains open.
