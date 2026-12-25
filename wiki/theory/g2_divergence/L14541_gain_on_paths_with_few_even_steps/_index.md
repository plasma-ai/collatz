---
name: theory/g2_divergence/L14541_gain_on_paths_with_few_even_steps
desc: |
  With few even steps and a small starting height, complete
  drops carry large gain even after excluding runs near rational
  matches. A subset of the retained drops lies in one
  interval free of matches at nearly maximal gain per step.
  In the inverse moment test the discarded mass is exponentially
  small. Decay of the retained mass remains open.
tags: []
sources:
  - "Corvaja and Zannier (2005), On the length of the continued fraction for values of quotients of power sums, p. 741, Subspace Theorem"
id: L14541
statement: |
  Assume the finite-place rational Subspace Theorem. Use binary
  logs, s=log 3, g=s-1, T(2v)=v, T(2v+1)=3v+2. From a positive
  odd x take n complete odd returns in n+e shortcut steps.
  Write x_i=T^i x, H_i=log(x_i+1), B_i=s v_3(x_i+1), D=1+H_0+e.
  Fix a finite prime set P containing 2,3, an integer b>=2,
  0<eta,xi<1 and 0<epsilon<2-s. There are C_0,C_1>1 and
  lambda,rho,tau,c>0 such that whenever m is an integer with
  C_0 D<=m and C_1 b m<=n the following holds. Start testing
  at m. Above 32 skip the shortest prefix of length at most
  floor(log x_i) scoring below -1 (+2 odd, -3 even). If none,
  keep the date and take one step. Retest at the landing,
  stopping at values at most 32. Between successive kept dates
  in [m,bm] call the edge a rise if no skip, a drop otherwise.
  At any date t call a match the existence of integers u>0,v
  with log(u+|v|)<=rho H_t, w=u x_t-v nonzero and
  sum_(p in P) v_p(w) log p>=eta H_t. For a drop i to j let
  r count consecutive rise edges just before i within the
  window. Sum a_i=min(sr,max(0,H_j-H_i+B_i-B_j)) only for
  r>=tau m/(1+e), a_i>=(s-epsilon)r and no match within
  lambda m of [i-r,i]. Then (b-s-epsilon)m<=sum a_i<=s(b-1)m.
  Some integer interval I in [m,bm] of length W>=cm has no
  match within lambda m and sum a_i>=(s-xi)W counting only
  retained drops with [i-r,j] inside I and r<=xi W.
  For g<p<s use the positive inverse law of L14511 with any
  terminal deletions, normalized by R(p)^n. Decode each word
  to its actual odd source. For fixed K>2 C_0 C_1 b retain
  surviving words with D<=n/K passing both tests at every
  eligible m. The normalized surviving mass lost is O(2^(-a n))
  for some a>0. For o(n) terminal deletions and strictly increasing
  samples of bounded successive ratios, strict exponential
  decay of the retained normalized mass is equivalent to a
  uniform lower bound on even departures of the form
  c' t-O(1+log y), c'>0, for all positive starts y and
  shortcut durations t. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13851, L14511, L14512]
created: 2026-12-24T05:45:16Z
updated: 2026-12-24T05:45:27Z
---

# theory/g2_divergence/L14541_gain_on_paths_with_few_even_steps

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14541_gain_on_paths_with_few_even_steps/_proof|_proof]]: Charge intervals between equal displacements by their final
ternary valuation. Remove long runs by the same argument and
pass to limiting intervals. Interpolate the normalized word
weights to bound the discarded mass.

***

**On segments with few even departures, drops following long
runs of rises must supply large gain even after removing runs
near any short rational match.**

## Statement

Assume the finite-place rational Subspace Theorem. Use binary
logs and the positive shortcut map $T(2v)=v$, $T(2v+1)=3v+2$.
Starting at an odd $x$, take $n$ complete odd returns in $n+e$
shortcut steps. Thus $e$ counts even departures. Write
$$
 \begin{aligned}
 s&=\log 3,\quad g=s-1,\quad x_i=T^i x,\\
 H_i&=\log(x_i+1),\quad B_i=s v_3(x_i+1),\quad D=1+H_0+e .
 \end{aligned}
$$
Fix a finite prime set $P$ containing two and three, an integer
$b\ge2$, $0<\eta,\xi<1$ and $0<\epsilon<2-s$. There are
$C_0,C_1>1$ and $\lambda,\rho,\tau,c>0$ such that the following
holds for every integer $m$ with
$$
                 C_0D\le m,\qquad C_1bm\le n.                  \tag{1}
$$

Start the grouping of L14512 at shortcut date $m$. At a tested
$x_i>32$ score odd steps by two and even steps by minus three.
Skip the shortest nonempty prefix of length at most
$\lfloor\log x_i\rfloor$ scoring below $-1$. If none exists,
keep the date and take one step. Retest at the landing. Stop
at a value at most $32$. Use successive kept dates in $[m,bm]$
as boundaries. An edge between them is a rise if no skip
intervenes and a drop otherwise.

A match at any date $t$ means that some integers $u>0,v$ give
$$
 \begin{aligned}
 \log(u+|v|)&\le\rho H_t,\quad w=u x_t-v\ne0,\\
 B_P(w)&=\sum_{p\in P}v_p(w)\log p\ge\eta H_t.
 \end{aligned}
$$
Include even states and even denominators. For a drop $i$ to
$j$ let $r$ count consecutive rise edges immediately before
$i$, stopping at the first boundary. Put
$$
                a_i=\min\{sr,(H_j-H_i+B_i-B_j)_+\}.
$$
Retain the drop if
$$
             r\ge\tau m/(1+e),\qquad a_i\ge(s-\epsilon)r
$$
and no date within distance $\lambda m$ of $[i-r,i]$ has a
match. The sum on retained drops satisfies
$$
          (b-s-\epsilon)m\le\sum a_i\le s(b-1)m .              \tag{2}
$$
There is also an interval $I\subseteq[m,bm]$ with integer
endpoints, length $W\ge cm$ and no match within $\lambda m$
of $I$, such that on the same retained drops
$$
 \sum_{\substack{i-r\ge\min I,\ j\le\max I\\r\le\xi W}}
                         a_i\ge(s-\xi)W .                    \tag{3}
$$

**Inverse moments.** Use the positive law of L14511. At depth
$n$ take independent gaps $d$ of mass $2/3^d$ for integers
$d\ge1$, listed in reverse order of the forward path. Take the
positive odd representative $A_n<2\cdot3^n$ of
$$
              \sum_{i=1}^n 3^{i-1}2^{-(d_1+\cdots+d_i)}
                   \pmod{3^n}.
$$
Undo the gaps from $A_n$ by $z\mapsto(2^d z-1)/3$ in list
order to recover $x$. Delete any set of terminal values at
each depth. For $g<p<s$, put $C=2^{s^2-1}$ and
$R(p)=2^{g(sp-1)}$. Sum the original word probabilities
times $(C^n/A_n)^p/R(p)^n$ over surviving words to obtain
$Z_n$. For fixed $K>2C_0C_1b$ let $Z'_n$ retain only those
survivors with $D\le n/K$ satisfying (2) and (3) at every
scale (1). Uniformly in the deletions, for some $a>0$,
$$
                    0\le Z_n-Z'_n\ll 2^{-an}.                \tag{4}
$$
For deletion of $o(n)$ terminal values and strictly increasing
samples $n_j$ with bounded successive ratios,
$\limsup_j (Z'_{n_j})^{1/n_j}<1$ holds exactly when some
$c'>0$ gives at least $c't-O(1+\log y)$ even departures for
all positive starts $y$ and all shortcut durations $t$.

## What it says

At $b=2$ and $\epsilon=0.003$, (2) gives more than $0.41m$
bits. The sum in (3) can be required to ignore every run longer
than a prescribed fraction of the selected interval. The
grouping is never restarted inside that interval.

## What it does not give

The discarded mass bound is absolute. It does not bound the
mass removed by the original terminal deletions or prove
decay of $Z'_n$. The starting integer may change with depth.

## What was on file and what is new

L14512 tests the source of a drop on an escape. Here an entire
run and a neighborhood must avoid matches, on finite segments
whose starting height and even count are small on the scale
tested. The gain is capped by the actual number of preceding
rises. L14511 already gives the terminal deletion equivalence.
The additional estimate is the loss from imposing the budget
and these gain restrictions. This comparison concerns the
two cited results and the displacement bound below.

## Standing

Author-recorded at tier 0. The [proof](_proof.md) uses the
cited results at tier 0.

**Dependency roles.**
[[theory/g2_divergence/L14512_gain_on_unmatched_drops/_index|L14512]]
supplies the grouping and score estimates.
[[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|L13851]]
charges the distinct displacements under the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
[[theory/g2_divergence/L14511_inverse_moments_after_terminal_deletion/_index|L14511]]
gives the decoding, the normalized weight, bounded full sums
and the equivalence before the restriction.

## How to verify

Check the ternary valuation after each drop. Charge a bounded
list of distinct displacements before taking any countable union.
In (4) interpolate the original normalized weights without
conditioning on survival.

## Roadmap

A gain upper bound of $0.41m$ at just one eligible doubling
scale for each small-budget survivor would contradict (2) at
the displayed parameters and leave only the exponential tail
in (4). Such an estimate remains open.
