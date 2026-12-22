---
name: theory/models_computation/tao_power_rate/L14030_one_measure_for_critical_inverse_sections/_proof
desc: |
  Cut at the first large deficit with a strict continuation.
  Reflect an interval of final counts there and concatenate
  blocks of increasing lengths.
tags: []
sources: []
created: 2026-12-17T01:30:06Z
updated: 2026-12-17T01:30:06Z
---

# theory/models_computation/tao_power_rate/L14030_one_measure_for_critical_inverse_sections/_proof

***

Use the notation of the [[theory/models_computation/tao_power_rate/L14030_one_measure_for_critical_inverse_sections/_index|statement]].
Logs are binary. Put $\theta=\log 3$ and $\sigma=1/128$.

## 1. A uniform estimate on odd arrivals

Begin with an ordinary positive odd integer $z$ prime to
three. Invert odd returns from $u_0=z$, writing
$$
        u_i=(2^{g_i}u_{i-1}-1)/3,\qquad W_i=H_i-2i .
$$
Keep only odd positive integers at every step. Then
$Y_i=z-w_i u_i$. A word is strict if
$u_i>2^{\sigma H_i}z$ for all $i\ge1$ in the word.
This is the strict test at all shortcut dates since each
intervening halving decreases tilted height. Strict words
concatenate to strict words. Give a strict word of length
$l$ mass $z/u_l$. These masses multiply on concatenation.
For every prefix
$$
 z/u_i=w_i B_i,\qquad
 B_i=\prod_{j=1}^i(1+1/(3u_j))\ll1 ,
$$
by the inverse equations and geometric summation.

Write $K_{z,l}$ for the mass distribution of $H_l$ on strict
words of length $l$, including the empty word at $l=0$.
Write $F_{z,l}$ for the corresponding distribution of $W_l$.
Use the odd rows before adjoining initial halvings in
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006 proof (5)]],
including periodic targets. For $P(g)=2^{-g}$ on positive
integers there are signed rows with
$$
 K_{z,l}=\sum_{i=0}^l E_{z,i}*P^{*(l-i)},\qquad
 \sum_{i,h}(1+h)|E_{z,i}(h)|\ll1,\qquad
 E_{z,i}(h)=0\quad(h<i).
$$
Thus $\|F_{z,l}\|=\kappa_z+O((1+l)^{-1})$ where
$\kappa_z=\sum_{i,h}E_{z,i}(h)$.

Uniformly in $z$, $\kappa_z\gg1$. Indeed every strict
odd arrival from $x\le z2^{\sigma n}$ has duration at most
$n$, so also at most $n$ odd steps. By
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]]
their total mass is at least $c n-O(1)$ with absolute $c>0$.
Compare with $\sum_{l=0}^n\|F_{z,l}\|$ and let $n$ increase.
For the finitely many smaller lengths where the error in
the row estimate might exceed this lower bound, at each
step choose a gap in $[4,9]$ giving another unit. This is
possible since the powers of two run through all units
modulo nine. Each step gives strict growth and costs a
bounded factor. Consequently
$$
  \|F_{z,l}\|\asymp1,\qquad
  \int |u|\,dF_{z,l}(u)\ll\sqrt{1+l}.                         \tag{2}
$$
For the moment use the absolute rows at shifts $(i,h)$.
The remaining $l-i$ gaps have mean two each and variance
two each. Add $|h-2i|\le h$ to their standard deviation.

For standard normal $G$, uniformly over all intervals $J$,
$$
 \left|F_{z,l}(J)-\kappa_z\Pr(\sqrt{2l}G\in J)\right|
                 \ll l^{-1/2}\qquad(l\ge1).                  \tag{3}
$$
For clarity, the sum of $d$ independent gaps has probability
$(d/t)2^{-t}\binom td$ at $t\ge d$. With
$y=(t-2d)/\sqrt{2d}$, Stirling's formula on
$|y|\le\log(2+d)$ gives
$$
 \frac{e^{-y^2/2}}{\sqrt{4\pi d}}
 \left(1+O\left(\frac{1+|y|^3}{\sqrt d}\right)\right).
$$
Indeed the log probability has leading exponential term
$-(t-2d)^2/(2t)$ with error $O((t-2d)^4/t^3)$ there, using
natural logs. Replacing $t$ by $2d$ in that leading denominator
costs $O(|y|^3/\sqrt d)$. The omitted tails are
$O(d^{-1/2})$ by the exponential moment bound for the gaps
at parameters of order $\log(2+d)/\sqrt d$ for large $d$.
The summed error and the Gaussian integral comparison cost
$O(d^{-1/2})$. In the signed expansion discard $h>l/2$ at
cost $O(1/l)$. Otherwise $d=l-i\ge l/2$. Shifting the
Gaussian by $h-2i$ and changing its variance to $2l$ cost
$O(h/\sqrt l+i/l)$ by its density and the boundedness of
$|y|e^{-y^2/2}$. Summation proves (3).

## 2. An allowance for one block

Fix integers $n^{1/3}\le A\le\sqrt n$. Uniformly for large
$n$, strict words of length $n$ satisfying
$$
 W_i\ge-A\ (i\le n),\qquad \sqrt n\le W_n\le4\sqrt n,
                  \qquad 3\nmid u_n                          \tag{4}
$$
have total mass $\gg A/\sqrt n$.

First consider strict words of length $n+1$ with terminal
excess in $J=[2\sqrt n,3\sqrt n]$. Put
$e_i=\log u_i-\sigma H_i$. Call $j$ a cut if $e_j<e_l$
for all $j<l\le n+1$. This says exactly that the continuation
from $u_j$ is strict. If $W_i<-A$, take the last minimum
of $e$ on $[i,n+1]$, at $j$. It is a cut and
$$
 e_j-e_i=(1-\sigma)(W_j-W_i)
       +(2(1-\sigma)-\theta)(j-i)-\log(B_j/B_i).
$$
Since $2(1-\sigma)-\theta>0$, this gives $W_j\le W_i+O(1)$.
Thus some cut has $W_j<-a$, where $a=A-C_1$ for a
sufficiently large absolute constant $C_1$.

For each violating word choose the first cut with $W_j<-a$
in increasing inverse order. It has $j<n+1$ and $3\nmid u_j$
since another integral inverse follows. Collect the distinct
prefixes ending at the chosen cuts. Extend each by **all**
strict continuations from $u_j$ of length $l=n+1-j$.
In every extension $j$ remains a cut. Whether any $i<j$
is a cut is decided on $[i,j]$, since every later $e$
exceeds $e_j$. Thus $j$ remains the first cut passing the
same negative threshold, even after dropping the terminal
condition. The extension families are disjoint. By (2) the
mass of all extended words is bounded above and the mass
of extensions per prefix is bounded below by a constant
times the prefix mass. Hence the sum of prefix masses is
$O(1)$.

Reflect $J$ about $-a$ to get $J^-=-J-2a$. At a chosen cut
write $w=W_j$. A Gaussian centered at $w<-a$ puts at least
as much mass in $J^-$ as in $J$, since reflection moves
each point closer to its center. For $l\ge\sqrt n$, (3)
therefore gives
$$
       F_{u_j,l}(J-w)\le F_{u_j,l}(J^--w)+O(n^{-1/4}).
$$
For $l<\sqrt n$ the left side is itself $O(n^{-1/4})$
by (2). Multiply by the prefix masses and sum. Disjointness
holds for the reflected completions too. Thus the words
violating the lower barrier and ending in $J$ cost at most
$F_{z,n+1}(J^-)+O(n^{-1/4})$.

By (3) and $\kappa_z\gg1$,
$$
 F_{z,n+1}(J)-F_{z,n+1}(J^-)\gg A/\sqrt n .
$$
In fact after division by $\sqrt{2(n+1)}$ and reflection
about zero the negative interval is the positive one shifted
right by $2a/\sqrt{2(n+1)}$. The normal density has derivative
bounded away from zero in absolute value throughout the
fixed compact subinterval of $(0,\infty)$ containing both.
The comparison errors are negligible since
$A/\sqrt n\ge n^{-1/6}$.

Remove the final gap. A specified gap $g$ extends any
prefix at relative cost at most $4\cdot2^{-g}$ by the
inverse equation. Thus discarding $g>\sqrt n$ costs
$O(2^{-\sqrt n})$ by (2), and all extensions of any one
prefix have total cost at most four times its mass.
The remaining prefixes satisfy (4), including the unit
condition because they admit one more gap. This proves
the block estimate.

## 3. One probability for every scale

Take $n_j=2^{2j^2}$ and $A_j=2^{(j-1)^2}$. Start at a
fixed large $j_0$ so that (4) applies to $n_j,A_j$ for
$j\ge j_0$. For an ordinary positive odd unit $v$ take the
least first gap giving another unit and excess at least
$A_{j_0}$. Its size is bounded absolutely by cycling modulo
nine. At stage $j$ append one block satisfying (4) from
the current unit with $n=n_j,A=A_j$, choosing among these
blocks with probabilities proportional to their masses.
This gives a probability on infinite paths by successive
finite choices. Every prefix has nonnegative total excess
since the block adds at least $A_{j+1}$. The limiting real
offsets belong to $E(v)$.

At the end of stage $j$ let $k=1+\sum_{i=j_0}^j n_i$.
Then $k\asymp n_j$. There are $O(\sqrt k)$ possible
cumulative durations since the excess is at most
$O(\sqrt k)$ by (4). The cost of normalization is at most
$$
       \prod_{i=j_0}^j C\sqrt{n_i}/A_i\ll C^j\sqrt k.
$$
The other factors telescope and $B_k$ stays bounded since
the concatenation is strict. Accounting for the fixed first
gap, each prefix through this stage has probability at most
$C^j\sqrt k\,w_k$ with an enlarged absolute constant.

For an interval of length $r$ take the first stage end with
$(3/4)^k\le r$. Then $j=O(1+\sqrt{\log m})$ and
$k\ll m\exp(C\sqrt{\log m})$ by $n_j/n_{j-1}=2^{4j-2}$.
The remaining offset is at most
$\sum_{i>k}(3/4)^i/3=O(r)$. At fixed duration the offsets
$Y_k=v-w_k u_k$ are separated by at least $w_k$, since
the integer $u_k$ determines its word of $k$ odd returns.
At most $O(r/w_k)$ can contribute, as $w_k\le r$. Summing
over the durations costs $O(C^j k r)$, proving (1).

Finally approximate any ternary unit by ordinary positive
odd units. Addresses agreeing modulo $3^L$ admit the same
words through length $L$. Truncation changes the offset
by at most $(3/4)^L$. Thus any weak sublimit of the
probabilities on $[0,1]$ is supported on the required
section. The open interval inequality preserves (1).
Enlarging intervals by arbitrarily little covers the
remaining endpoint conventions.
