---
name: theory/g2_divergence/L14044_joint_records_with_sparse_corrections
desc: |
  Joint counts and endpoints of affine inputs use a common
  parameter. Sparse corrections have a support threshold of
  order m/log(2+r) when the magnitudes are unrestricted.
tags: []
sources: []
id: L14044
statement: |
  Use binary logs, a=0.90679804 and the positive shortcut T.
  For each epsilon>0 fix a sufficiently large integer C and then
  sufficiently small c,delta>0. For fixed edit allowance e and
  large m take r<=cm/log m positive floored affine inputs of one
  uniform t in [0,1), slopes of magnitude at most 2^m and fixed
  dates at least B=Cm. Each arm has a map agreeing with T outside
  at most e marked sites. At each step add a scheduled integer
  after applying the map. Preserve positivity. Select measurably
  from <=2^(delta m) fixed tuples of schedules, each with at most
  delta m/log(2+r) nonzero coordinate and step pairs before B.
  Record the odd count and endpoint at each date, and first visits
  to each mark. There are at most 2^((a+epsilon)m) joint records
  and their probabilities p have sum of p^a at most 2^(epsilon m).
  For growing r, O(m/log r) unrestricted corrections can instead
  yield collision entropy m-o(m) with one tuple and no site edits.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13884, L14043]
created: 2026-12-17T09:58:58Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14044_joint_records_with_sparse_corrections

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14044_joint_records_with_sparse_corrections/_proof|_proof]]: Split a distinguished count and endpoint into joint records. Encode partial counts by large additions that preserve all departure bits.

***

## Joint records

Use binary logarithms and $a=0.90679804$. Write $T(2z)=z$, $T(2z+1)=3z+2$ and $P_u(x)=(J_u(x),T^ux)$, with $J_u$ counting odd departures before time $u$.

For each $\epsilon>0$ there are $c,\delta>0$ and a positive integer $C$ as follows. Fix a nonnegative integer $e$. For all sufficiently large integers $m$ depending only on $\epsilon,e$, put $B=Cm$ and take
$$
 1\le r\le cm/\log m,\qquad
 x_i(t)=\lfloor b_i+v_it\rfloor>0\quad(0\le t<1),\qquad |v_i|\le2^m.
$$
For coordinate $i$ fix a date $n_i\ge B$, a set $S_i$ of at most $e$ positive integers and a map $G_i$ on the positive integers agreeing with $T$ off $S_i$.

Prescribe at most $2^{\delta m}$ tuples of integer correction sequences $(c_{i,u})_{1\le i\le r,\,u\ge0}$. Each tuple satisfies
$$
 \#\{(i,u):u<B,\ c_{i,u}\ne0\}\le\delta m/\log(2+r).
$$
The magnitudes are unrestricted. Choose one tuple measurably as a function of $t$, allowing the choice to depend on the paths. Require positive states throughout
$$
 y_{i,0}=x_i(t),\qquad y_{i,u+1}=G_i(y_{i,u})+c_{i,u}.
$$
Write $A_{i,u}$ for the odd count before $u$ on this path and $\tau_{i,z}$ for the first visit to $z$, allowing time zero and $\infty$. Let $R$ be the joint record
$$
 \left(A_{i,n_i},y_{i,n_i},(\tau_{i,z})_{z\in S_i}\right)_{i=1}^r.
$$
With $p_R$ the probability of a record for uniform $t$, we have
$$
 \#\{R\text{ attained}\}\le 2^{(a+\epsilon)m},
 \qquad
 \sum_R p_R^a\le2^{\epsilon m}.
$$
The count includes records attained only on null sets. The estimates hold even if the chosen tuple label is appended to the record.

## Necessity of the order of the support restriction

Let $r\to\infty$ with $r\le c m/\log m$ for any fixed $c>0$.
For any integer $B\ge m$ there are examples with no marks, all
observation dates equal to $B$ and a single prescribed tuple with
$O_c(m/\log r)$ nonzero entries in total, for which
$$
 -\log\sum_R p_R^2\ge m-o(m).
$$
This forces at least $2^{m-o(m)}$ records and
$\sum_R p_R^a\ge 2^{(1-a)m-o(m)}$. The additions are positive
powers of two, made in the first $o(m)$ steps. Their sizes depend
on $B$ and may be very large. This compares the order of the
support restrictions, without identifying the best constant for
the first two bounds.

## Roadmap

The order of the support restriction is sharp. The comparison
does not identify the best constants in the first two bounds.
