---
name: theory/models_computation/tao_power_rate/L14406_width_for_maximizing_inverse_arrivals
desc: |
  At terminals weighted by nine to the maximum odd count,
  the width needed for success tending to one exceeds
  n/sqrt(ln n) by a diverging factor. This holds for lists
  indexed by count and separately for sorting the whole row
  with any ties. A loss can cost a positive fraction of n.
  The comparison on uniform units is for fixed tolerances.
tags: []
sources: []
id: L14406
statement: |
  For positive shortcut T let h_n(y) be the maximum number of
  odd departures among all arrivals T^n x=y. The deficit of
  an arrival is h_n(y) minus its number of odd departures.
  At depth m and count j a policy fixed before sampling lists
  at most B words using only n,m,j,y mod 3^(j+r) and independent
  coins. An arrival survives if every suffix is listed.
  Separately, global sorting expands every legal inverse parent
  from the retained row starting at y and keeps the B highest
  odd counts or all if fewer. Ties have full information.
  Use integers n,B>=1 and r>=0. Put W=B 3^r, V(t)=t sqrt(ln(2t)),
  delta=2^-18 and F=min(1,n/V(B)).
  On 1<=y<=3^n with probabilities proportional to 9^(h_n(y)),
  all arrivals of deficit <=delta n share their last ceil(n/2)
  bits except with probability O(exp(-c ln^2 n)). For each
  policy the chance of retaining at least one such arrival is at
  most exp(-c n/V(W))+O(exp(-c ln^2 n)). At r=0 one policy
  keeps all optima except with probability O(F). The same
  holds for global sorting simultaneously over all ties.
  For polynomially bounded B the least failure probability
  over policies at r=0 for retaining at least one arrival of
  deficit <=delta n is of order F. For global sorting let Delta be
  the minimum deficit over survivors and all tie choices.
  For polynomially bounded B, Pr(Delta>delta n) and E[Delta]/n
  are both of order F. For arbitrary widths E[Delta] tends to
  zero iff V(B)/n^2 tends to infinity. For lists at r=0
  and separately for global sorting, retaining
  one optimum with probability tending to one is possible
  iff V(B)/n tends to infinity. Then all optima can be kept
  with probability tending to one. For V(B)=o(n) even success
  within delta n tends to zero in both models at r=0.
  For y uniform on 1..3^n prime to three, each policy for lists
  retains at least one arrival of deficit <=epsilon n with probability
  O(exp(-c epsilon n)) when epsilon>0 is sufficiently small
  and fixed, W<=exp(c/sqrt(epsilon)) and n large enough
  depending on epsilon. Here c>0 is absolute.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14106, L14178, L14397]
created: 2026-12-23T02:50:41Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14406_width_for_maximizing_inverse_arrivals

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14406_width_for_maximizing_inverse_arrivals/_proof|_proof]]: Compare the final half of a winning word with independent
bits. Bound changes of cumulative counts to extend this
comparison to near winners. Use first crossings to test
lists, and groups of competing paths to force a strict
loss under global sorting.

***

**Repeatedly sorting inverse arrivals can lose a linear number
of odd steps even when it usually keeps every optimum.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. At a
terminal $y$ consider every arrival $T^n x=y$, allowing repeats.
Its word records the departure parities in chronological order.
Write $h_n(y)$ for the greatest possible number of ones. An
arrival with $j$ ones has deficit $h_n(y)-j$. A winner has
deficit zero.

Fix integers $n,B\ge1$ and $r\ge0$. Consider two rules.

* For **lists by count**, choose a policy before sampling $y$.
  For each $1\le m\le n$ and $0\le j\le m$ it lists at most
  $B$ length-$m$ words of count $j$. It may use only $n,m,j$,
  $y\bmod 3^{j+r}$ and independent coins, with unlimited
  computation. A word survives if each suffix is on its list.
  Bounds for arbitrary policies apply to each one individually.
* For **global sorting**, start with the empty word at $y$.
  At each inverse depth expand every legal parent of every
  retained path. Keep the $B$ paths of highest count across
  this whole row, or all if fewer. Ties may use the full
  terminal and all future possibilities. Let $\Delta$ be the
  smallest final deficit attainable over all choices of ties.

Put
$$
 W=B3^r,\qquad V(t)=t\sqrt{\ln(2t)},\qquad
 F=\min(1,n/V(B)),\qquad \delta=2^{-18}.
$$
Use absolute positive constants, allowing $c$ to decrease.

### The weighted period

Give $1\le y\le 3^n$ probability proportional to $9^{h_n(y)}$.
Except with probability $O(\exp(-c\ln^2 n))$, all arrivals
within $\delta n$ of the maximum share their last $\lceil n/2\rceil$
bits. For every policy for lists by count the probability
of retaining at least one such arrival is at most
$$
              e^{-cn/V(W)}+O(\exp(-c\ln^2 n)).                 \tag{1}
$$

At $r=0$ a single policy keeps all winners except with
probability $O(F)$. Global sorting keeps all winners for
every choice of ties outside a set of probability $O(F)$.

For each fixed $a>0$ and $1\le B\le n^a$ the least probability
over policies at $r=0$ of losing every arrival within $\delta n$
of the maximum has order $F$. For the same range of widths,
$$
          \Pr(\Delta>\delta n)\asymp
                \frac{\mathbb E\Delta}{n}\asymp F.              \tag{2}
$$
The threshold for sufficiently large $n$ may depend on $a$.
For arbitrary width sequences $\mathbb E\Delta\to0$ if and
only if $V(B)/n^2\to\infty$.

Thus for lists at $r=0$ and separately for global sorting, the
following are equivalent along any sequence of widths.

1. $V(B)/n\to\infty$.
2. It is possible to retain all winners with probability
   tending to one.
3. It is possible to retain one winner with probability
   tending to one.
4. It is possible to retain at least one arrival within
   $\delta n$ of the maximum with probability tending to one.

If $V(B)=o(n)$ the probability in item 4 tends to zero even
with the best choices.

### Uniform terminals prime to three

Now choose $y$ uniformly in $[1,3^n]$ subject to $3\nmid y$.
For every sufficiently small **fixed** $\epsilon>0$, all
sufficiently large $n$ depending on $\epsilon$, and
$W\le\exp(c/\sqrt\epsilon)$, every policy for lists by count
satisfies
$$
 \Pr(\text{some survivor has deficit at most }\epsilon n)
                      \ll e^{-c\epsilon n}.                    \tag{3}
$$

## What it says

In (2) the width $B=n$ keeps every winner with high probability,
yet the expected deficit even with the best ties has order
$n/\sqrt{\ln n}$. A failed search can lose every close
alternative at the same cut.

The two terminal laws emphasize different counts. Under the
weighted law $h_n(y)\ge7n/10$ except with exponentially small
probability. Under the uniform law in (3) this event itself
has exponentially small probability.

## What it does not give

Equation (3) gives no comparison with the true maximum at
growing widths or shrinking tolerances. It concerns lists
by count. Equation (1) gives no matching construction using
extra trits. The results do not bound the time needed by a
general algorithm or the deficit at a prescribed terminal.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_index|L14106]]
controls when the class of a random word stops acquiring
members.
[[theory/models_computation/tao_power_rate/L14397_class_size_and_rank_on_all_terminal_lifts/_index|L14397]]
bounds the rank at one length, including ties.
[[theory/models_computation/pair_trace/L14109_ordinary_intervals_for_inverse_maxima/_index|L14109]]
compares averages of powers of four and five on intervals.
Here repeated tests in reverse order give a necessary width
at weight nine. The proof for global sorting forces strictly
better paths even when ties can see every terminal digit.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library pages for inverse
lists, list width, global sorting, near winners, beam search,
beam width and trimming by count. No outside literature
search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. The statements and
arguments come from work on list width and count loss in
inverse searches. Two Astra readers independent of the source
and this presentation examined the list comparison. One
also examined global sorting and the common suffix argument.
The [proof](_proof.md) derives both obstructions and the
transfer to near winners. It uses the following tier 0 inputs
without rederiving them. No independent verification record
is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14106_finite_classes_at_the_critical_count/_index|L14106, proof §§1 and 3]]
supplies compatibility, class stabilization and the weighted
normalizer.
[[theory/models_computation/tao_power_rate/L14397_class_size_and_rank_on_all_terminal_lifts/_index|L14397]]
bounds the offset in proof §2 and the rank on every compatible lift.
[[theory/models_computation/tao_power_rate/L14178_optimal_fraction_of_odd_inverse_moves/_index|L14178]]
gives a common length guarantee at every positive terminal
prime to three for each fixed fraction below the entropy root.

## How to verify

Check the total weight of the best prefixes for one fixed
suffix. In the common suffix argument count all completions
of the erased prefix. In the global argument charge failures
of rank protection at deterministic depths and reveal the
continuation only after selecting a crossing. For (3) check
where the threshold on $n$ starts to depend on $\epsilon$.

## Roadmap

The weighted threshold determines when success tends to one.
It does not give a limiting success curve at a fixed multiple
of $n/\sqrt{\ln n}$.
