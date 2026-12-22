---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/discard
title: "Counting discarded openings across all classes"
desc: |
  Counting odd endpoints of stopped paths bounds the total number
  of exclusions at a fixed input by 13009.
tags: []
sources: []
created: 2026-12-20T20:10:44Z
updated: 2026-12-20T20:10:44Z
---

# Counting discarded openings across all classes

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Use the [57-position opening](eighteen.md) with $b=57$,
$6\le r\le15$, $s=9/64$, $B=1/2$ and $D=7200$ as the upper
bound on the remaining duration. At active time $t$ after $m_t$
additional marks put $u_t=3^{r+m_t}/(B2^{b+t})$ and abbreviate
the cumulative numerator $S_{b+t}$ by $S_t$ on this page.
Initially $S_0\le s$ and $3u_0<1/1000$. Discard an opening if
some legal continuation reaches $S_t\ge B$ or $u_t\ge1/2$.
We prove that at most $A=13009$ openings are discarded at
each fixed input, across all the lists together.

## Counting the opening words

The [finite calculation](evidence/util/short.cpp) works with a grid of budgets
for the normalized numerator. For the unprocessed suffix of duration
$l$ its numerator divided by $2^l$ must be at most the current
budget $z$. After an initial doubling the new budget is $2z$.
After a mark it is $(2z-1)/3$ because the first mark contributes
$1/2$ and all later terms acquire a factor of $3/2$. A negative
budget is inadmissible. Round each new budget down to the grid.

Use $P=3^k$, with $k=8$. At each unit
residue $a$ modulo $P$ store a lower bound on the count at every
lift of that residue, for the given budget, remaining length and
remaining marks. At length zero the entry is one exactly for zero
remaining marks and $a\equiv x\pmod{27}$. For a doubling take the
entry at $2a\bmod P$ with unchanged mark count. For a mark, put
$w=2a\bmod P$ in $[0,P)$ and require $w\equiv1\bmod3$. Use one
fewer mark and take the minimum of the three entries at
$$
           (w-1)/3+jP/3,\qquad 0\le j\le2.
$$
Nonunits have zero entries. Add the two counts and clip at $2^{27}$.
Both summands fit and the paths have different first steps.
The recursion is valid by induction even when the remaining precision
of a word is larger than $k$. The true list of legal words with
the required final $x$ and numerator bound uses only the input
modulo $3^{r+3}$, so it can be enumerated separately on every
specified free residue. The checker verifies the stated minima.

## Bounding the number discarded

Fix $I$. For each discarded opening choose one offending
continuation and stop it at the first violation of either inequality.
Only a mark can cause a violation. At a marked time $t$, put
$m=m_t$, $u=u_t$. The normalized numerator increases by $Bu/3$,
since the mark adds $3^{r+m-1}2^{-b-t}$. The final
integer at that time is an odd unit given by
$$
                   Y=\frac{I-S_t}{B u}.
$$
For each fixed $t$ and $j=r+m$ these integers are distinct across the chosen
openings that have a mark then and have not previously stopped.
Indeed applying the forward shortcut $b+t$ times recovers the entire
path including the opening and its mark count. They lie in a half-open interval of
length $1/u$, because $0\le S_{t-1}<B$ and $S_t-S_{t-1}=Bu/3$
is fixed. If $u=a/h$ with positive integers $a,h$, their number
is bounded by
$$
       K(a,h)=2\left\lfloor\frac{h-1}{6a}\right\rfloor
          +1+\mathbf1_{(h-1)\bmod 6a\ge2a}.
$$
The span of the integers is at most $\lfloor(h-1)/a\rfloor$.
Odd units occupy two residues modulo six, with closest distance two.

Call a stopped path large if it ends with $u\ge1/2$, including any
simultaneous violation. Then $1/2\le u<3/4$ since a mark multiplies
the previous value by $3/2$. At each time there is at most one
possible $j=r+m$ in this range and at most one possible odd integer.
Let $W$ count the times $1\le t\le D$ at which some
$u=3^j/(B2^{b+t})$, $j\ge0$, lies in the range. Thus there are at
most $W$ large paths.

Give a mark with $u<1/2$ weight $(u-\eta)_+$ for
$\eta=3/(10D)$. Let $V$ be the sum of these weights times $K(a,h)$
over $1\le t\le D$ and $a=3^j$ for $j\ge0$, $h=B2^{b+t}$,
with $a/h<1/2$. The preceding counting argument bounds the total
weight on the chosen paths by $V$.

Write $c=3(1-s/B)$. Every path that is not large has weight at least
$c-D\eta$, by summing the increments of $S_t$. On a large path let
$u$ be the final ratio and $m$ the number of active marks. Each
preceding mark ratio is at least $2/3$ times the next marked ratio.
Thus the sum over earlier active marks is at least
$$
       u\sum_{j=1}^{m-1}(2/3)^j
          =2u-3u(2/3)^m\ge1-3u_0>1-1/1000.
$$
The inequality uses $u(2/3)^m=2^{m-t}u_0\le u_0$.
The weight on a large path is therefore at least
$1-1/1000-D\eta$. Combining the two cases gives the bound
$$
          \frac{V+(c-1+1/1000)W}{c-D\eta}\le A .
$$
The [integer checker](evidence/util/exclusions.py) verifies this last inequality,
rounding weights up in units of $2^{-42}$. Terms with $u\le\eta$
can be skipped. At the next time the denominator doubles, so
previously skipped powers remain below the cutoff. The first
power with $u\ge1/2$ is the sole candidate for the large range.
