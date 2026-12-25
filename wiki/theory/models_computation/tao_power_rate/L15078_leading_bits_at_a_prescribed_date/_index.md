---
name: theory/models_computation/tao_power_rate/L15078_leading_bits_at_a_prescribed_date
desc: |
  At the arrival scale the success rates for guessing the leading
  input bits depend on the translation and the number of
  possible count residues.
tags: []
sources: []
id: L15078
statement: |
  For T(2u)=u,T(2u+1)=3u+2 let x=A+U with A>=1 known
  and U uniform from 0 to 2^m-1. Put Y=T^n x,Q=J_n(x),
  theta=log2(3),gamma=1-theta/2,u=A/2^m.
  Take (m-gamma n)/sqrt(m)->t and Z normal of mean t
  and variance theta^2/(4 gamma). For 1<=b<=m and
  integers d,s>=1, put h=b-log2(s). If h-log2(b)/2
  tends to infinity and h/sqrt(m)->a>=0 finite, the
  largest probability of including floor(U/2^(m-b))
  in a list of size s given Y and Q modulo d is
  min(1,(1+u)(1-3^(-ds))) Pr(Z>a)+o(1) uniformly in A.
  Here J_n counts odd departures and m tends to infinity.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13756, L13790, L14556]
created: 2026-12-25T02:26:41Z
updated: 2026-12-25T02:26:41Z
---

# theory/models_computation/tao_power_rate/L15078_leading_bits_at_a_prescribed_date

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15078_leading_bits_at_a_prescribed_date/_proof|_proof]]: Restart in the intervals with a common prefix. Count
the pairs after the first low crossing. For larger
widths order the candidate counts at each site.

***

**One count residue can be as useful as any report
from the input with the same number of values.** This
comparison is asymptotic for fixed alphabet and list
sizes.

## Statement

Let $T(2z)=z,T(2z+1)=3z+2$. For a uniform position
$0\le U<2^m$ in an interval of positive integers
starting at $A$, read
$$
          Y=T^n(A+U),\qquad Q=J_n(A+U)
$$
where $J_n$ counts the odd departures. Set
$u=A/2^m$, $\theta=\log_2 3$, $\gamma=1-\theta/2$.
Take $(m-\gamma n)/\sqrt m\to t$ as $m\to\infty$
and let $Z$ be normal with mean $t$ and variance
$\theta^2/(4\gamma)$.

Given $Y,Q\bmod d$, list at most $s$ candidates
for the leading $b$ bits of $U$ written in $m$ places.
Take $d,s\ge1$, $1\le b\le m$ integral and put
$\beta=b-\log_2 s$. If
$$
 \beta-\tfrac12\log_2 b\to\infty,\qquad
 \beta/\sqrt m\to a\ge0
$$
with $a$ finite, the optimal success probability is
$$
       \min(1,(1+u)(1-3^{-ds}))\Pr(Z>a)+o(1)
$$
uniformly over $A$. The full count uses $d=n+1$.

## Standing

For $a>0$ and fixed $s,d$ this is
[[../library/freund_2026_delayed_parity/input|Freund's formula]].
The estimate for the low crossing allows $a=0$, even
for an arbitrarily slowly growing prefix at a fixed
list size. We use the restart in L13790, the residue
comparison in L13756 and the parity counting in L14556.

## How to verify

See `ph_input_bits` in `paper/parts/p04_backward_tree/prescribed_histories.tex`.
At $A=1,s=d=1$ the factor tends to $2/3$.
At $A=2^m$ it is one.

## Roadmap

An arbitrary report with $d$ values followed by a list
of size $s$ has the exact optimum of a list of size $ds$
given $Y$ alone. Take the union over the reports, or
group the longer list and report the correct group.
Thus the residue matches this optimum up to $o(1)$
for fixed $d,s$. The comparison need not hold if $d$
grows.
