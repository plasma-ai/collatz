---
name: theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows
desc: |
  The change between adjacent Mellin rows recovers the squared
  signed mass below a height, with an integrated error bound.
  At sufficient resolution all unit combinations in a growing
  block have a common limiting energy, positive exactly on escape.
tags: []
sources: []
id: L15105
statement: |
  On positive odds use Sx=(3x+1)/2^v_2(3x+1). For independent
  gaps of law P(g=a)=2^(-a), a>=1, let H_i be partial sums,
  R_m(y)=3^m P(sum_(1<=i<=m) 3^(i-1)2^(-H_i)=y mod 3^m),
  R_0=1 and D_m=R_m-R_(m-1). Put a_n(y)=[y<=3^n]D_(n+1)(y)/y.
  At integer modes k let A_n(k) be the sum over positive odd y
  in increasing order of D_(n+1)(y) exp(2 pi i k log_2(y/3^n))/y. Write
  ||f||_K^2=K^(-1) sum_(1<=|k|<=K) |f(k)|^2 for integer K>=1
  and J_n(K)=||A_(n+1)-A_n||_K^2. For n>=1, T>0,
  integral_0^T |J_n(floor(2^t))-4 sum_(y<=2^t) |a_n(y)|^2| dt
  <= C+T q_n with C absolute and q_n nonnegative summable.
  If K_n tends to infinity and J_n(K_n) tends to zero, the sum
  of |a_n(y)|^2 through any o(K_n) cutoff tends to zero.
  D=lim_n sum_y |a_n(y)|^2 exists and is positive iff some
  positive integer escapes. Put U_n=(3/2)^n 2^(-0.04824(log_2 n)^2).
  Uniformly for integers 0<=h<=n, K>=3^h U_n and complex u_j
  with sum_(0<=j<=h) |u_j|^2=1, the squared K norm of
  sum_(0<=j<=h) u_j A_(n+j) tends to 2D. For K>=U_n,
  J_n(K) tends uniformly to 4D. Both limits still hold using
  only odd starts up to X as in (10), for X tending to infinity
  with 2<=X<=3^n and h<=(1+ln X)^B for any fixed B>0.
  [map: odd Syracuse]
status: proved
tier: 0
depends_on: [L13719, L13756, L13797, L15104]
created: 2026-12-25T02:32:53Z
updated: 2026-12-25T02:32:53Z
---

# theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_proof|_proof]]: Remove the periodic tail uniformly in the frequency cutoff.
Separate odd labels on the logarithmic circle. Each pair of
sources merges at most once, and the subsequent loss telescopes.

***

**Changing the number of frequencies in the comparison of two
successive rows measures the heights of the sites carrying mass.**

## Statement

Use $Sx=(3x+1)2^{-v_2(3x+1)}$ on positive odd integers.
Escape means tending to infinity. For independent positive
integer gaps with probabilities $2^{-g}$ let $H_i$ be their
partial sums. Use modular inverses of two to define
$$
 R_m(y)=3^m\Pr\left(\sum_{i=1}^m3^{i-1}2^{-H_i}
                        \equiv y\bmod 3^m\right),\quad
 R_0=1,\quad D_m=R_m-R_{m-1}.
$$
Put $a_n(y)=[y\le3^n]D_{n+1}(y)/y$. At integer $k$ take
the sum in increasing positive odd $y$,
$$
 A_n(k)=\sum_y\frac{D_{n+1}(y)}y
       \exp(2\pi\mathrm i k\log_2(y/3^n)),\qquad
 J_n(K)=\frac1K\sum_{1\le|k|\le K}|A_{n+1}(k)-A_n(k)|^2 .
$$
For $n\ge1$ and $T>0$ there are an absolute constant $C$ and
a summable nonnegative sequence $q_n$, independent of $T$, with
$$
 \int_0^T\left|J_n(\lfloor2^t\rfloor)
               -4\sum_{y\le2^t}|a_n(y)|^2\right|\,dt\le C+Tq_n.
$$
At a single growing cutoff $K_n$, if $J_n(K_n)\to0$ then the
sum of squares below any height $o(K_n)$ tends to zero.

Let $U_n=(3/2)^n 2^{-0.04824(\log_2 n)^2}$. The total squared
mass converges to a limit $D$, positive precisely if some orbit
escapes. Uniformly for integer $K\ge U_n$, $J_n(K)\to4D$.
More generally, take $0\le h\le n$ and $K\ge3^hU_n$.
For every complex unit vector $(u_0,\ldots,u_h)$,
$$
 \frac1K\sum_{1\le|k|\le K}\left|\sum_{j=0}^h u_j A_{n+j}(k)\right|^2
       =2D+o(1)
$$
uniformly even when the vector is selected after seeing the rows.

The same two limits hold with every row at date $m=n+j$
replaced by
$$
 A_{m,X}(k)=\sum_{x\le X,\ x\ {\rm odd}}
 \frac{(x\bmod 3)-1}{x}\,p_m(x)\,
 \exp(2\pi\mathrm i k\log_2(S^m x/3^m)),\qquad
 p_m(x)=\prod_{i=0}^{m-1}\frac{3S^i x}{3S^i x+1}.
$$
Here $2\le X\le 3^n$, $X\to\infty$ and for a growing block
we require also $h\le(1+\ln X)^B$ for a fixed $B>0$.

## What it says

For two adjacent rows the number of starting integers may
grow arbitrarily slowly. At frequency zero the full row equals
the increment of the centered harmonic sum in
[[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_index|L15049 at offset one]].
The energy test uses only the nonzero frequencies.

At an intermediate exponential cutoff the answer can be partial.
Group escaping signed sources that eventually occupy the same
site at a common date. Let $w_j$ be the limiting signed weight
in group $j$, as defined in the proof. Then $D=\sum_j|w_j|^2$.
Along a subsequence where each group's log height divided by
the date has a limit $v_j$ in base two, for every $\alpha>0$
different from all the $v_j$,
$$
 J_n(\lfloor2^{\alpha n}\rfloor)\longrightarrow
      4\sum_{v_j<\alpha}|w_j|^2 .
$$
Every sequence of dates tending to infinity admits such a
subsequence. At a critical height the relative phases enter.
Equations (7) and (8) of the proof describe the transition
under a further extraction.

## What it does not give

No estimate here forces small energy at a resolving cutoff.
The discount eliminates the contribution of every cycle, so
zero limiting energy cannot rule out a second cycle.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14171_frequencies_of_inverse_mass_differences/_index|L14171]]
takes continuous frequency averages of site norms. The present
measurement sums the discounted signed coefficients over sites
before squaring and uses nonzero integer frequencies. It tracks
the height cutoff and controls cancellations across many dates.
[[theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_index|L15020]]
uses windows of undiscounted reciprocal mass and retains cycles.

**The search behind "new".** On 2026-12-24 the ledger, theory,
research and library were searched for Mellin, inverse mass,
logarithmic phases, harmonic sampling and even-step floors.
No literature priority claim is made.

## Standing

Proved, tier 0, recorded by Plasma AI. Working notes gave the
height estimate, critical-scale comparison and a separation
argument for blocks. An Astra reader independent of the notes
and the card author checked these estimates and proposed the
growing block refinement using the uniform covering bound.
The card author derived the proof including the cutoff uniform
in the source height. The inputs below are used as recorded,
without rederiving their underlying estimates.

**Dependency roles.**
[[theory/g2_divergence/L13719_uniform_covering_record_exact_endpoint_renewal_and_paid_move_coupling/_index|L13719 (a)]]
bounds the number of intervals needed to cover the defects in
a rounded geometric progression. This controls the resolving
cutoff.
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (a1), (E3)]]
bounds the first norm of a digit difference.
[[theory/models_computation/tao_power_rate/L13797_positive_sampling_of_ternary_densities/_index|L13797, proof equations (1) to (5)]]
gives the summable discounted sources and their total on escape.
[[theory/models_computation/tao_power_rate/L15104_transition_for_signed_cutoffs/_index|L15104 at exponent one]]
is used only to replace the full rows by finite sums over starts.

## How to verify

Read [[theory/models_computation/tao_power_rate/L15105_recovering_heights_from_adjacent_mellin_rows/_proof|the proof]].
Check the tail uniformly in $K$, the cutoff before pushing the
mass to successors, and the separate estimate for the late
sources in a growing block.

## Roadmap

The escape test in
[[research/kills_and_linear_floor/open_leads|item 9 on divergent orbits]]
asks about signed harmonic sampling. A unit combination with
vanishing energy along a subsequence in the stated range would
exclude escape. Its existence is not established.
