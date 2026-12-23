---
name: theory/models_computation/tao_power_rate/L14355_word_complexity_of_reversed_minima
desc: |
  Read the minimizing sites of an escaping odd component backwards
  from a fixed level. The number of different length-m words grows
  faster than m even after erasing the offsets of switches.
  A five-letter recording has a separate initial height threshold.
tags: []
sources: []
id: L14355
statement: |
  On positive odds put g(w)=v_2(3w+1), Sw=(3w+1)/2^g(w),
  H_k(w)=sum_(0<=i<k) g(S^i w). In a component missing one
  choose a doubly infinite S-path r_j coprime to six, periodic
  if there is a cycle. Put t_0=0 and t_(j+1)=t_j+g(r_j).
  Set K={2^a v: a>=0 integral, v positive odd, a+(v-1)/2 even}.
  At each integer j minimize 2^h(3z-1)/3^j over z in K with
  S^k(2z-1)=r_(j+k) for some integer k>=0, h=t_(j+k)-H_k(2z-1),
  keeping all periodic lifts. Read the unique choices backwards
  from any level, starting at x_0. For a forward direct transition
  x to y with 2^d y=3x+L_d, d in {1,2,4}, (L_1,L_2,L_4)=(0,1,5),
  record d. For a forward switch y=3*2^a x-b with integers a>=1
  and 1<=b<2^a, record -a on the full clock, or a copies of one
  ceiling symbol followed by one division-by-three symbol on
  the expanded clock. Direct letters take one place on either clock.
  Let p_N(m) count distinct length-m words starting at 0,...,N-1
  on the chosen clock with continuation. Require distinct sites at
  full transition boundaries in [0,N) on that clock. Assume the
  finite-place rational Subspace Theorem and put lambda=log_2 3.
  Along any sequence with m and N/m tending to infinity,
  p_N(m)/m tends to infinity if limsup (log_2 x_0)/m is less
  than lambda on the full clock or lambda/(4-lambda) on the
  expanded clock. This also holds retaining b on the full clock.
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13796, L13828, L14189]
created: 2026-12-23T00:48:08Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14355_word_complexity_of_reversed_minima

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14355_word_complexity_of_reversed_minima/_proof|_proof]]: Measure elapsed transitions by the exponent at three. A maximum
of the binary exponent controls the hidden offsets in repeated
words. Bounded complexity would force enough low sites to
contradict the divisibility of differences there.

***

**Even the signs and sizes of the changes in shortcut labels
give superlinear word complexity on a fixed escaping component
when read backwards.**

## Statement

On positive odd integers put $g(w)=v_2(3w+1)$,
$Sw=(3w+1)/2^{g(w)}$ and $H_k(w)=\sum_{i=0}^{k-1}g(S^i w)$.
A component consists of starts whose forward paths meet, possibly
at different times. Fix a component that omits $1$. Choose a path
$Sr_j=r_{j+1}$ of units in it coprime to six for $j\in\mathbb Z$.
Use the periodic path when the component contains a cycle.
Set $t_0=0$ and
$t_{j+1}=t_j+g(r_j)$.

Put
$$
 K=\{2^a v:a\in\mathbb Z_{\ge0},\ v>0\text{ odd},
                  \ a+(v-1)/2\text{ even}\},\qquad R(z)=3z-1 .
$$
At level $j$ take the unique $z_j\in K$ minimizing $2^hR(z)/3^j$
among the $z\in K$ for which $S^k(2z-1)=r_{j+k}$ for some
integer $k\ge0$. The shortcut label is $h=t_{j+k}-H_k(2z-1)$.
Continuing the meeting leaves $h$ unchanged. On a cycle include
all lifts of the levels and shortcut labels.

Start at $x_0=z_j$ for any $j$ and read towards decreasing levels.
The following rules describe how to record the reverse of each
forward transition from $x$ to $y$ between consecutive choices.

* A direct transition has $2^d y=3x+L_d$ with $d\in\{1,2,4\}$
  and $(L_1,L_2,L_4)=(0,1,5)$. Record the single letter $d$.
* A switch has $y=3\cdot2^a x-b$ with $a\ge1$ and $1\le b<2^a$
  integral. On the **full clock** record just $-a$. On the
  **expanded clock** record $a$ copies of one letter for
  $y\mapsto\lceil y/2\rceil$, then a different letter for
  division by three. These steps recover $x$ because
  $\lceil y/2^a\rceil=3x$. The expanded alphabet has five letters.

Count positions from zero on the chosen clock. A full boundary
is the start or the position just after a direct letter or a
completed switch. Let $p_N(m)$ be the number of distinct words
of $m$ letters starting at $0,\ldots,N-1$, continuing past the
observation when needed. Require pairwise distinct sites at full
boundaries in $[0,N)$. Intermediate ceiling values may repeat.

Assume the finite-place rational Subspace Theorem and put
$\lambda=\log_2 3$. For any sequence of such observations with
$m\to\infty$ and $N/m\to\infty$,
$$
 \frac{p_N(m)}m\longrightarrow\infty
 \quad\text{if}\quad
 \limsup\frac{\log_2 x_0}{m}<
 \begin{cases}
   \lambda &\text{on the full clock},\\
   \lambda/(4-\lambda)&\text{on the expanded clock}.
 \end{cases}
$$
Recording the pair $(a,b)$ in place of $-a$ gives the same
conclusion on the full clock by forgetting the second coordinate.

## What it says

The quantities $d$ and $-a$ are the forward changes of the
shortcut label, listed in reverse order. The proof assumes no
bound on the size of a switch. On the expanded clock even windows
starting inside a switch count. On a fixed escape each full site has
only one level. Thus any fixed initial choice meets the hypotheses
for all sufficiently large widths with, for example, $N=m^2$.

## What it does not give

The result supplies no incompatible upper bound for an escaping
component and no positive entropy estimate. A fixed cycle cannot
supply arbitrarily many distinct full sites. No bound for a width
proportional to the observation length is asserted.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_index|L14189]]
bounds the fraction of direct steps. Aggregate bounds on direct
counts or on the sizes of switches do not count the different
ordered strings along one list.
[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796]]
and [[theory/g2_divergence/L14151_complexity_and_initial_height_of_a_segment/_index|L14151]]
give factor estimates for forward parities. The reversed minima
can change source. Even equal strings of letters can have different
affine translations. The proof controls these differences after
a maximum of a binary exponent and uses divisibility at three
to measure the number of completed transitions.

**The search behind "new".** On 2026-12-23 the ledger, theory,
research and library were searched for reversed minima, reverse
word complexity, switch sizes and costs, signed increments and
expanded alphabets and clocks. No literature search was made and
no priority is claimed.

## Standing

Proved, tier 0, recorded by Plasma AI under the stated hypothesis.
The result comes from a working proof on reversed lists. Two
Astra readers independent of the writer and the card author
checked the signed and five-letter arguments separately.
The Astra card author derived the change of place, the estimates
for hidden offsets and repeated arcs, and the count after restarting
at low heights. These readings confer no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]]
supplies the levels, attainment for units and the uniqueness of
levels on escape.
[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_index|L14189]]
supplies the projection, the adjacent phase inequality and the cost
of a direct run in sections 1 to 3 of its proof.
[[theory/g2_divergence/L13796_superlinear_parity_complexity/_index|L13796]]
supplies the bases and support estimates in the proof of its
integral sum lemma. These inputs were read for the stated steps
and are used at tier 0. The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
is used there for fixed rational forms at infinity, two and three.
The library records its statement as checked.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14355_word_complexity_of_reversed_minima/_proof|proof]]
check the product on a partial switch, the triangular change of
basis at three and the correction for two traversals with the
same letters. Separate the two signs of the final binary exponent
on a short lap. In the last count check that the starts advanced
by whole windows stay distinct and their completions stay inside
the observation.

## Roadmap

To exclude escape by this result one would need an upper bound
linear in the width at arbitrarily large widths along the same
reversed list.
