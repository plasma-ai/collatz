---
name: theory/g2_divergence/L14074_upward_variation_from_individual_states
desc: |
  Estimate upward variation by summing a function of individual
  states. Characterize sublinear variation by short triplings
  or by support on specified ternary classes.
tags: []
sources: []
id: L14074
statement: |
  Use the positive shortcut map T. Put a=log_3 2, r=1-a,
  c=2a-1. Starting at zero, add each parity minus a and
  clip to [0,1]. Let P,L be the total upper and lower
  losses in N steps. At y maximize the last upper loss
  over all finite histories ending there to get W(y).
  Greedy ancestry preferring odd parents evaluates W in
  O(log(2y)) parent steps. On every segment
  P<=Q=sum_{i=1}^N W(x_i)<=P+1+2rL/c with sharp constants.
  For one fixed path of distinct states and any subsequence
  of deadlines, P=o(N) iff Q=o(N) iff o(N) sites contribute
  positively iff the maximum number of disjoint intervals
  [s,s+h) in [0,N) with h^7<=s^2 and x_(s+h)>3x_s is o(N).
  Equivalently, for each fixed l>=1, all but o(N) sites
  lie modulo 3^l in the specified rotation classes.
  In that case for each fixed k>=0,l>=1 there are exactly
  D=k+ceil(l/a) classes of positive limiting frequency
  modulo 2^k 3^l, with masses the circular gaps between
  the fractional parts of ja for 0<=j<D.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-17T19:44:00Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14074_upward_variation_from_individual_states

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14074_upward_variation_from_individual_states/_proof|_proof]]: Choose the odd parent whenever possible. Compare the two
clipped sums and decode the past from ternary digits.

***

**One function of a state estimates variation on every segment.**

## A finite comparison

Write $T(2v)=v$, $T(2v+1)=3v+2$, $x_i=T^i x_0$ for $x_0$ a
positive integer. Put $w_i=x_i\bmod2$, $a=\log_3 2$, $r=1-a$ and
$c=2a-1$. Start with $s_0=0$ and set
$$
 v_i=s_{i-1}+w_{i-1}-a,\quad u_i=(v_i-1)_+,\quad
 l_i=(-v_i)_+,\quad s_i=v_i-u_i+l_i\qquad(1\le i\le N).
$$
Write $P=\sum u_i$, $L=\sum l_i$. Equivalently $P$ is the
maximum sum of $(J-ah-1)_+$ on disjoint intervals of departures
in $[0,N)$, where $J$ counts the odd inputs in an interval of
length $h$.

For a positive integer $y$ let $S(y)$ and $W(y)$ be the largest
final buffer and last upper loss, respectively, over finite
histories ending at $y$ with initial buffer zero. Both maxima
exist. They can be computed using $O(\log(2y))$ parent steps.
Each fixed depth approximation from zero depends only on finitely
many ternary digits of $y$.

For every segment, even with repetitions, put $Q=\sum_{i=1}^N W(x_i)$.
Then
$$
                 P\le Q\le P+1+\frac{2r}{c}L.                 \tag{1}
$$
The constants are sharp. The upper bound is attained for every
$R\ge0$ on $(11100)^R111$ with $x_0\equiv-1\bmod27$.
A positive $W(x_i)$ need not mean that the actual history
has a positive upper loss there.

## Equivalent conditions

Fix one path of distinct positive states. Take **any** sequence of
deadlines $N\to\infty$. The following hold together or fail together
on that sequence.

1. $P=o(N)$.
2. $Q=o(N)$.
3. The number $F$ of dates $1\le i\le N$ with $W(x_i)>0$ is $o(N)$.
4. The maximum number of disjoint departure intervals
   $[s,s+h)\subseteq[0,N)$ with $h\ge1$, $h^7\le s^2$ and
   $x_{s+h}>3x_s$ is $o(N)$.
5. For every fixed $\ell\ge1$, all but $o(N)$ dates have $x_i$
   in the following set $\mathcal R_\ell$ modulo $3^\ell$.

To define $\mathcal R_\ell$, put $b=\lceil\ell/a\rceil$. Form
words with prefix counts $\lceil ja-z\rceil$ for $0\le j\le b$,
varying $0<z<1$ away from breakpoints. For each word compose the
shortcut branches in order. The resulting affine function is
constant modulo $3^\ell$ since the word contains at least $\ell$
ones and two is invertible there. Take all these residues.
Condition 5 asks only for concentration on this set.

## Joint frequencies

Under the equivalent conditions, for any fixed $k\ge0,\ell\ge1$
exactly $D=k+\lceil\ell/a\rceil$ classes modulo $2^k3^\ell$
have positive limiting frequency along the same deadlines.
Their masses are the circular gaps of
$\{\{ja\}:0\le j<D\}$, counted with multiplicity.
This permits visits of frequency zero to other classes.

## Comparison and scope

[[theory/g2_divergence/div/L13910_low_visits_and_short_rises/_index|L13910]]
counts visits below a height using disjoint minimal violations of
the parity ceiling. Here the comparison is with a sum evaluated
at individual integers, with no height cutoff. The proof is
elementary. It gives no bound forcing sublinear or linear
variation on a fixed escape.

## How to verify

Check the competing even parent modulo nine and the equality
examples by parity lifting. For the converse in condition 5, use
a fixed finite incoming depth before passing to long segments.
In the joint frequency count, the earliest of the $b$ past bits
is discarded only after checking what its removal does to the last
$\ell$ odd positions.

## Roadmap

The characterizations leave sublinear upward variation open.
