---
name: theory/g2_divergence/L14541_gain_on_paths_with_few_even_steps/_proof
desc: |
  Charge intervals between equal displacements by their final
  ternary valuation. Remove long runs by the same argument and
  pass to limiting intervals. Interpolate the normalized word
  weights to bound the discarded mass.
tags: []
sources: []
created: 2026-12-24T05:45:16Z
updated: 2026-12-24T05:45:16Z
---

# theory/g2_divergence/L14541_gain_on_paths_with_few_even_steps/_proof

***

For [[theory/g2_divergence/L14541_gain_on_paths_with_few_even_steps/_index|L14541]]
use binary logarithms and the notation of the statement.
The deterministic argument uses the score estimates of L14512
and the finite-place rational Subspace Theorem through L13851.
The last section uses only the deterministic result and L14511.

## 1. Complete runs and drops

If the simultaneous claims (2) and (3) fail, take a sequence
of counterexamples with $C_0,C_1\to\infty$ and
$\lambda,\rho,\tau,c\to0$ through positive values. Thus
$H_0+e=o(m)$, $m=o(n)$ and $m\to\infty$. A rise in one odd
step adds $g$ to $H$. An even step decreases $H$ by at most
one. Through the whole segment,
$$
                   H_0+gi-se\le H_i\le H_0+gi .
$$
Hence $H_i=gi+o(m)$ uniformly for $i=O_b(m)$. Near the
window all states are above 32 and all tests fit, even for
starts through $bm+3e+2$, since each lookahead is $O_b(m)$.

By [[theory/g2_divergence/L14512_gain_on_unmatched_drops/_proof|L14512, Section 1]],
a kept date is odd, each skip scores at most $-2$ and a drop
scores at most zero. Thus on either a skip or a drop with
$q$ odd and $d$ even departures we have $q\le3d/2$. Initial
skips, complete drops and any unfinished last drop cost
$O(e+1)$ dates altogether. Indeed consecutive skips take at
most $5e/2$ steps, so the lookahead just verified reaches
the next boundary even at the right cut. The number of
complete rises is $(b-1)m-O(e+1)$. There are at most $e$
complete drops.

For a drop from $i$ to $j$ with these counts,
$$
 \begin{aligned}
 2^{q+d}(x_j+1)&=3^q(x_i+1)+F,\\
                   0&<F<3^q2^d .
 \end{aligned}
$$
Each even step with $u$ earlier even and $v$ earlier odd
steps on that drop contributes $2^u(2/3)^v$ to $F/3^q$.
Summing over $0\le u<d$ gives the strict upper bound.

With $r$ preceding rises, $B_i\ge sr$. If $sr>d$, then
$s v_3(F)\le\log F<sq+d<sq+B_i$. Hence $B_j<sq+d$.
As $H_i-H_j\le d$, and the cap suffices if $sr\le d$,
$$
                    0\le sr-a_i\le(3s/2+2)d .               \tag{5}
$$
The total loss in (5) is $O(e)$. Removing drops with
$a_i<(s-\epsilon)r$ costs $O(e/\epsilon)$ rises. Removing
those with $r<\tau m/(1+e)$ costs at most $\tau m$ rises.
Both costs are $o(m)$.

## 2. Intervals charged to displacements

Take one witness per matched date in
$[m-\lambda m,bm+\lambda m]$. Write $J_t$ for the number of
odd departures before shortcut date $t$. For a label $(u,v)$
at $t$ define its displacement to be
$$
                      2^t3^{-J_t}(x_t-v/u).
$$
Move any even date forward $h$ halvings to the next odd date,
replacing $u$ by $2^h u$ and keeping $v$. The displacement
and residual $u x_t-v$ are unchanged. Since $h\le e$, all
labels still have $\log(u+|v|)=o(m)$.

At any bounded nonempty selection with pairwise distinct
displacements the sum of $B_P$ of the residuals is at most
$$
                          gbm+o(m).                           \tag{6}
$$
Indeed apply
[[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|L13851, odd returns]]
with scale $m$, using only the prefix through the last selected
odd date. Its return index is $J_t$ and its cumulative gap is
$t$ at every moved date $t$. These indices are $O_b(m)$.
The first height is at most $H_0+gt_{\rm first}$. Each later
height minus the intervening minimum on odd dates is at most
$g$ times the elapsed shortcut duration. The last date is at
most $bm+o(m)$. This proves (6), also allowing tied dates.
Every moved witness contributes at least $\eta(g-o(1))m$.
Selecting a fixed integer greater than $b/\eta$ shows that
there are only boundedly many distinct displacements.

Keep the first and last moved witness of each displacement.
We may add both endpoints of any bounded number of runs of
consecutive rises, with label $(1,-1)$. The endpoints are
odd boundaries with identical displacements within each run,
since $x_t+1$ is multiplied by $3/2$ on every rise. Regroup
by displacement. For first and last dates $l,t$ in one group,
with labels $(u,v),(u',v')$, equality gives
$$
 \begin{aligned}
 v_3(u'x_t-v')&=J_t-J_l+v_3(u x_l-v)\\
              &\quad+v_3(u')-v_3(u).
 \end{aligned}
$$
The last charge is at least $s(t-l)-o(m)$ since at most $e$
departures are even. Apply (6) once to the last entries.
The union of the matched spans and the added runs has length
at most
$$
                         gbm/s+o(m).                          \tag{7}
$$
Regrouping can only enlarge the covering intervals. The error
in (7) is for each fixed bound on the number of added runs.

Assign every nonempty run preceding a complete drop that
fails the neighborhood test to one witnessing displacement
within the prescribed distance before moving its date. For
each displacement add its first and last assigned runs to
the list above. Add also the final run without a complete
drop if present. The matched span for each class reaches
within $\lambda m+e$ of both extreme runs. Their union with
the span therefore covers the intervening runs except for
gaps of total length at most $2(\lambda m+e)$ per class.
Thus at most $gbm/s+o(m)$ rises are lost. Section 1 leaves
gain at least
$$
                  s(b-1)m-gbm-o(m)=(b-s)m-o(m).
$$
Disjointness of the runs gives the upper bound in (2).

## 3. An interval with nearly full gain

Divide all dates by $m$. Pass to a subsequence on which
the bounded number of matched spans is fixed and their
endpoints converge. Keep singleton limits. List all maximal
nonempty runs of rise edges by decreasing length, including
a possible final run. Break ties by date and pad the list
with degenerate intervals at 1. By diagonal selection each
rank has limiting endpoints. Keep the limiting runs of
positive length.

For every fixed $k$ the limiting matched spans together with
the first $k$ ranked limits have union of measure at most
$gb/s$, by (7) and continuity of finite union length. By
increasing union the complement $E$ of all these spans and
runs in $[1,b]$ has measure at least
$$
                          (b-s)/s>0 .
$$
Choose a finite truncation for which the complement differs
from $E$ by measure less than $\xi |E|/(20s)$. One of its
finitely many complementary intervals has proportion outside
$E$ less than $\xi/(20s)$. Its closed middle half $I_0$ is
strictly inside $(1,b)$, disjoint from all matched spans
and satisfies
$$
                   |I_0\setminus E|<\xi |I_0|/(10s).
$$
Round $mI_0$ inwards to $I$. Its length $W$ has
$W/m\to |I_0|>0$, so $W\ge cm$ eventually on our sequence.
The distance from $I_0$ to the finitely many limiting matched
spans is positive if there are any. The move to odd dates
costs $o(m)$, and every possible witness in the collar was
included. Thus the entire collar of width $\lambda m$ is
free of matches eventually.

Put $a=\xi/(20s)$. Runs of length at least $aW$ occupy only
a bounded initial list of ranks by disjointness. Their total
intersection length with $I$ is at most $\xi W/(10s)+o(m)$
by the limiting intervals. Each remaining run has length
below $aW<\xi W$. At most two pieces consisting of a run
and the following drop can straddle the endpoints, costing
at most $2aW$ remaining rises. The final run, if it meets
$I$, extends beyond the right endpoint since the last
boundary is at $bm-O(e+1)$, and uses the same allowance.
All other losses from Section 1 are $o(m)$. The remaining
gain inside $I$ is at least
$$
                   sW-\xi W/10-2saW-o(m)>(s-\xi)W .
$$
This proves (3) on the same sequence as (2), contradicting
failure of the simultaneous bounds.

## 4. Normalized mass after terminal deletion

First ignore deletions. Put $U$ for odd return. By
[[theory/g2_divergence/L14511_inverse_moments_after_terminal_deletion/_proof|L14511, Section 1, (1) and (2)]],
each word decodes to a distinct odd source at this depth.
Its normalized weight at order $p$ is
$$
 \begin{aligned}
 w_p(x)&=2^{-p h_n(x)-(s-p)e},\\
 h_n(x)&=\log U^n x-gn+e\ge\log x .
 \end{aligned}
$$
For $1<p<s$ take $0<\nu<\min(p-1,s-p)$. As
$H_0\le1+\log x$,
$$
          \sum_x w_p(x)2^{\nu D}
              \le 2^{2\nu}\sum_{x\ge1} x^{-p+\nu}<\infty ,
$$
uniformly in depth. For $g<p\le1$ choose $g<p_0<p$ and
$1<p_1<s$. The full sums at $p_0$ are uniformly bounded by
[[theory/g2_divergence/L14511_inverse_moments_after_terminal_deletion/_proof|L14511, Section 3, last mark estimate]].
Write $p=(1-t)p_0+tp_1$ with $0<t<1$. The logarithm of
$w_p(x)$ is affine in $p$. Hölder's inequality between
the untilted sum at $p_0$ and the tilted one at $p_1$ gives
the same uniform bound at $p$ with tilt $t\nu_1>0$, where
$\nu_1$ is the tilt at $p_1$.

Any original deletion preserves this upper bound. By the
deterministic result the only further losses have $D>n/K$.
This proves (4) with the positive tilt divided by $K$.
For all large $n$, $K>2C_0C_1b$ ensures that the interval
of eligible scales contains an integer whenever $D\le n/K$.
The strict root test is unchanged by an exponentially small
nonnegative difference. Apply
[[theory/g2_divergence/L14511_inverse_moments_after_terminal_deletion/_index|L14511(a)]]
with sublinear deletions and bounded successive sampling
ratios to obtain the claimed equivalence.
