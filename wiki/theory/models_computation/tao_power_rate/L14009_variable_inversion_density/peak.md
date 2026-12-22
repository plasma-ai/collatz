---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/peak
title: "Using the maximum on a binary row"
desc: |
  Distributing weight among high completions gives a second lower
  bound when the input has a large maximum.
tags: []
sources: []
created: 2026-12-20T17:00:48Z
updated: 2026-12-20T17:00:48Z
---

# Using the maximum on a binary row

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Fix a [row](sweep.md)
of nominal width $m=d-h$ and actual width $1\le l=d'-h\le m$.
Use $B=2^l$. The new estimate is used only for $q>0$, $m\le112$
and $h\in\{54,58,64,70,81\}$. The ordinary shifts and the extra
shifts in the [averaged bound](averaged.md) remain allowed.
We add a list of legal words for a second estimate on the same
function.

In the [notation of the row inequality](sweep.md)
suppress $z,q$ and write $f(x)=3^{-q}\sum_v f_v(x)$. The variable
$v$ runs over all residues modulo $3^q$. Every allowed word for
that slice gives
$$
 f_v(x)\le G(x+t\bmod B),\qquad
 t=(2^{d'}i-3^q y-N)/3,
$$
where $i,y$ are the input and output unit digits. Its numerator must
satisfy
$$
 N\equiv 2^{d'}i+3v-3^q y\pmod{3^{q+1}}.                    \tag{1}
$$
In particular each word can serve at most one slice. Both functions
are nonnegative. Expectations on the binary indices are uniform.

## Counting words

Let $M(l,k)$ be a lower bound on the **minimum**, over all units
modulo $3^{k+1}$, of the number of $k$-mark numerators of width $l$
in the given class. The [counting program](evidence/util/counts.cpp) evaluates the
histogram for $k\le12$ and $l\le112$ by starting the empty mask at
zero and adjoining the largest mark at position $b$ by $x\mapsto
3x+2^b$. Each histogram retains its old entries and receives those
from the preceding count, updating the counts in descending order.
No entry exceeds $\binom{112}{12}<2^{64}$. The columns of
[counts.txt](evidence/assets/counts.txt) after the width run from 12 down to 1.
We may use zero at $l<2k$.

For $k>12$ split the width at $0<u<l$. The all-low and all-high
choices give $M(u,k)+M(l-u,k)$ since powers of two are units.
When $a$ marks are low and $j=k-a>0$ are high with $a>0$, the full
numerator has the form
$$
                   3^j C+2^u L .
$$
For a prescribed unit, $L$ is fixed modulo $3^j$. Of its three lifts
modulo $3^{j+1}$, two give a unit requirement on $C$ modulo $3^{a+1}$.
Thus this split supplies at least $2M(u,a)M(l-u,j)$ choices.
[profiles.py](evidence/util/profiles.py) sums over the disjoint cases and takes
the maximum over $1\le u\le\lfloor l/2\rfloor$.

## Assigning the same shift at most one unit of weight

Now split exactly at the end of the $l$ low positions. Include all
$q$-mark words with $j$ marks in the last $h$ positions provided
$j<q$ and $j\le J_h$, where

| $h$ | 54 | 58 | 64 | 70 | 81 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $J_h$ | 12 | 12 | 11 | 11 | 10 |

Give a word weight 1 for $j=0$, and otherwise weight $1/D(h,j)$ with
$$
 D(h,j)=\max_{p=0,1}
    \sum_{\substack{0\le b<h\\b\equiv p\bmod2}}\binom b{j-1}.
$$
For a fixed low mask, all high completions shift by the same amount
modulo $B$. The largest high position has prescribed parity by (1)
modulo 3. Thus the sum of weights over completions and slices is at
most 1. Different low masks give different shifts, even when their
numbers of marks differ. At the first differing position the preceding
marks contribute equally and the differing term has odd coefficient.
Division by three is invertible modulo $B$.

By the preceding count, the sum of weights on **each** slice is at least
$$
 V_l=M(l,q)+
     \sum_{j=1}^{\min(J_h,q-1)}
       2M(l,q-j)M(h,j)/D(h,j).
$$
Fix $x$ and $t_0\ge0$. Sum the inequalities for $(f_v(x)-t_0)_+$
over slices and their words with these weights. The distinct-shift
bound controls the result by $B\mathbb E(G-t_0)_+$. Jensen on the
slices, followed by maximizing over $x$, gives
$$
 \mathbb E(G-t_0)_+\ge \frac{3^q V_l}{2^l}(\max f-t_0)_+.
$$
The same bound holds with coefficient $P_r(l)/2^l$, where $r$ is
the ordinary radius and $P_r(l)=\sum_{i=0}^r\binom li$. Indeed
each of those shifts is present on every slice. Take
$$
 \lambda=\min_{1\le l\le m}
       2^{-l}\max(3^q V_l,P_r(l)).
$$
This is the recursion in the function **peak**.

## Combining it with the binomial profile

If there are extra moves of radius $r+1$ certified by the
[gap table](evidence/assets/gaps.txt), let $s=r+1$ and use its exceptional
fraction $\xi$ from the [averaged comparison](averaged.md).
Otherwise take $s=r$ and $\xi=0$. Write $F_s$ for the ordinary
normalized binomial profile at width $m$, $C_*=P_s(m)/P_r(m)$,
and $\mathcal L_s(b)=\int_0^\infty F_s(\mu\{b>u\})\,du$.
We claim the averaged row inequality holds for the profile
$$
 \frac{\max\{F_s(p),(1-\xi)\lambda\}}{1+\xi(C_*-1)}
             \quad (p>0),                                     \tag{2}
$$
with value zero at zero.

In fact, for the minima $b_0,b_1$ of $G$ over the ordinary and
enlarged lists of shifts respectively, $b_1\le b_0$ and
$f\le(1-\xi)b_1+\xi b_0$. Therefore
$$
 \min(f,t_0)\le(1-\xi)\min(b_1,t_0)+\xi b_0.
$$
This follows directly for $b_1\le t_0$, and otherwise both terms
before weighting are at least $t_0$. By monotonicity and convexity
of $\mathcal L_s$, the superlevel comparison for each list, and
$F_s\le C_* F_r$,
$$
 \mathcal L_s(\min(f,t_0))
 \le(1-\xi)\mathbb E\min(G,t_0)+\xi C_* \mathbb E G.
$$
Add $(1-\xi)\lambda(\max f-t_0)_+$ on the left, using the
corresponding excess bound on the right. The right side becomes
$[1+\xi(C_*-1)]\mathbb E G$. On the left choose $t_0\in[0,\max f]$
at the crossing of $F_s(\mu\{f>u\})$ with $(1-\xi)\lambda$.
The first function decreases with $u$, so this takes the larger
value throughout $0\le u<\max f$, including the cases where one
bound always wins. This proves (2) after integration.
Only the original binomial functional needed convexity.

## Finite comparisons

At node $P_i(m)/2^m$ use height $P_{i+s}(m)$ in units of $2^{-m}$
before discounting. Replace that height by
$y=\lfloor 2^m(1-\xi)\lambda\rfloor$ only if $i<m$ and the
**next** original height is at most $y$. Thus every segment with
a raised endpoint lies wholly below the constant in (2), and
every unchanged segment is the binomial profile. The verification
rounds the discounted weight down. The
[policy checker](evidence/util/profiles.py) compares the resulting
sum of linear functions with the capped power at every endpoint,
cutoff and possible interior maximum of the ratio. It works on
$2^{-m}\le p\le1$, which covers every positive superlevel size.
All reference masses, entropy charges and clock recursions still use
the original weights. No concavity of the modified profile is assumed.
