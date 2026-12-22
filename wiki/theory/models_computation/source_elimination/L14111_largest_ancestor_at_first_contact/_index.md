---
name: theory/models_computation/source_elimination/L14111_largest_ancestor_at_first_contact
desc: |
  At many first contacts every smaller visitor uses the
  largest source at a common inverse depth. Keeping the
  smallest in each fixed residue class needs exponential width.
tags: []
sources: []
id: L14111
statement: |
  Use the shortcut T. First contact for n is the first t>=0
  such that z=T^t n=T^m x for some 0<x<n and m>=0.
  For each eta>0 some delta>0 works for all large X.
  At least X^(1-eta) odd n<=X have distinct first contact
  sites z>n prime to three, t>=log_3 log_2 X-O_eta(1),
  with some visitor x<n/X^delta. For c=floor(delta log_2 X)
  every smaller visitor to z takes more than c steps and
  ends with c halvings. Thus only the largest source 2^c z
  in the c-step inverse row can supply such a visitor.
  Fix integers a,b>=0 and s>=1. From z expand all legal
  parents of the retained states. At each depth keep the s
  smallest values per residue modulo 2^a 3^b, all if fewer.
  To retain that source requires
  s>=2^floor((c-a)/(2*3^max(1,b))) for a<=c.
  The same bound holds when trimming only at c.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-19T04:50:01Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/source_elimination/L14111_largest_ancestor_at_first_contact

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L14111_largest_ancestor_at_first_contact/_proof|_proof]]: Project inverse words to a negative dyadic rational.
Count all longer alternatives after the last prescribed trit.

***

**Deleting just the largest source can lose every smaller
visitor, even with unlimited time to find another.**

Let $T(2v)=v$, $T(2v+1)=3v+2$. First contact for $n$ is the
least $t\ge0$ such that $z=T^t n=T^m x$ for some positive
$x<n$ and $m\ge0$. First descent instead asks when the original
path goes below $n$.

For every $\eta>0$ there is a $\delta>0$ such that for all
large $X$, at least $X^{1-\eta}$ odd $n\le X$ have distinct
first contact sites $z>n$ prime to three, with
$$
  t\ge\log_3\log_2 X-O_\eta(1).
$$
Some visitor starts below $n/X^\delta$. With the common cut
$c=\lfloor\delta\log_2 X\rfloor$, every $0<x<n$ and $m$
with $T^m x=z$ satisfy
$$
               m>c,\qquad T^{m-c}x=2^c z .
$$
Thus every such visitor ends with $c$ halvings. At contact the
original has not yet descended.

## Which searches lose the visitor

From $z$ generate both legal inverse choices at every step,
$2v$ always and $(2v-1)/3$ when $v\equiv2\bmod3$.
At each depth in each residue modulo $2^a3^b$ retain the
$s$ smallest ordinary values, keeping all if fewer. Use fixed
integers $a,b\ge0$ and $s\ge1$ throughout the search. The
same conclusion holds for a single trimming of the complete
row at depth $c$. For $a\le c$, retaining the necessary state
$2^c z$ requires
$$
                  s\ge 2^{\lfloor(c-a)/(2\cdot3^{\max(1,b)})\rfloor}.
$$
This is exponential in $c$ for fixed precision. A search that
protects the largest source or uses a different meeting site
need not fail.

## Roadmap

[[theory/models_computation/source_elimination/L13123_all_continuation_pruning_failure/_index|L13123]]
has a single example with $z=n$ and width three modulo three.
Here the meeting date grows. The argument does not force first
contact for any given original or exclude an extra cycle or escape.
