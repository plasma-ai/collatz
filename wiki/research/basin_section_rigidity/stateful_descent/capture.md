---
name: research/basin_section_rigidity/stateful_descent/capture
desc: An exact earliest-merge oracle distinguishes unrestricted guarded capture from a finite policy, and height tests isolate the missing global bound.
tags: []
sources: []
created: 2026-10-26T09:13:12Z
updated: 2026-10-26T09:13:12Z
---

# research/basin_section_rigidity/stateful_descent/capture

***

## Complete smaller-orbit search

Before processing $n$, maintain the exact finite set

$$A_{n-1}=\bigcup_{0\leq m<n}\{S^j(m):j\geq0\},$$

with the least owner $m$ for each vertex. This is legitimate only after
each earlier orbit has been certified to reach 0. Follow $n$ to its first
visit to $A_{n-1}$. Before that visit, no smaller orbit contains the
current vertex, so no inverse suffix of any length can produce a smaller
index there. At the visit the owner supplies one. Add the new finite
prefix to the table; its future was already certified.

This partial algorithm computes the exact earliest merge, not a search
with a hidden inverse-depth cutoff. A new cycle or exhausted trace cap
is failure. It never labels an unexamined orbit convergent.

The [[research/basin_section_rigidity/stateful_descent/evidence/_index|retained
calculation]] completes $1\leq n\leq200000$, with 322968 vertices in
the final union. Selected run-count records are:

| $n$ | Necessary odd runs | Forward depth | Least smaller owner | Inverse depth |
| --- | ---: | ---: | ---: | ---: |
| 13 | 9 | 41 | 7 | 0 |
| 351 | 13 | 59 | 61 | 3 |
| 3763 | 15 | 51 | 1177 | 0 |
| 17827 | 23 | 96 | 9801 | 0 |
| 135135 | 28 | 117 | 84717 | 3 |

In the last row the merge vertex is 142961. Count an odd run only when
at least one odd forward edge of it is traversed before the merge;
merely landing on an odd start adds no run. These finite lower bounds
exclude every proposed universal run bound at most 27. They do not
establish unboundedness of the unrestricted run count.

## What a uniform unrestricted run bound would buy

Suppose a fixed $R$ suffices for every $n>0$: some common future with
a smaller index occurs after traversing at most $R$ odd runs, with
arbitrary inverse depth. Put $p=\log_2 3$. For an odd start $x$, its
peak plus one is at most $(x+1)^p$, because
$v_2(x+1)\leq\log_2(x+1)$. Even runs decrease. Thus the prefix before
that merge has height plus one at most $(n+1)^{p^R}$. Strong induction
on $n$ bounds the tail, which is part of the smaller owner's orbit, by
the same expression. Consequently

$$\max_{t\geq0}(S^t(n)+1)\leq(n+1)^{p^R}.$$

The condition implies convergence by the certificate consumer and also
a uniform polynomial excursion bound. Its converse from convergence is
unknown here. The infinite delay family for the particular policy
$\Pi$ cannot be substituted for a refutation of this stronger condition.

The exact missing input is a theorem forcing each new orbit into the
finite complete smaller-orbit union. No such input follows from the
table, from Boolean invariance, or from an excursion lower bound.

## Height-window test and a false linear threshold

The [[theory/models_computation/L5056_guarded_descent_height_barrier/_index|inverse
budget theorem]] supplies a sufficient peak threshold

$$v_3(n)\geq\left\lceil6\frac{3^h-1}{2^h-1}\right\rceil,
\qquad h=v_2(n+1).$$

The much smaller proposed threshold $v_3(n)\geq h+2$ is false. For

$$n=14550111,\quad h=5,\quad k=7,$$

the valid path $U^7V^5$ ends at $14354271<n$, with maximum $109002752$,
strictly below the odd-run peak $110489912$.

More generally, if $(4/3)^k<(3/2)^h$, choose $r\geq1$ such that
$(4/3)^k(2/3)^r<1$. Choose a positive integer $u$ by CRT with

$$3^ku+1\equiv2^h\pmod{2^{h+1}},\qquad
4^ku\equiv-1\pmod{3^r}.$$

Then $n=3^ku$ has exact valuations $h,k$. The integral block $U^kV^r$
descends, since its endpoint is
$(4/3)^k(2/3)^r n+(2/3)^r-1<n$. Its maximum is $(4/3)^kn$, below
the first odd-run peak. Thus any universally sufficient threshold of
the form $k\geq ch+C$ needs
$c\geq\log(3/2)/\log(4/3)$. Sufficiency at a near-linear threshold
is open. Sharpening this lower-height question would not itself supply
the global upper capture bound.

## Limits of finite and multiplier diagnostics

The evidence checks finite height windows by exhausting their complete
connected components under all forward and inverse edges. Closure is
checked explicitly and the search refuses cap exhaustion. The case-A
tests also replay a certificate attaining the proven boundary.

Finite ratios of policy stopping times do not prove an asymptotic rate.
Likewise, multiplier contraction on a formal 2-adic branch cylinder
only yields eventual descent after the affine intercept threshold.
A universal cylinder claim must include that intercept and its least
positive representative. No such additional universal claim is used here.
