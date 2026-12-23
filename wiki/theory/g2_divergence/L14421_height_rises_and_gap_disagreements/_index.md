---
name: theory/g2_divergence/L14421_height_rises_and_gap_disagreements
desc: |
  Bound the number of dyadic ranges of odd return lengths
  allowing few rises of the binary height of 3y+1. The same
  ranges cover all eligible starts and least integer laps.
  On a rational lap, few disagreements of cumulative gaps
  force a large denominator in the difference of the sites.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), Theorem 2.3.
- Rhin, Approximants de Padé et mesures effectives d'irrationalité (1987), Proposition, p. 160, display (7).
id: L14421
statement: |
  Assume Evertse and Ferretti, Theorem 2.3, through L14203.
  For cycles also use the irrationality estimate of L328 from
  Rhin's Proposition (7). Logs are binary. Put g(y)=v_2(3y+1)
  and S(y)=(3y+1)/2^g(y) on positive odd rationals (odd numerator
  and denominator in lowest terms).
  (1) On positive odd integers y_i=S^i(y_0), put
  a_i=ceil(log(3y_i+1)), U_p=#{0<=i<p : a_(i+1)>a_i}.
  For each real K>=1 the number of integers j>=0 for which
  some integer p in [2^j,2^(j+1)) admits U_p<=sqrt(Kp) is at
  most 2^(C K) with C absolute, taking the union over segments
  with y_0,...,y_(p-1) distinct and a_0<=sqrt(Kp) and over
  full laps of least odd period p including closure.
  (2) For every delta>0 there are c_delta>0 and a set of
  indices with O_delta(J^delta) members in [0,J) for all
  integers J>=1, outside which U_p>=c_delta sqrt(p log log p)
  for all p>=4 in the corresponding ranges and both classes,
  imposing a_0<=sqrt(p) on the segments only.
  (3) For any two distinct odd sites u,v on a positive rational
  cycle of least odd period p, let q be the reduced denominator
  of u-v. Write P_i,Q_i for the sums of the first i gaps from
  u,v respectively. For fixed A>0, if P_i!=Q_i for at most
  A log p indices 1<=i<p, then log q>=p 2^(-C_A log p/log log p)
  for all sufficiently large p, with C_A and the threshold
  depending only on A. [map: positive odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L328, L14203]
created: 2026-12-23T03:03:53Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14421_height_rises_and_gap_disagreements

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14421_height_rises_and_gap_disagreements/_proof|_proof]]: Compare cumulative gaps at a short shift. Combine all
errors crossing a run boundary before counting the scales
of nonzero partial sums. On a rational lap choose an
agreeing cut where the difference is small in absolute value.

***

**A single set of exceptional length ranges covers every eligible
integer segment and every least integer lap with few height rises.**

## Statement

Write $\log=\log_2$ and $\theta=\log 3$. On positive rationals
with odd numerator and denominator in lowest terms, set
$$
 g(y)=v_2(3y+1),\qquad S(y)=2^{-g(y)}(3y+1).
$$
Use the interval assertion of Evertse and Ferretti, Theorem 2.3,
through L14203. For cycles use also the irrationality bound of
L328 from Rhin's Proposition (7).

**Integer segments and laps.** For a positive odd integer $y_0$
write $y_i=S^i(y_0)$. For $p\ge1$ put
$$
 a_i=\lceil\log(3y_i+1)\rceil,\qquad
 U_p=\#\{0\le i<p\mid a_{i+1}>a_i\}.
$$
Fix any real $K\ge1$. Consider the union of two classes.

- The $p$ departing sites $y_0,\ldots,y_{p-1}$ are distinct
  and $a_0\le\sqrt{Kp}$. The output $y_p$ may repeat.
- The starting site has least period $p$ under $S$. Count the
  closing change, with no restriction on $a_0$.

For $I_j=[2^j,2^{j+1})$ and integers $j\ge0$, uniformly in $K$,
$$
 \#\{j\mid \text{some eligible segment or lap of length }
          p\in I_j\text{ has }U_p\le\sqrt{Kp}\}
 \le 2^{O(K)}.                                                   \tag{1}
$$
The constant in the exponent is absolute.

For every $\delta>0$ there is a set $E_\delta$ of indices
with $\#(E_\delta\cap[0,J))=O_\delta(J^\delta)$ for every
integer $J\ge1$. For $j\notin E_\delta$ and $p\in I_j$, $p\ge4$,
both classes satisfy
$$
                 U_p\gg_\delta\sqrt{p\log\log p},                \tag{2}
$$
where the first class now requires $a_0\le\sqrt p$.

**Rational laps.** Take two distinct odd sites $u,v$ on one
positive rational cycle of least odd period $p$. Let $P_i,Q_i$
be the sums of the first $i$ gaps from $u,v$, respectively, and
let $q$ be the positive denominator of $u-v$ in lowest terms.
For every fixed $A>0$, uniformly as $p\to\infty$,
$$
 \#\{1\le i<p\mid P_i\ne Q_i\}\le A\log p
 \quad\Longrightarrow\quad
 \log q\ge p\,2^{-O_A(\log p/\log\log p)}.                        \tag{3}
$$

## What it says

Each rise is by one, so (2) also bounds the number of changes
of $a_i\bmod 2$ from below. Every fixed escaping orbit qualifies
once $p\ge a_0^2$. The exceptional indices are common even when
the start varies with $p$.

Both estimates compare the dates of odd departures. In (1) one
shift compares two pieces of the same path. A single change of
level can affect a whole interval of dates, which the proof
handles with one integer coefficient. In (3) the comparison is
between two rotations. The denominator after subtraction can
lose an exponentially large factor, as the example in the proof
shows.

## What it does not give

The bound counts ranges without locating them. In (2) sparsity
refers to the indices $j$. The exceptional ranges could contain
the least periods of all additional integer cycles. The rational
estimate requires few disagreements and gives no restriction
of this form for arbitrary pairs of rotations.

## Comparison

[[theory/g2_divergence/L14348_terminal_height_and_odd_gap_errors/_index|L14348]]
gives a qualitative bound beyond the square root for wrong gap
predictions at one translated cut.
[[theory/g2_divergence/L14349_rotation_offsets_from_crossings/_index|L14349]]
studies crossing frequencies under sublinear variation on a
fixed escape. For integer $y$ the level used here is
$1+\lfloor\log y+\theta\rfloor$ since $3y$ is never a power
of two. Thus (1) counts upward crossings at one particular cut.
L14203(4) counts individual disagreements of two paths. Grouping
the disagreements at a boundary gives (1) even when their
individual count is large.

[[theory/g2_divergence/L14026_aligning_shortcut_parities/_index|L14026(3)]]
controls parity edits on rational cycles in terms of the common
site denominator. Estimate (3) uses the reduced denominator
of the difference for the specified pair.

## Standing

Author-recorded at tier 0 on the stated inputs. The arguments
come from working notes on changes of level and cumulative gaps.
Two separate readers (Astra) checked the level argument, including
the reduction to odd returns. A separate reader (Astra) checked
the rational application. These readers were distinct from the
card author. Independence from the original writers is not
assumed. The card author derived the window and grouping bounds,
the change of starting cut on a lap and the cancellation example.
The cited input estimates are taken as given.

**Dependency roles.**
[[theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/_index|L14203]]
at tier 0 supplies the scale count in its proof (7) for (1)
and the reduced difference bound in its statement (1) for (3).
Both use the interval assertion of
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_2_3|Evertse and Ferretti, Theorem 2.3]]
over the rationals in dimension $\ell\ge2$ with $R=2\ell$,
$\delta=1/(256\ell)$ and weights supported at infinity,
two and three. For length $N$ in the scale count the
twisted height parameter is $2^{64N}$.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
at tier 1 bounds the distance of $p\theta$ to the total lap
duration $H$. It controls the least integer site in (1) and
the factor $(1-3^p/2^H)^{-1}$ in (3), using
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's Proposition (7)]].
The library records both source statements as checked.
Their proofs are assumed.

## How to verify

In the [proof](_proof.md), check that only distinct departing
sites enter the window. Count comparisons across runs by their
total length and those inside runs by their number. Check every
retained partial sum before applying the scale count. For (3)
verify that the chosen reset preserves both the denominator and
the number of discrepant cuts. All calculations are symbolic.

## Roadmap

To obtain (2) at every sufficiently large length one would
need control within the exceptional ranges. Neither bound
excludes an additional cycle or escape.
