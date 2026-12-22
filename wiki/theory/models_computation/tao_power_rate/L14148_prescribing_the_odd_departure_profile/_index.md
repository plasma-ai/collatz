---
name: theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile
desc: |
  Prescribe odd departure probabilities at all but a vanishing
  fraction of times, with exact length and count. Strict arrivals
  at every odd target prime to three attain the best exponent
  for the minimum size. The converse needs only the marginals.
tags: []
sources: []
id: L14148
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers. Let e_i(x)
  be T^i x mod 2, J_H(x)=sum_(0<=i<H) e_i(x), and P_(H,n)(y)
  the positive x with T^H x=y and J_H(x)=n. Units are odd
  positive integers prime to three. Put theta=log_2 3 and
  h(p)=-p log_2 p-(1-p)log_2(1-p) with 0 log_2 0=0. Let p_*
  be the unique root of h(p)=theta p in (1/2,1).
  Fix any compact subset of (0,p_*). As integers H tend to
  infinity take any integers n with n/H in that subset and
  any real a_i in [0,p_*] for 0<=i<H with sum n. Put
  E=sum_i h(a_i)-theta n. At every unit y there is a nonempty
  set X_y of units in P_(H,n)(y) with T^i x>y for each x in
  X_y and 0<=i<H, and log_2 #X_y=E+o(H). For x uniform in X_y,
  Pr(e_i(x)=1)=a_i+o(1) outside o(H) times. Exceptions may
  depend on y and the profile. All errors are uniform in the
  target and profile for the fixed compact set. Conversely,
  for arbitrary nonempty subsets X_y of P_(H,n)(y) at all
  unit targets satisfying only these single-time marginals for
  the same profile, with both errors uniform in y, the minimum
  over unit y of log_2 #X_y is at most E+o(H). No larger cap
  on the a_i works for all profiles, even for single-time
  accuracy alone with n/H still in the stated range.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14147]
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_proof|_proof]]: Smooth the profile and sample distinct words from the window
law. Bound conditional entropy on a suffix to obtain the
converse and the sharp cap.

***

**One can prescribe the probability of an odd departure at
nearly every time while keeping the total exact.**

## Statement

On positive integers let $T(2v)=v$, $T(2v+1)=3v+2$ and
$e_i(x)=T^ix\bmod2$. Put
$$
 J_H(x)=\sum_{0\le i<H}e_i(x),\qquad
 P_{H,n}(y)=\{x\ge1:T^Hx=y,\ J_H(x)=n\}.
$$
A unit is a positive odd integer prime to three. Write
$\theta=\log_2 3$ and
$H_2(p)=-p\log_2 p-(1-p)\log_2(1-p)$ with $0\log_2 0=0$.
Let $p_*$ be the unique root of $H_2(p)=\theta p$ in $(1/2,1)$.

Fix a compact set $C\subset(0,p_*)$. Let $H\to\infty$ through
integers, with $n$ integral and $n/H\in C$. Take any real profile
$$
 0\le a_i\le p_*\quad(0\le i<H),\qquad
 \sum_i a_i=n,\qquad E=\sum_i H_2(a_i)-\theta n.
$$
For every unit $y$ there is a nonempty set $\mathcal X_y$ of
units in $P_{H,n}(y)$ such that
$$
 T^ix>y\quad(x\in\mathcal X_y,\ 0\le i<H),\qquad
 \log_2\#\mathcal X_y=E+o(H).
$$
For $x$ uniform on $\mathcal X_y$ there is a set $D_y$ of
exceptional times with
$$
 \#D_y=o(H),\qquad
 \max_{0\le i<H,\ i\notin D_y}
        |\Pr(e_i(x)=1)-a_i|=o(1).
$$
The choices may depend on the target and profile. All three
errors are uniform in both for the fixed $C$.

Conversely, take arbitrary nonempty subsets
$\mathcal X_y\subseteq P_{H,n}(y)$ at all unit targets. Assume
only the last display for the same profile, under the uniform
law at each target, with both errors uniform in $y$. Then
$$
             \min_{y\ \mathrm{unit}}\log_2\#\mathcal X_y
                           \le E+o(H).
$$
Any larger cap on the entries admits profiles for which even
these marginal requirements fail, still with $n/H$ in a compact
subset of $(0,p_*)$.

## What it says

The exponent is attainable simultaneously at all unit targets.
The upper bound on the minimum holds without assumptions on
size, source residues, earlier heights or independence.

## What it does not give

The converse gives no upper bound at a specified target.
Some times must be allowed as exceptions. For instance a unit
start forces $e_0=1$, and a strict arrival forces $e_{H-1}=0$.

## What was on file and what is new

The ledger's L13847 treats scoring a fixed alphabet of inverse
words. L13848 counts strict arrivals at a prescribed duration.
The profile here can vary from one time to the next, including
entries equal to zero or $p_*$.

## Standing

Proved, tier 0. This is `theorem_f_backward_tree`(3) in
`paper/parts/front_matter/introduction.tex`.

**Dependency roles.** The window estimate `ph_window_laws` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`
supplies a law on strict paths. Its proof uses the count in
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
at the final block of `ph_most_targets` to reach the invertible
residue classes. The proof here selects a uniform set for single
times and derives the converse and the optimal cap by entropy.

## How to verify

In [[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_proof|the proof]]
check that smoothing preserves the integral sum and permits
sampling even when $E=o(H)$. In the converse average the
marginal errors before choosing a suffix.

## Roadmap

The marginal statement and both optimality assertions are complete.
