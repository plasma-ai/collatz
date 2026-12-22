---
name: theory/models_computation/tao_power_rate/L14126_first_hit_histories_at_reflected_cuts
desc: |
  At reflected cuts the last steps before first reaching one
  have the ordinary law below a fixed slope in a joint measure.
  For one random rank the exact range is sublinear in the level.
  The hit density itself remains unknown.
tags: []
sources: []
id: L14126
statement: |
  Use the reflected process of L14124 from level d and any
  intercept 1<=A<=3^d 2^o(d). Assume the finite-place rational
  Subspace Theorem. Record the last h shortcut steps from a cut
  intercept before first reaching one, distinguishing misses
  and insufficient length. The ordinary law is the limit for
  uniform positive starts through X as X tends to infinity at
  fixed h. At cuts back at d on dates ud<t<=vd, 0<u<v<1/2
  fixed, take expected counting measure divided by sqrt(d).
  Its joint law of date and record differs by o(1) in total
  variation from its date marginal times the ordinary law at
  that date for deterministic lengths 0<=h_t<=beta t/gamma,
  gamma=1-log_2(3)/2, 0<beta<1 fixed. First entry sites at
  thresholds up to 2^(beta t) also transfer, retaining nonentry.
  At h_t=ceil(t/gamma) at least half the
  ordinary hit mass lies outside the possible records up to o(1).
  For an independent uniform rank among the first ceil(r sqrt(d))
  subsequent cuts at d, r>0 fixed, with an absence symbol, the
  record law tends in total variation to the ordinary law at h
  iff h=o(d).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13790, L13814, L13822, L14123, L14124]
created: 2026-12-19T18:46:53Z
updated: 2026-12-19T18:46:53Z
---

# theory/models_computation/tao_power_rate/L14126_first_hit_histories_at_reflected_cuts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14126_first_hit_histories_at_reflected_cuts/_proof|_proof]]: Keep the cut date through a comparison of first entrances.
Use the remaining time to one to transfer histories and to
bound the mass of a list of possible histories.

***

**On dates proportional to the level the history comparison
has a sharp slope. For a uniform rank among the first cuts
it requires sublinear length.**

## Statement

Use $T(2n)=n$, $T(2n+1)=3n+2$. Let $\tau(x)$ be the first
date at one, possibly infinite. For any integer $h\ge0$ put
$$
 R_h(x)=T^{\tau(x)-h}x\quad(h\le\tau(x)<\infty).
$$
This site specifies the whole last $h$ steps. Use separate
symbols for $\tau=\infty$ and $\tau<h$. Write $E_M(x)$ for
the first site in $[1,M]$ including date zero, or a nonentry
symbol, for a positive integer $M$. For each fixed parameter
the laws of $R_h,E_M$ on uniform starts through $X$ have limits
$\lambda_h,\rho_M$ as $X\to\infty$. Put $p$ equal to the
ordinary density of hitting one,
$\gamma=1-(\log_2 3)/2$, $\sigma=(\log_2 3)/(2\gamma)$.
Write $\Phi$ for the standard normal distribution function.

Assume the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
Begin at $(D_0,A_0)=(d,A)$ with $d\to\infty$ and positive integers
$A\le3^d2^{o(d)}$. From $(l,z)$ draw a fresh fair bit $b$, set
$$
 e=(z-b)\bmod 2,\qquad l'=l+e-b,\qquad
 z'=(3^e z+e+3^{l'}b)/2
$$
and kill at level zero. Count strictly subsequent cuts
$C_t=\{D_t=d,\ b_t=1\}$ before killing.

Fix $0<u<v<1/2$. On $ud<t\le vd$ put
$\nu_d(t)=\Pr(C_t)/\sqrt d$. For deterministic observations
$F_t$ with ordinary laws $\mu_t$, compare the two finite measures
$$
 \frac1{\sqrt d}\sum_t\mathbb E[{\bf1}_{C_t}
       \delta_{(t,F_t(A_t))}],\qquad
 \sum_t \nu_d(t)\,\delta_t\otimes\mu_t.                       \tag{1}
$$
Their total variation distance (supremum over events) tends
to zero in both cases below for every fixed $0<\beta<1$.

* $F_t=E_{M_t}$, $\mu_t=\rho_{M_t}$, with
  $\log_2 M_t\le\beta t$.
* $F_t=R_{h_t}$, $\mu_t=\lambda_{h_t}$, with $h_t\le\beta t/\gamma$.

For the record observation with $h_t\ge t/\gamma-C\sqrt t$
instead, $C\ge0$ fixed, the distance is at least
$$
 p\big(1-\Phi(C\sqrt\gamma/\sigma)\big)\sum_t\nu_d(t)-o(1).
$$
The sum stays bounded below for every such $u,v$.
For the entrance observation with $M_t\ge2^t$ the distance
is $\sum_t\nu_d(t)-o(1)$.

Independently draw a uniform rank from $1$ through
$\lceil r\sqrt d\rceil$, $r>0$ fixed. At that cut take $R_h$
of the intercept, using an extra symbol if the cut is absent.
For any deterministic sequence $h=h(d)$ this law has distance
$o(1)$ from $\lambda_h$ **if and only if** $h=o(d)$.

## What it says

For example, in (1) a test can use the date to choose an
arbitrary list of endings of length $2t$. Its acceptance mass
is given up to vanishing absolute error by ordinary sampling
with the same dates. At length $\lceil t/\gamma\rceil$ the
list of all possible endings misses at least half the ordinary
hit mass asymptotically, even when chosen for the given $A,t$.

## What it does not give

There is no relative error estimate on a rare cut date, no
claim of independence of successive histories and no empirical
total variation assertion for growing histories. The gap
for sublinear margins larger than the square root scale and
the value of $p$ remain open.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_index|L14124]] controls component frequencies and the signed count
at a hit. Neither specifies the incoming path. [[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822]]
controls binary words at first entrance for ordinary samples.
Here the first site itself transfers at a moving cutoff, with
the date retained. To reach every fixed slope below the
support obstruction we jointly compare sparse observations
on an integer progression and on a binary residue obtained
by dividing by a power of three. This keeps a bin of the
initial driver count through the comparison.

## Standing

Paper proof at author standing on the stated inputs.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]] supplies the component densities.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]] counts strict arrivals and [[theory/models_computation/tao_power_rate/L13822_parities_at_first_entrance/_index|L13822]]
bounds the mass of sparse lists of entrance sites.
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]] supplies the local stopped comparison.
[[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_index|L14123]] gives the level limit and count projection estimates.
[[theory/models_computation/tao_power_rate/L14124_visitor_fractions_after_a_reflected_cut/_index|L14124]] supplies the reflected grid estimates, the score
limit for uniform starts and the cut block argument.

## How to verify

Check the residual clock in the proof's §2, then the height
left after each local agreement in §3. In §§4 and 5 check the
order of choosing the list and sampling the cut. Sections 6
to 8 extend the dated range. Check the two valuation arguments
in §7 and the last projection in §8. No finite
enumeration is needed.

## Roadmap

- [ ] Determine the dated comparison for $h_t$ below $t/\gamma$
  by a sublinear margin growing faster than $\sqrt t$.
