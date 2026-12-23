---
name: theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima
desc: |
  Count every odd return between adjacent minimizing units in
  a component missing one. On a cycle the direct count D satisfies
  105D >= 22s + 26p for s shortcuts and p odd returns. On escape
  the same comparison gives a backward lower limit and a forward
  upper limit for the direct fraction.
tags: []
sources: []
id: L14189
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on positive integers. On positive odds
  set g(x)=v_2(3x+1), Sx=(3x+1)/2^g(x), theta=log_2(3).
  In any component missing one (orbits meet at possibly different
  times), choose a doubly infinite S-path of units r_j coprime
  to six, periodic if there is a cycle. Put t_0=0 and
  t_(j+1)=t_j+g(r_j). At each integer j minimize 2^h u/3^j
  over positive units u with S^k u=r_(j+k) for some k>=0,
  h=t_(j+k)-sum_(i=0)^(k-1) g(S^i u), keeping all periodic lifts.
  Write x_j for the unique minimizer. For fixed integer b and
  positive integer n let D(b,n) count all j in [b,b+n) with
  Sx_j=x_(j+1).
  On a cycle of least S-period p with s shortcuts,
  105D(b,p)>=22s+26p and D(b,p)/p>(22 theta+26)/105.
  Without a cycle put lambda=liminf_(j->infinity) t_j/j.
  Then 1<=lambda<=theta, liminf_(n->infinity) D(b-n,n)/n
  >=(22 theta+26)/105 and limsup_(n->infinity) D(b,n)/n
  >=(22 lambda+26)/105>=16/35. [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13828, L13829, L13850]
created: 2026-12-22T21:32:18Z
updated: 2026-12-22T21:39:25Z
---

# theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_proof|_proof]]: Project the odd sources onto retained representatives. Two
comparisons with actual paths restrict the changes of minimizer.
A potential on residues then bounds the number of direct steps
on each interval, including both endpoints of a lap.

[[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/evidence/_index|evidence/]]: Check the competing paths, the short blocks of label increments
and the residue classes used in the frequency estimate for
adjacent phase minima.

***

**On a cycle missing one, more than half the adjacent minima are
joined by an odd return.** On escape the same bound holds for
the backward liminf. The forward limsup is at least $16/35$.
The count includes steps where neither shortcut label sets a record.

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on positive integers. For positive
odd $x$ put $g(x)=v_2(3x+1)$, $Sx=(3x+1)/2^{g(x)}$ and
$H_n(x)=\sum_{i=0}^{n-1}g(S^ix)$. Units are positive integers
coprime to six. Two starts belong to the same component if their
forward orbits meet, possibly at different times.

Fix a component missing one. As in
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|the two labels of L13828]],
take a reference path of units $Sr_j=r_{j+1}$ for $j\in\mathbb Z$.
Use the periodic path if there is a cycle. Otherwise extend any
unit orbit backwards by unit predecessors. Put $t_0=0$ and
$t_{j+1}=t_j+g(r_j)$. A unit $u$ belongs to level $j$ if
$S^k u=r_{j+k}$ for some $k\ge0$. Its shortcut label there is
$h=t_{j+k}-H_k(u)$, independent of the meeting used. On a cycle
keep every lift, adding the odd period and its shortcut duration
to the two labels.

At each $j$ write $x_j$ for the unique unit minimizing the phase
$Q(u)=2^h u/3^j$ on that level and $\widehat h_j$ for its shortcut
label. For $b\in\mathbb Z$ and positive integers $n$ put
$$
 D(b,n)=\#\{j\in[b,b+n)\cap\mathbb Z:Sx_j=x_{j+1}\},
 \qquad \theta=\log_2 3 .
$$
Call these transitions direct. Fix any $b$.

**Cycle.** If the component has a cycle of least odd period $p$
and shortcut duration $s$, count all $p$ transitions including the
one across the end of the period. Then $D=D(b,p)$ satisfies
$$
               22s+26p\le105D,\qquad
               \frac Dp>\frac{22\theta+26}{105}.
$$

**Escape.** If the component has no cycle, put
$\lambda=\liminf_{j\to\infty}t_j/j$. Then $1\le\lambda\le\theta$ and
$$
 \liminf_{n\to\infty}\frac{D(b-n,n)}n
     \ge\frac{22\theta+26}{105},\qquad
 \limsup_{n\to\infty}\frac{D(b,n)}n
     \ge\frac{22\lambda+26}{105}\ge\frac{16}{35}.
$$

## What it says

For each $k\ge0$, $x_j$ maximizes the multiplicative correction
$2^{H_k(u)}S^k u/(3^k u)$ among units $u$ with $S^k u=S^k x_j$.
This correction is the terminal phase divided by the source phase.
A direct step advances the shortcut label. Every other step
decreases it. The [[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/_proof|proof]]
bounds the total advance on any interval by comparing short
competing paths and accounting for the residue at each cut.
On a cycle the bounded error disappears over repeated laps.

## What it does not give

The sources $x_j$ need not be assumed to lie on the reference
cycle. The bounds allow a direct fraction of one and exclude
neither an additional cycle nor escape. The forward estimate on
escape is a lower bound on a limsup. It gives no such bound on
the forward liminf. The proof requires a source optimal at every
depth and makes no assertion about a list of finite optimizers
at one prescribed terminal.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources/_index|L13829 (2)]]
counts a step only when both ends are consecutive strict upper
records of the shortcut label one level apart. That count is at
most $D$ on the same interval. A lower bound for $D$ does not
improve the lower bound for the record count.

[[theory/models_computation/tao_power_rate/L14166_duration_of_an_optimal_inverse_path/_index|L14166]]
bounds the duration at a fixed target and depth.
[[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_index|L13888]]
selects adjacent optima in two arithmetic forms. The frequency
bounds here count direct steps of every form on the entire list
of stabilized minima.

**The search behind "new".** On 2026-12-22 the ledger, theory,
research and library were searched for permanent maximizers,
inverse maxima, adjacent minima and optima, shortcut records,
direct transitions, L13828, L13829, $22s+26p$, $105D$ and $16/35$.
The comparison is local to the corpus. No literature search or
claim of priority is made.

## Standing

Proved, tier 0, recorded by Plasma AI. The result comes from
working proofs on adjacent minima and on the residue comparison
in section 7. An Astra reader independent of the writers and
the card author checked the stabilized argument and recomputed
the five comparisons after $L$ using the odd return. The Astra
card author derived the projection, local comparisons, summation
and limits from the inputs below and reran the finite checks.
The reading concerned the working proof and confers no
verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828]]
supplies the level construction, strict increase and unique
attainment of the minimum phases, periodic scaling and the common
limit with the reference phases on escape.
[[theory/models_computation/tao_power_rate/L13829_shortcut_records_of_optimal_sources/_index|L13829]]
supplies the adjacent comparison (3) and the comparison of
future sums at the end of its proof.
[[theory/models_computation/tao_power_rate/L13850_a_square_root_of_the_odd_lift/_index|L13850 (1) and (2)]]
supplies the partition of the odd integers and the shortcut
difference at equal odd depth. Only these elementary parts are
used. The three cited proofs were read for these steps and used
at tier 0. The trit estimate of L13850 and its Subspace Theorem
input are unnecessary.

## How to verify

Check the level shift in (1) of the proof, the use of both
directions of the path comparison, the endpoint cases of (7)
and the direction of the tail comparison (9). From the repository
root run the [[theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/evidence/_index|finite checks]] with

~~~sh
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/evidence/main.py
~~~

## Roadmap

To exclude a component by this count would require an incompatible
upper estimate on the same list of minimizing units.
