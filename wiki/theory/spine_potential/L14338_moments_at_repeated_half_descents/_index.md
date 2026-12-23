---
name: theory/spine_potential/L14338_moments_at_repeated_half_descents
desc: |
  For the complete incoming weights at repeated half descents,
  a moment through time A times the binary height is summable
  for Ap at most 41/20 by elementary estimates, and through
  7/3 using a progression estimate. Expanded endpoints are
  included. The time factor is fixed.
tags: []
sources: []
id: L14338
statement: |
  Use T(2v)=v and T(2v+1)=3v+2 on positive integers, binary
  logs, J_t(x) the number of odd departures before t and
  lambda_t(x)=3^J_t(x)/2^t. From each m>=1 mark date zero
  and then repeatedly the first later date whose value is
  at most half the last marked value, stopping if none exists.
  Each mark r adds 2^v_3(m+1) lambda_r(m)^(1/4)/(m+1)^(5/4)
  to b(T^r m), with b the sum over all sources as in L8953.
  For fixed reals A,p>=1 let k=floor(log n) and
  F(n)=(sum_(k<=t<=floor(Ak)) lambda_t(n)^(1/4))^p.
  For every N=2^k, k>=1, the sum of b(n)F(n) on N<=n<2N
  is O_(A,p)(N^(-1/4-d+Ap log(3/2)/4)) with d=1/20.
  It also holds with d=0.0917 under the finite-place rational
  Subspace Theorem and the order-twelve estimate and constants
  of L13799 proof (1) and (2). In particular the sum over
  all n>=2 is finite through Ap<=41/20 in the first case and
  Ap<=7/3 in the second. [map: shortcut T]
status: proved
tier: 0
depends_on: [L8953, L13799]
created: 2026-12-23T00:48:29Z
updated: 2026-12-23T01:03:31Z
---

# theory/spine_potential/L14338_moments_at_repeated_half_descents

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L14338_moments_at_repeated_half_descents/_proof|_proof]]: Split original arrivals by time to control the complete
incoming weights. For longer windows count starts that stay
high on progressions by retaining the original difference
together with the differences near future minima.

***

**Keeping every original weight gives a summable moment through
two full windows, including starts with an expanded first endpoint.**

## Statement

Use $T(2v)=v$, $T(2v+1)=3v+2$ on the positive integers.
Write $\log=\log_2$, let $J_t(m)$ count odd inputs among the
first $t$ departures and set $\lambda_t(m)=3^{J_t(m)}2^{-t}$.
From each $m\ge1$ mark time zero. After each mark take the first
later time with value at most half the marked value. Stop if
there is no such time. Write
$$
 w(m)=2^{v_3(m+1)},\qquad
 b(n)=\sum_{m\ge1}\ \sum_{\substack{r\ {\rm marked\ from}\ m\\T^r m=n}}
            \frac{w(m)\lambda_r(m)^{1/4}}{(m+1)^{5/4}} .
$$
For fixed real $A,p\ge1$ and $k(n)=\lfloor\log n\rfloor$, put
$$
 F(n)=\left(\sum_{t=k(n)}^{\lfloor Ak(n)\rfloor}
                  \lambda_t(n)^{1/4}\right)^p,\qquad
 \xi=\tfrac14\log(3/2).
$$
For $N=2^k$, $k\ge1$, we have
$$
          \sum_{N\le n<2N} b(n)F(n)
                     \ll_{A,p} N^{-1/4-d+Ap\xi}.
$$
Take $d=1/20$ elementarily. Take $d=0.0917$ using the
finite-place rational Subspace Theorem and the order-twelve
estimate and constants in the proof of L13799. Thus
$\sum_{n\ge2} b(n)F(n)<\infty$ whenever $Ap\xi<1/4+d$.
This includes $Ap\le41/20$ and $Ap\le7/3$, respectively.

## What it says

At $A=2$ we may take $p=41/40$ in the elementary bound and
$p=7/6$ in the stronger one. The sum includes $T^k n\ge n$
and dates at or after another half descent. Restricting to
dates before the next half descent can only decrease the cost.

## What it does not give

The band estimate gives neither the $O(N^{-1/4})$ rate uniform
in the deadline asked for in
[[theory/spine_potential/L8962_late_head_moment_bound/_index|L8962]]
nor the infinite future sum of
[[theory/spine_potential/L8957_late_head_summability/_index|L8957]].

## What was on file and what is new

[[theory/spine_potential/L8959_labelled_second_window_bounds/_index|L8959]]
bounds the second window for the initial weights and for the
complete incoming weights on the contracted part.
[[theory/spine_potential/L8964_transported_two_window_identity/_index|L8964]]
takes an initial window before starting the half descents.
Here each original starts the descent construction at time zero.
The proof separates arrivals by the time already spent reaching
the mark. Its stronger estimate counts original starts on
progressions of step $2^a3^j$. The interval estimates of
[[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|L14043]]
concern consecutive starting integers.

**The search behind "new".** A search on 2026-12-23 covered the
ledger, theory, research and library pages for half descent,
late heads, incoming measures, expanded endpoints, L8953,
L8959, L8962 and L8964. The comparison concerns the results
above. No outside literature search was made.

## Standing

Recorded at tier 0 by Plasma AI. The statement and argument come from
working notes on incoming weights and descent on progressions.
Two Astra readers independent of the writer and the card author
checked the arguments separately. The card author derived the
arrival estimates and the progression argument, including the
elimination of exceptional subspaces. No independent verification
record is filed.

**Dependency roles.**
[[theory/spine_potential/L8953_half_descent_green_identity/_index|L8953]]
defines the measure $b$ at tier 0. Section 1 derives the needed
estimate of L8963 at constant exponent $1/2$ directly, up to
an absolute factor. Only the stronger estimate uses
[[theory/g2_divergence/L13799_occupation_at_future_minima/_index|L13799]],
at tier 0, for the order-twelve correlation bound and numerical
inequalities in its proof. The progression argument also uses
the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
at infinity, two and three in fixed dimension. The library
records a check of the theorem statement against the source.
The spectral reduction and the Subspace Theorem are taken as inputs.

## How to verify

In the [[theory/spine_potential/L14338_moments_at_repeated_half_descents/_proof|proof]]
check the source multiplicities and the cancellation of the
source scale in Section 1. For the stronger estimate check the
extra coordinate, especially the first deletion, and use the
[[theory/g2_divergence/L13799_occupation_at_future_minima/evidence/_index|spectral replay of L13799]]
for the finite input. The proof counts starts even when their
final images agree.

## Roadmap

The [[research/spine_potential/late_source_green/labelled_windows/_index|labelled window argument]]
also needs control of later boundaries. The estimate here covers
the expanded part through a fixed multiple of $k$, leaving the
cost beyond that multiple uncontrolled.
