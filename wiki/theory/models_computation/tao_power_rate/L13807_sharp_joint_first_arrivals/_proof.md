---
name: theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof
desc: |
  Sum the absolute errors of the one-step comparison
  with a square-root weight. Convolve the resulting
  array with the binomial law.
tags: []
sources: []
created: 2026-12-12T20:33:42Z
updated: 2026-12-12T20:33:42Z
---

# theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof

[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|..]]

***

Use the notation of the statement. We assume its summability
condition. The converse is in
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/divergence|Divergence]].
The label of the first target, including a special label for
nonvisitors, changes only on $A$. Thus its law converges in
total variation by
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]].

## 1. The source of the array

Every distinct finite segment of positive shortcut states has
$\sum 1/x\ll1$ with an absolute constant. For the shell
$[2^l,2^{l+1})$ look $l$ steps ahead, dropping at most the last
$l$ states. The number with more than $3l/5$ odd departures
is $O(2^l e^{-c_0l})$ by the binomial bound, since the parities
are in bijection with residues modulo $2^l$. The other endpoints
are distinct and bounded by
$2^{l+1}(3^{3/5}/2)^l+(3/2)^l$. Summing over shells proves
the claim. A first arrival segment is distinct. Applying the
claim to the factors $1+1/(3x)$ at odd departures gives
$$
                     x\le2^b\le C x                              \tag{1}
$$
with an absolute $C$, since $2^b=2^h3^{-j}z$.

Put
$$
 E_z(h,j)=F_z(h,j)-\tfrac12F_z(h-1,j)-\tfrac12 F_z(h-1,j-1).
$$
All these arrays are supported on $b\ge0$, except that the last
term can reach $b=1-\theta$. Put $\delta_a=m_a/2^a$.
We claim
$$
           \sum_{z,h,j}\sqrt{1+|b|}\ |E_z(h,j)|<\infty.           \tag{2}
$$

## 2. An absolute moment of the source

Use $C_{r,j}$ and $V$ from
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/variation|Variation of the next ternary digit]].
To bound the source
on strips of index $l$ start on an interval inside
$[c_0 2^l,C_0 2^l]$, normalized by $2^{-l}$, with fixed
$0<c_0<C_0$. To estimate $E$ compare the counting measure
of triples on that interval with the counting measures on
the intervals scaled by $1/2$ and $3/2$, weighted by one
and $1/3$ respectively. Shift the times and counts of the
latter two by $(1,0)$ and $(1,1)$. Ignore nonvisitors.
The even branch agrees exactly after the first step unless
there is an immediate hit. On the odd branch, apart from
immediate hits and $O(1)$ endpoint changes, the difference
is the pushforward on the interval scaled by $3/2$ of the
signed weight $(3[x\equiv2\bmod3]-1)/3$. Immediate hits on the original
interval cost $O(\sum_{|a-l|\le C}\delta_a)$.

On the odd-branch interval telescope the first-arrival label
along $r$ further steps up to $d_l=\lfloor l^{1/8}\rfloor$,
carrying elapsed time and the odd count in the output label.
At each $r<d_l$ the difference between using the label now
and after another step vanishes unless the current state
$v$ belongs to $A$. Even if an earlier hit occurred the
two tests in this telescoping difference use only $v,r,j$,
so the signs from earlier histories still sum. The final
unrestricted comparison at $d_l$ costs $O_B(l^{-B})$ for
arbitrary $B$ as in
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Section 1]],
by subtracting two cumulative comparisons before imposing
any test. Use the same delay at both endpoints. The proof
there applies unchanged since the two heights are $l+O(1)$
and the number of extra steps is asymptotic to $l^{1/8}$.

For a fixed $r,j$, let $L=3^j2^{-r}$. Replace the real
image interval for each word by the odd-branch interval
scaled by $L$, removing the offset of at most $3^j$.
For each word this affects only $O(1)$ points since its
image has spacing $3^j$. The cost summed over the words
and times is $O(2^{d_l-l})$. On the common new interval
the signed weight is exactly $2^{-l} C_{r,j}(v)/L$
up to the constant $1/3$. Indeed the unsigned count per
word is one on its residue and the definition of $C_{r,j}$
weights each by $L$.

For $v$ in the interval of index $a$ one has
$L2^l\asymp2^a$ and $|a-l|\le d_l+O(1)$. For fixed $a,r,j$
this allows only a bounded number of $l$, even for the
supremum over starting intervals separately at each $l$.
On summing the costs weighted by $\sqrt{1+l}$ we get
$$
  O\left(1+\sum_{a\ge1}\sqrt{1+a}\,2^{-a}
       \sum_{v\in A\cap[2^a,2^{a+1})} V_{\le 2a^{1/8}}(v)\right)
     \ll 1+\sum_{a\ge1}\sqrt{(1+a)\delta_a}.                    \tag{3}
$$
The truncated variation uses only $j\le 2a^{1/8}$, rounded
up. It has period at most $3^{\lceil 2a^{1/8}\rceil+1}\le2^a$
for large $a$ and has the uniform upper tail in (1) on the
variation page. Integrate the minimum of the tail and the
fraction $\delta_a$, as in [[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_proof|L13806 (2)]].

Use this bound in partial summation with weight $1/x$
on each interval of starts. Equivalently, integrate the
unweighted comparisons for subintervals with a common lower
endpoint. This costs a constant in the bounds for the normalized
counts. The two scaled terms then have weights $1/(2y)$ at
their new inputs $y$. By (1), on a strip $l\le b<l+1$
all three terms of $E$ are included in full by using the
interval $(2^l/(2C),2^{l+2}]$, since the scaled starts
$2y$ and $2y/3$ satisfy (1) with the corresponding shifted
$b$. The bounded strips at the bottom cost only a constant,
by counting starts there. This proves (2).

## 3. A binomial convolution

For $k\ge0$ let $p_k(r)=2^{-k}\binom{k}{r}$, zero off $[0,k]$.
The recurrence gives
$$
 F_z(h,j)=\sum_{a,i:\ a\le h}E_z(a,i)p_{h-a}(j-i).              \tag{4}
$$
For each fixed source $(z,a,i)$ put $b'=\log_2 z+a-\theta i$.
Uniformly as $b\to\infty$ the kernel scaled by $\sqrt{b/\gamma}$
equals
$$
   2\phi\left(\frac{2\gamma(h-b/\gamma)}
                       {\theta\sqrt{b/\gamma}}\right)+o(1).
$$
Indeed a nonzero kernel has $k=h-a\ge b-b'$ and
$2(j-i)-k=2(\gamma k-b+b')/\theta$. In the central window
use the binomial local limit theorem. Outside every expanding
central window the scaled probability tends to zero by
$p_k(r)\ll k^{-1/2}\exp(-c_1(2r-k)^2/k)$, including $k/b$
unbounded. An impossible kernel for a fixed source lies outside
any fixed central window once $b$ is large.

In all cases the scaled kernel is bounded by
$C_1(1+|b'|)^{1/2}$. Use $k\ge b/2$ when $b'\le b/2$ and
the trivial bound otherwise. This bound is summable against
the absolute source by (2). Hence the error tends to zero in
the sum of suprema in the statement, first restricting to finitely many
source atoms and then using domination. This proves the claimed
form with $c d_z$ replaced by $\sum_{a,i}E_z(a,i)$.

## 4. The constants

Sum (4) over $b\le B$. Each source atom contributes its mass
times
$$
   \sum_{k\ge0}\Pr(b'+k-\theta H_k\le B),
       \qquad H_k\sim{\rm Bin}(k,1/2).
$$
Divided by $B$ this tends to $1/\gamma$ for each fixed atom and
is bounded uniformly for $B\ge1$, since $b'\ge1-\theta$.
For $k>2(B+1)/\gamma$ use the exponential tail. On the rest
the binomial concentration bound gives the limit by splitting
on either side of $(1\pm\epsilon)B/\gamma$. Thus the source
is absolutely summable even after this normalized operation.
By (1) the left sum differs from the harmonic count through
$2^B$ by $O(1)$, even after summing over arbitrary sets of
targets. This proves
$$
              c d_z=\sum_{a,i}E_z(a,i)
$$
by partial summation of the ordinary density. Countable
additivity also follows from the convergence in total
variation proved at the outset.
