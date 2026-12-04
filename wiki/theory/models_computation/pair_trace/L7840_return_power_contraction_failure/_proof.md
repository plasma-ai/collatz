---
name: theory/models_computation/pair_trace/L7840_return_power_contraction_failure/_proof
desc: "Complete argument and precise limits for L7840."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7840_return_power_contraction_failure/_proof

***

## Exact graph

Stop an actual positive source when it first exceeds \(H>N\), and
list its exit inputs \(u\le N<Tu\). Consecutive inputs \(u,v\)
determine a complete excursion, return and subsequent path to the next
exit. This is a deterministic partial map on exit inputs. A component
which reaches \(H\) has no cycle. If \(b(v)\) counts original
sources whose first exit input is \(v\), simple source counting gives

\[
M(v)=b(v)+\sum_{u\to v}M(u).                                  \tag{1}
\]

For the unchanged unaged trace put
\(B(v)=\sum_{y\text{ first exits at }v}h_v(y)^2/v^2\).
The actual affine clock along an edge gives

\[
F(v)=B(v)+\sum_{u\to v}\eta(u,v)F(u),\qquad
\eta(u,v)=\left(\frac{u h_v(u)}v\right)^2.                    \tag{2}
\]

Every source retains its label, every edge its full path and
\(2^tv=3^ou+b\). These recurrences are additive; they are not
products of independently sampled choices. A paid version also needs
each original source's earlier maximum and cumulative discount, which
this smaller unaged graph does not contain.

## Power-column witnesses

For \(w_\alpha(u)=u^{-\alpha}\), a column at \(v\) has
relative incoming mass \(\sum_{u\to v}\eta(u,v)(v/u)^\alpha\).
For every \(1\le\alpha\le2\) this is at least
\(\sum_{u\to v}\eta(u,v)\min(v/u,(v/u)^2)\).

At \(N=1048576,H=1073741824\), the column \(v=726479\)
has the nine actual parents
765341, 861011, 716689, 716691, 806277, 849409, 955587, 955591,
1020453. The exact lower bound is

\[
\frac{107688707447618034099}{15729666123521589248}>6.84.
\]

At \(N=16777216,H=68719476736\), the column \(v=12743081\)
has parents 16762079, 12571559, 12571553, 15910877, 11933157,
13424805, 14142999, 15102909, 16762071. The lower bound is

\[
\frac{205046941838162816529}{28022331466382835712}>7.31.
\]

These columns occur in the complete fibers ending at 931999 and
16348007 respectively. The fibers have 107 and 130 original sources,
30 and 33 exit vertices, and only 1 and 2 sources without earlier
returns. Their exact transported mass ratios between first and last
exit are both greater than 0.99998. These are finite witnesses, not
an asymptotic bound on all return trees.

## No fixed loss per climbing return

For odd \(k\ge9\), set \(q=2^k-1\) and \(N=(4q-1)/3\).
Then \(N\) is an odd positive integer and the path starts
\(N\to2q>N\to q<N\). Also \(Tq>N\). The next \(k\)
steps from \(q\) are odd and increasing, ending at \(3^k-1\).
For every fixed \(1<A<\log_2 3\), this exceeds \(N^A\) for
all sufficiently large odd \(k\). The returning segment has clock
\(3/4\), so its trace multiplier is

\[
\eta=\left(\frac{3N}{3N+1}\right)^2\longrightarrow1.
\]

Thus a uniform bound \(\eta\le1-\delta\), \(\delta>0\),
fails even with this high-climb condition. The examples change original
source as \(k\) grows; they do not decide any fixed-source limit.
They give no assertion for \(A=2\).

## Verification

Author-recorded. The shared evidence retains both integer fiber CSVs,
reruns their exhaustive C census with explicit overflow and step limits,
and reconstructs every path, carry, clock and both recurrences in exact
rational arithmetic. It checks the two displayed fractions and the
returning family at five odd lengths. An exhausted limit fails the run;
no uncompleted source is omitted. The infinite family is proved above.
