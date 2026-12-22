---
name: theory/g2_divergence/L14076_merger_mass_and_first_meetings/_proof
desc: |
  Admit translated shells at logarithmic dates. Charge each
  merger to the decrease of a concave power sum.
tags: []
sources: []
created: 2026-12-17T20:19:26Z
updated: 2026-12-17T20:19:26Z
---

# theory/g2_divergence/L14076_merger_mass_and_first_meetings/_proof

***

We prove the [[theory/g2_divergence/L14076_merger_mass_and_first_meetings/_index|two power sum estimates]].

## The common estimate

Put $a=.90679804$. All logarithms are binary. Use either the
shortcut $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers or odd
return $S(w)=\operatorname{oddpart}(Tw)$ on positive odds.
Keep recording after any visit to one unless deletion is specified.
Let $J_i$ count odd departures before shortcut date $i$.

For every $\epsilon>0$ take the integer $A$ of
[[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|L14043]]
with zero corrections. On any interval of $V$ consecutive
integers, $V\ge2$ dyadic, take $n=A\log V$. Write $M$ for the
multiplicities of the records $(J_n,T^n w)$ of positive starts.
Then
$$
                 \sum M^a\ll_\epsilon V^{a+\epsilon}.            \tag{1}
$$
Restriction to any subset can only decrease the left side.
For odd starts a record also determines $S^n w$. Indeed the
odd part of $T^n w$ is $S^{J_n}w$, including when $n$ lies
inside a run of halvings. Continue for $n-J_n$ odd returns.

Fix $s>1$, $p>a/s$ and put $q=\min(p,a)$. Take
$0<\epsilon<sq-a$. Split the starts into shells
$$
                  V/4\le 1+|w-x|<V/2,\qquad V=4,8,16,\ldots
$$
for any real $x$. Each fits in an interval of length $V$.
Weights at most $(1+|w-x|)^{-s}$ have uniformly bounded total.
It suffices to prove the power bounds at $q$, since the total
also bounds each mass. Combining groups never increases a sum
of $q$ powers.

## Mergers and deletions

At date $n$ on the chosen clock, admit each shell at its
actual surviving positions. This means computing its full
trajectory with the stated deletion sets and including its
mass only from that date onward. The increase in the sum of
$q$ powers of site masses is at most
$$
          (4/V)^{sq}\sum M^q\ll V^{a+\epsilon-sq}              \tag{2}
$$
by (1), since $M^q\le M^a$ for integer multiplicities.
Survivors of the same record occupy one site. The bound sums
over shells.

Let $D'_h$ use only the admitted population in the step from
$h$ to $h+1$. At a surviving output let $b>0$ be a largest
incoming site mass and $c_i$ the others. Concavity gives
$$
       (b+\sum_i c_i)^q-b^q\le q b^{q-1}\sum_i c_i
                             \le q\sum_i c_i^q.
$$
At deleted outputs the whole incoming power sum disappears.
Thus before the new admissions the power sum drops by at least
$(1-q)(D'_h)^q$. Summing and using (2) bounds $\sum_h(D'_h)^q$.

Adding mass increases total minus largest by between zero and
the mass added, even if the largest changes. The same is true
of deletion. Hence
$$
 0\le D_h-D'_h\ll_s \sum_{V>2^{h/A}} V^{1-s}
          \ll_s 2^{-(s-1)h/A}
$$
with dyadic $V$. The $q$ powers of this error sum as well.
This proves the asserted bound for $D_h$. A rise of the peak
costs at most the secondary mass at a new winner. Any fall
requires deletion of every old winner. Summable nonzero
populations attain their maxima, so this proves the peak bound
including ties and extinction.

For equal-date first meetings with a fixed path delete its
current site at each date, charging any initial overlap
separately. The entire first meeting mass of the next date
is part of $D_h$.

## Two clocks and a meeting site

Allow any fixed subset of the labels
$$
       (i,j,J_i(w),J_j(v),z),\qquad T^i w=T^j v=z.
$$
On each pair of starts select the lexicographically first
$(i,j)$ giving an allowed label, if any. On odd starts
requiring odd $z$ gives the odd-clock rule, since odd visits
occur in order with indices $J_i,J_j$. The dates $i,j$ still
give the total halving counts.

Use shells of widths $V,W$ and records at dates
$n=A\log V,m=A\log W$ with multiplicities $M,N$ respectively.
Write $H_\lambda$ for the number of pairs in the rectangle
selecting label $\lambda$. We show
$$
 \sum_\lambda H_\lambda^a
      \ll_\epsilon (1+n+m)^4(VW)^{a+\epsilon}.                \tag{3}
$$
Split by the two dates relative to $n,m$.

* If $i\ge n,j\ge m$, each pair of records determines one
  selected label on the suffixes if any qualifies. Its cost
  is at most $(MN)^a$.
* If $i<n,j\ge m$, fix both records and guess $i,J_i(w)$.
  The site $z$ belongs to the second suffix and maps to
  $T^n w$ after $d=n-i$ steps. At most $d+1$ sites on any
  one orbit map to a given site at this lag. For a nonperiodic
  image there is at most one. For a periodic image allow the
  last $d$ transient sites and one cycle site. For each $z$
  take the least allowed $j\ge m$ on the second suffix.
  These possibilities cost $O((1+n)^3)(MN)^a$. When
  $i\ge n,j<m$, guess $j,J_j(v)$ and minimize $i$ on the
  first suffix. The same argument costs $O((1+m)^3)(MN)^a$.
  Sum over record pairs by (1).
* If $i<n,j<m$, fix the two dates and two counts. Write
  $L_z,R_z$ for the numbers on the two sides reaching $z$
  with these data. At most $L_z R_z$ pairs are selected there.
  Since $2a>1$, Cauchy's inequality gives
  $$
    \sum_z (L_zR_z)^a
        \le \left(\sum_z L_z^{2a}\sum_z R_z^{2a}\right)^{1/2}
        \le (VW)^a .
  $$
  There are at most $(1+n+m)^4$ choices of data.

This proves (3). For any joint weights bounded by the product
of the two envelopes, the rectangle therefore costs at most
$$
         O_{s,p}((1+n+m)^4 (VW)^{a+\epsilon-sq})
$$
in the sum of $q$ powers, using $H_\lambda^q\le H_\lambda^a$.
Sum over both dyadic widths. Pairs with no meeting can be
grouped in one additional cell at bounded cost.

## Recording the distribution of gaps

On odd starts and odd meetings, after selection one may refine the
labels by the two histograms of consecutive $r$-tuples of gaps up
to the meeting, for any fixed $r\ge1$. Use overlapping blocks and
record their multiplicities. A gap counts shortcut steps from one
odd site to the next.

On the first side, the completed gaps up to $\min(i,n)$ have sum
at most $n$. All their consecutive $r$-tuples together have entry
sum at most $rn$. There are at most $\sqrt n$ tuples with entries
at most $n^{1/(2r)}$, so their counts take $O_r(\sqrt n\log(n+2))$
bits. List the remaining tuples with repetitions. There are at most
$rn^{1-1/(2r)}$ of them and each takes $O_r(\log(n+2))$ bits.
Thus the full histogram takes $o_r(n)$ bits. If $i>n$, keep also
the last at most $r$ completed gaps and the elapsed length of any
unfinished gap at $n$. The remaining gaps up to $i$ are determined
from $T^n w$ and these data. The analogous cost on the second side
is $o_r(m)$. In the early cases the short side only uses gaps
completed by the meeting. Hence each estimate in (3) loses at
most a factor $2^{o_r(n)+o_r(m)}$, absorbed by the strict exponent
margin.

## Why the grouping matters

Take the odd clock with no deletions and masses $w^{-s}$.
For each odd $y>1$ prime to three, two values
$(2^r y-1)/3$, $1\le r\le6$, are odd parents prime to three.
Use residues $2^r y=4,7\bmod9$ since two generates the units.
Continue backwards $h$ more times on each branch. Each step
enlarges by at most $64/3$. Thus two incoming masses at the
step from $h$ to $h+1$ are each at least
$((64/3)^{h+1}y)^{-s}$. For $sp\le1$ the sum over outputs of
even one such secondary mass to power $p$ diverges at every
fixed date. For $sp>1$ the initial sum of powers is already
finite for some exponent in $(1/s,1)$ no greater than $p$.
The concavity argument then pays for the individual secondary
and deleted powers summed over all dates.

## Changes at sparse odd inputs

Let $F$ agree with $T$ except for arbitrary positive outputs
at odd sites in $E$. Suppose each interval of $V$ consecutive
integers contains $O_\delta(V^\delta)$ members of $E$ for
every $\delta>0$. Then (1) holds for $F$ as well. Unchanged
prefixes through $n$ have the literal estimate. At first
contact with $E$ at $i<n$, fix $i$ and prior odd count $j$.
The contact site has the form
$$
        3^j 2^{-i} w + b,\qquad 0\le b\le (3/2)^i-1 .
$$
The upper bound follows by iterating $b\mapsto(3b+1)/2$.
The possible sites lie in an interval of length polynomial
in $V$, uniformly in the center and with $A$ fixed. This
leaves $V^{o(1)}$ choices of site, date and count. These data
determine the full record for $F$. By concavity their total
cost is at most $V^a(V^{o(1)})^{1-a}$. This proves (1) and
hence both bounds. With sparsity on initial intervals only,
the proof still works at each fixed center, with constants
allowed to depend on the centers.

For an explicit example fix $D=3^k$ with $k\ge1$. Start at
an odd $r>8D$ above any prescribed cutoff by more than $2D$.
At each designated odd site $u$, if $Tu$ is odd continue to
$Tu$. Otherwise exchange the ordinary odd outputs of $u$
and $u-2D/3$ and continue to $Tu-D$. In either case the
next site is odd and exceeds $11u/8$. Thus the pairs are
disjoint and define one map. A sequence growing by a factor
at least $11/8$ meets any interval of length $V$ in
$O(1+\log V)$ sites, as does its fixed translate. The map
retains halving, the entire odd image set and agreement with
$T$ modulo $D$. It has an escaping orbit. The exchanges
violate increasing order on odd inputs.
