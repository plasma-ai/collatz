---
name: theory/g2_divergence/L14348_terminal_height_and_odd_gap_errors
desc: |
  With bounded errors in predicting odd gaps from a single
  translated log phase, terminal height bounds the number
  of distinct odd departures. A fixed escape requires more
  than any constant times the square root of the length in
  errors. Long occupation of a band forces downward crossings
  nearby, counted one level at a time.
tags: []
sources: []
id: L14348
statement: |
  Assume the finite-place rational Subspace Theorem. Logs are
  binary. Let y_0,...,y_N be positive odd sites with
  g_i=v_2(3y_i+1), y_(i+1)=(3y_i+1)/2^g_i. The N departures
  are pairwise distinct and y_N may repeat. Write theta=log 3,
  H_i=log y_i and H=H_0. For one real a count the indices i<N
  with g_i unequal to floor(frac(H_i-a)+theta), calling this E.
  Uniformly in the segment and a, max H_i<=H+2E+2. For fixed
  M>=0 and E<=M, theta N<=H_N+o_M(H) as H tends to infinity.
  There are varying starts with E=0, all y_i>=y_0 and
  H=theta N+O(log N) as N tends to infinity. As E tends to
  infinity, N=o((H+E+1)(E+1)). Thus E=O(sqrt N) as N tends to
  infinity requires H/sqrt N tending to infinity.
  On any fixed escape y_i tending to infinity, min_a E/sqrt N
  tends to infinity on prefixes. Put h_i=floor(H_i), and let
  U_N,D_N sum the positive and negative parts respectively of
  h_(i+1)-h_i over i<N. Put W_N=sum_(i<N) 1/h_i. Then W_N=o(U_N).
  Along horizons with h_N=O(W_N), D_N is asymptotic to U_N and
  D_N/W_N tends to infinity. This includes max_(i<=N) h_i
  of order O(sqrt N). On the whole escape count V(j)
  visits to h_i=j and D(j) downcrossings h_i>=j>h_(i+1).
  For each fixed integer K>=1, uniformly for integers B>=A
  as A tends to infinity, sum_(j=A..B) V(j)/j is at most
  (1/theta+o_K(1))/K times sum_(j=A-K+1..B+K) (1+2D(j)).
  If A,w=B-A+1 and the integer b<A-h_0 all tend to infinity,
  sum_(j=A..B) V(j)=o(B(w+sum_(j=A-b+1..B+b) D(j))).
  [map: positive odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L14151]
created: 2026-12-23T00:39:24Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14348_terminal_height_and_odd_gap_errors

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14348_terminal_height_and_odd_gap_errors/_proof|_proof]]: Odd integrality limits the upward change in a run of
correct predictions. Count shortcut factors before the
first low state, then group errors and unit crossings.

***

**With boundedly many wrong gaps, the last odd site must retain
at least $\log_2 3$ bits of height per odd return, up to an error
sublinear in the initial height.** A single wrong gap may remove
arbitrarily many bits.

## Statement

Assume the finite-place rational Subspace Theorem. On positive
integers use the shortcut $T(2u)=u$, $T(2u+1)=3u+2$. At successive
odd sites write
$$
 g_i=v_2(3y_i+1),\qquad y_{i+1}=(3y_i+1)/2^{g_i},\qquad
 H_i=\log_2 y_i,\qquad H=H_0,\qquad \theta=\log_2 3 .
$$
For $N$ returns require $y_0,\ldots,y_{N-1}$ pairwise distinct.
Allow $y_N$ to repeat. For one real $a$, chosen even after seeing
the segment, let
$$
 E=E_N(a)=\#\{0\le i<N:
   g_i\ne\lfloor\{H_i-a\}+\theta\rfloor\},
$$
where braces inside the floor denote fractional part. Any wrong
gap costs one error.

Uniformly in the segment and the cut, $\max_{i\le N}H_i\le H+2E+2$.
For each fixed integer $M\ge0$,
$$
            E\le M\quad\Longrightarrow\quad
            \theta N\le H_N+o_M(H)\qquad(H\to\infty).          \tag{1}
$$
The leading coefficient is sharp. Varying the start with $N$ gives
$E=0$, all $y_i\ge y_0$ and $H=\theta N+O(\log N)$. For growing
error counts,
$$
             N=o\big((H+E+1)(E+1)\big)\qquad(E\to\infty).      \tag{2}
$$
Thus on segments with $N\to\infty$ and $E=O(\sqrt N)$ one must
have $H/\sqrt N\to\infty$. On prefixes of any one fixed escape
$y_i\to\infty$ this gives $\min_a E_N(a)/\sqrt N\to\infty$.

On such an escape set $h_i=\lfloor H_i\rfloor$. Define
$$
 U_N=\sum_{i<N}(h_{i+1}-h_i)_+,\qquad
 D_N=\sum_{i<N}(h_i-h_{i+1})_+,\qquad W_N=\sum_{i<N}1/h_i .
$$
Then $W_N=o(U_N)$. In particular $h_N=O(W_N)$ along any horizons
implies $D_N\sim U_N$ and $D_N/W_N\to\infty$ there. This applies
when $\max_{i\le N}h_i=O(\sqrt N)$.

On the entire escape let $V(j)$ count dates with $h_i=j$ and
$D(j)$ count dates with $h_i\ge j>h_{i+1}$. For fixed integer
$K\ge1$, uniformly in integers $B\ge A$ as $A\to\infty$,
$$
 \sum_{j=A}^B\frac{V(j)}j
 \le \frac{1/\theta+o_K(1)}K
           \sum_{j=A-K+1}^{B+K}(1+2D(j)).                    \tag{3}
$$
If $A$, $w=B-A+1$ and an integer $b<A-h_0$ all tend to infinity,
$$
 \sum_{j=A}^B V(j)
 =o\left(B\left(w+\sum_{j=A-b+1}^{B+b}D(j)\right)\right).     \tag{4}
$$

## What it says

If $H_N=o(H)$ at bounded error count, then $N=o(H)$. On one
escape, at least a fixed positive multiple of $Bw$ visits in
(4) force the number of downward crossings in the enlarged band
divided by $w$ to tend to infinity. The margin $b$ can grow
arbitrarily slowly. Each drop counts once for each level it crosses.

## What it does not give

The error bound gives no positive limiting error fraction.
Crossing many levels need not take many separate drops. The
estimates supply no upper bound on recrossings that would
exclude escape.

## Comparison

[[theory/g2_divergence/div/L13872_threefold_residence/_index|L13872]]
bounds the time spent continuously in one threefold interval.
[[theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_index|L14152]]
counts disjoint minimal excesses above the critical odd count.
[[theory/g2_divergence/div/L13910_low_visits_and_short_rises/_index|L13910]]
and [[theory/g2_divergence/div/L14032_confinement_and_short_swings/_index|L14032]]
control visits by short rises or falls. Here one cut applies to all
odd departures. The terminal estimate permits gaps of any length,
and (3) counts crossings over the entire path near the chosen band.

## Standing

Author-recorded at tier 0. The statement and argument come from
working notes on odd gaps and level crossings. Two Astra readers
independent of the writer and the card author checked the argument
separately. The card author derived the floor bound, the factor
count, the treatment of a fall inside a gap, the examples and the
crossing estimates. No independent verification record is filed.

**Dependency roles.** The proof uses the estimate for high
segments in the proof of
[[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151]],
equation (1), at tier 0. It allows repeated shortcut sites. It
is taken as given here and uses the
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem]]
over the rationals at infinity, two and three. The library records
the statement as checked. The estimate supplies the bound on the
first high prefix and hence the asymptotic upper bounds on length.
The floor calculation and sharpness construction are elementary.

## How to verify

In the [[theory/g2_divergence/L14348_terminal_height_and_odd_gap_errors/_proof|proof]]
check that a correct run can gain just one floor level. Count words
inside and across wrong gaps separately. At the first low shortcut
site count the preceding odd departure only once. For (3) omit
the last step of a group in (1) and keep its departing site in
the visit count.

## Roadmap

The estimates hold under the stated input. Using (4) to exclude a
slow passage through a band would require an opposing bound on
the downward crossings in that same enlarged band.
