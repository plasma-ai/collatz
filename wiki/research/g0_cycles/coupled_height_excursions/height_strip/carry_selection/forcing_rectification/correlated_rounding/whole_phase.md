---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/whole_phase
desc: "Exact source means, full cyclic projections and correlated threshold sweeps, with complete native failures and a repaired witness."
tags: []
sources: []
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:38:31Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/whole_phase

***

## Source and acceptance

Use one primitive ordinary positive $3x+d$ source of length $2t$, with
positive odd $d$, odd $t$, total exponent $2a$, $a<2t$, and nonconstant
absolute half-height. This is a calibration domain; the supplier requires
$d=1$. Put $h_i=\sum_{j<t}e_{i+j}-a$, $\ell_i=\max(-h_i,0)$,
$r_i=\max(h_i,0)$, $P_i=2^{\ell_i}x_i$, $Q_i=2^{r_i}x_{i+t}$,
$S=P+Q$, $U=P-Q$ and $V_i=(-1)^iU_i$.
[[theory/g0_cycles/L2100_coupled_height_decomposition/_index|The coupled decomposition]]
gives $P_{i+t}=Q_i$, $S_{i+t}=S_i$, $U_{i+t}=-U_i$ and periodic $V$.
The positive word $\alpha_i=e_i+\ell_i-\ell_{i+1}$ has total $a$.

Set $A_j=\sum_{i<j}\alpha_i$, $c_j=3^{t-1-j}2^{A_j}$,
$N(q)=\sum_jc_j2^{q_j}$, $D=2^a-3^t$ and $M=2^a+3^t$.
The two ordinary source equations are

$$
DS_0=d(N(\ell)+N(r)),\qquad MU_0=d(N(r)-N(\ell)).
$$

A legal canonical vector has $\min q=0$ and
$v_i=\alpha_i+q_{i+1}-q_i\ge1$, hence $\max q\le a-t$.
The cyclic root of $2^{\alpha_i}R_{i+1}=3R_i+d2^{q_i}$ has
$R_0=dN(q)/D$. It is accepted only when ordinary, positive and literal
at every edge. Its integer box $1\le R_i\le C_i$ is the
[[theory/g0_cycles/L7914_complete_canonical_target_envelope/_index|complete canonical envelope]],
obtained from the $t$ extreme words with one exponent $a-t+1$ and the
others $1$.

For an accepted row put $E_i=R_{i\bmod t}-P_i$, $0\le i\le t$.
The evidence checks

$$
E_t-E_0=U_0,\qquad
DE_0=d\sum_{i<t}c_i(2^{q_i}-2^{\ell_i})-2^aU_0.
$$

It also checks all finite binary columns and the upper zero carry. Native
integrality is $D\mid dN(q)$; unit integrality is $D\mid N(q)$.

## Baseline graph

The four initial means are harmonic $2PQ/S$, geometric $\sqrt{PQ}$,
arithmetic $S/2$ and quadratic $\sqrt{(P^2+Q^2)/2}$, phase by phase.
The four rounding offsets are $0$, $1/2$ and
$\theta_i^\pm=(S_i\pm V_i)/(2S_i)$. For each mean and offset round
every phase together by $\lfloor z_i+\theta_i\rfloor$, using exact
square comparisons for radicals, then clamp to $[1,C_i]$.

For a positive integer seed $B$ let $b_i=\nu_2(B_i)$ and
$\beta_i=\alpha_i-1$. Write $\operatorname{dist}(i,j)$ for the sum of
$\beta$ along the forward cyclic arc. The two legalizations are

$$
q^+_j=\max_i(b_i-\operatorname{dist}(i,j)),\qquad
q^-_i=\min_j(b_j+\operatorname{dist}(i,j)).
$$

Subtract the minimum in each. These are the least legal majorant and greatest
legal minorant before normalization, as shown in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/component_repairs|height-envelope argument]].
Insert both distinct canonical states. At each new state solve the entire
cyclic root. An accepted target is absorbing. Otherwise apply the same four
roundings to that root, clamp, legalize and continue. There are at most
$\binom{a-1}{t-1}$ states. A queue limit is not exhaustion.

There is a separately tested divisor-constrained variant. Let
$g=\gcd(d,D)$ and $k=d/g$. Every ordinary target coordinate is divisible
by $k$. Round the mean or root divided by $k$, clamp to
$[1,\lfloor C_i/k\rfloor]$, and multiply by $k$ before legalization.
This necessary final divisibility is not a necessary restriction on all
intermediate seeds: at $d=4371895$ this variant closes at $2970$ states
without a target, whereas the unrestricted variant closes at $3190$ states
and reaches one. No such additional restriction exists at $d=1$, where $k=1$.

## Signed thresholds and correlated sweeps

For a nonintegral root write $R_i=n_i+j_i/m$ using its common reduced
odd denominator. The fractional residues obey
$2^{\alpha_i}j_{i+1}\equiv3j_i\pmod m$.
Signed rounding goes upward precisely when

$$
(2j_i-m)S_i\pm mV_i\ge0.
$$

Thus its exact threshold is $\lceil m(S_i\mp V_i)/(2S_i)\rceil$.
If $m|V_i|<S_i$, both thresholds equal nearest rounding: $2j_i-m$ is
odd and nonzero. The paired-product inequality
$|U_i|/S_i<D/M$ holds already for rational positive sources, so $mD\le M$
is sufficient for this collapse. At the native denominators $D/\gcd(d,D)$,
the collapsed phase counts for forcings $59,2741,5063,2617,4371895,125,251$
are respectively $3,0,5,9,0,0,0$. Mentioning the signed mode in a formula
therefore need not supply new transitions.

The signed sweep uses every rounding pattern of
$\theta_i(s)=(S_i+sV_i)/(2S_i)$ for $-1\le s\le1$. Its exact breakpoints
are $s=(m-2j_i)S_i/(mV_i)$ where $V_i\ne0$. Include each breakpoint,
the endpoints and one point of every intervening interval; at simultaneous
breakpoints with opposite directions the exact point can give a third pattern.

The common sweep instead adds every pattern $B_i(u)=\lfloor R_i+u\rfloor$
for $0\le u\le1$. The breakpoints are $u=1-j_i/m$, giving at most $t+1$
distinct whole-row patterns. Retain the baseline transitions in both variants.
Each new integer row is clamped and legalized exactly as above.

## A complete inhabited failure and its repair

[[theory/g0_cycles/L7924_native_rounding_graph_completeness/_index|The baseline graph can miss an inhabited native half cell]].
Take the word

$$
(3,2,1,4,1,1,1,1,6,1,2,3,1,1,1,1,3,1)
$$

at forcing $d=83066005=19\cdot4371895$. Its source is nineteen times
the ordinary source of
[[theory/g0_cycles/L7915_forcing_general_source_box_completeness/_index|the source-box counterexample]].
Here $t=9$, $a=17$, $D=111389$, $M=150755$, and
$\alpha=(3,2,1,4,1,1,1,1,3)$. Since $\gcd(19,D)=1$, the target-word
set is unchanged by this rescaling: exactly nine of the $12870$ words are
ordinary. The baseline graph exhausts $3163$ states with none of them.
The signed sweep also exhausts, at $3342$ states, without a target.

The common sweep repairs this example: $5324$ states, two targets. One chain,
chosen from the actual source before testing its target, is

$$
\begin{aligned}
(3,2,1,1,0,0,0,5,5)&\quad\text{arithmetic, nearest, majorant},\\
(4,2,1,1,0,0,1,1,1)&\quad\text{root, minus, majorant},\\
(4,2,1,2,0,0,1,1,3)&\quad\text{root, common }u=462/3841,\text{ majorant}.
\end{aligned}
$$

The target word is $(1,1,2,2,1,2,1,3,4)$, with $N=676016$ and row

$$
(504124720,355178780,349450090,607241140,134624215,
243469325,406736990,693171490,1122823240).
$$

Its signed charge is $15301212751651$ and its primitive ranks are $(9,17)$,
below the source's $(18,34)$. All coordinates, ordinary edges, bounds,
valuations, upper carries and source endpoints are checked. The unit residue
is $N\bmod D=7682$, so this is not a unit target.

At $d=59$, the divisor-constrained nearest/signed update also has an explicit
source-reachable nonintegral fixed branch: $q=(1,0,0)$,
$R=(2242,1829,2891)/5$, $k=59$. All three roundings give
$B=(472,354,590)$; both legalizations return to $q$. This refutes greedy
contraction at that scope, not the unit-source assertion.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence/_index|complete and guarded first-test domains]]
include both empty fixtures and the $125/251$ mirrors. These exact failures
and repairs distinguish candidate generators. They establish no general exit
theorem for either graph. The missing input is that both closed ordinary
unit source modes force an accepted reachable state.
