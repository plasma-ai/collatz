---
name: theory/spine_potential/L1556_proper_height_join_consumer/_proof
desc: Integer sublevels, induction, and literal predecessor identities prove the proper-height consumer and its minimum-source restrictions.
tags: []
sources: []
created: 2026-10-27T10:20:00Z
updated: 2026-10-27T10:20:00Z
---

# theory/spine_potential/L1556_proper_height_join_consumer/_proof

***

## The ordinary integer rank

For \(n+1=2^d q\) with \(q\) odd,
\[
 J(n)=\frac{(n+1)^9}{2^{8d}}\geq n+1.
\]
Thus every bounded sublevel is finite, and \(J(n)=2\) only for \(n=1\).
Unique extraction of the odd part gives exactly
\[
 \{m\geq1:J(m)<B\}
 =\{2^a b-1>0:\ b\text{ odd positive},\ 2^a b^9<B\}.
\]
There are fewer than \(\log_2 B+1\) possible \(a\), and at each \(a\)
at most \( (B/2^a)^{1/9}+1\) possibilities for \(b\).
The geometric sum gives the stated bound. This counts actual integers,
not binary cylinders or 2-adic realizers.

## The equivalence

Assume every \(n>1\) has the displayed donor \(m\). Induct on the positive
integer \(J(n)\). The base is \(n=1\). The donor has smaller rank, hence
reaches 1. Every point of its orbit also reaches 1, including points after
its first visit, since \(1\mapsto2\mapsto1\). Its common future with \(n\)
therefore makes \(n\) reach 1.

Conversely, if every source reaches 1, take \(m=1\), \(s=0\), and \(t\)
the first visit of \(n\) to 1. Then \(J(1)=2<J(n)\) for \(n>1\).
Equivalently, if bad sources exist, minimize \(J\) over those positive
integers. A lower-\(J\) common-future source would be bad too, a
contradiction. This argument includes a nontrivial positive cycle and a
divergent orbit alike; it uses neither a cycle exclusion nor L6000.

## Restrictions on a minimum bad source

If \(n\) is even, \(J(n)=(n+1)^9\), whereas
\(J(T(n))\leq(n/2+1)^9<J(n)\). Thus \(n\) is odd.

For odd \(n\) with \(3\mid n+1\), the positive odd integer
\(m=(2n-1)/3\) satisfies \(T(m)=n\).
Its shifted factorization is \(m+1=2(n+1)/3\), so
\(J(m)/J(n)=2/3^9<1\). Consequently a minimum bad source has
\(3\nmid n+1\).

For every positive integer \(x\),
\(T(x)+1\leq(3/2)(x+1)\). Write \(d_t=v_2(T^t(n)+1)\).
Then
\[
 \frac{J(T^t(n))}{J(n)}
 \leq (3/2)^{9t}2^{-8(d_t-d_0)}.
\]
If \(3(d_t-d_0)>2t\), this is less than
\((3^{27}/2^{43})^{t/3}<1\); the strict antecedent cannot hold at \(t=0\).
Such a forward iterate is already a prohibited donor. This proves the
last assertion. It does not exclude the remaining present-dominated
sources.

## Controls and limitation

The rank consumer is a general well-foundedness argument. Its supply is
not map-independent. For the shortcut \(3x-1\) map, source 7 has \(J=8\)
and its entire smaller-rank pool is \(\{1,3\}\). Those sources have orbit
union \(\{1,2,3,4\}\), disjoint from the cycle \(\{5,7,10\}\).
For \(5x+1\), that pool has orbit union \(\{1,2,3,4,8\}\); the first
2000 steps from 7 avoid it. The latter is only a finite control.

The unresolved implication is the construction of donors for all
ordinary sources. Finite sublevel enumeration alone gives no common
future. A saving relative to \(J(T^u(n))\) at a late endpoint does not
pay \(J(n)\). The exact counterexample to that inference is retained in
the [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/_index|source-selection argument]].
