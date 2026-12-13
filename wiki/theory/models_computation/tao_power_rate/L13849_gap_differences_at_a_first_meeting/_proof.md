---
name: theory/models_computation/tao_power_rate/L13849_gap_differences_at_a_first_meeting/_proof
desc: |
  Translate the terms of the difference by a
  finite set of powers of two. Partial sums
  give lower bounds for ranks at three. Real
  linear forms on consecutive retained sites
  save all the intermediate heights. Apply
  the local bound on disjoint intervals.
tags: []
sources: []
created: 2026-12-13T18:43:05Z
updated: 2026-12-13T18:43:05Z
---

# theory/models_computation/tao_power_rate/L13849_gap_differences_at_a_first_meeting/_proof

[[theory/models_computation/tao_power_rate/L13849_gap_differences_at_a_first_meeting/_index|..]]

***

Use the notation of the statement. We first prove
the local estimate (2).

## 1. The residual at every date

Write $u_i=S^iu$, $v_i=S^iv$, $A_i=G_i(u)$,
$C_i=G_i(v)$ and $a_i=A_i-A_{i-1}$ for $i\ge1$.
Both total durations are $O(N)$ since
$$
  2^{G_m(u)}u_m=3^m u\prod_{i<m}(1+1/(3u_i))
     \le 4^m u .
$$
Let $I$ consist of the ending dates $i$ of the
steps where $C_i-C_{i-1}\ne a_i$. Put
$$
 X_i=2^{A_i}3^{m-i}u_i,\quad p=v_3(D_0),\quad
 \delta_i=C_i-A_i,\quad q=\theta-1 .
$$
Subtracting the two recursions gives
$$
 3D_{i-1}=2^{C_i-C_{i-1}}D_i+
         (2^{C_i-C_{i-1}}-2^{a_i})u_i .
$$
Consequently
$$
 3^mD_0=2^{C_m}D_m+
      \sum_{i\in I}(2^{\delta_i}-2^{\delta_{i-1}})X_i .      \tag{3}
$$
Keeping the terminal term and only dates $i>j$
gives $2^{C_j}3^{m-j}D_j$.

Suppose (2) fails by at least $\epsilon N$ on a
sequence, for fixed $\epsilon>0$. Swap the paths
if necessary to arrange $u\le v$. Pass to a fixed
number of changes and fix whether $D_m$ is zero.

## 2. Translates and ranks

For any fixed $\eta>0$ we may work with finite
lists $B,B'$ of integer shifts of size $O_\eta(N)$,
on a subsequence, such that

- $0<|B|\le |B'|\le(1+\eta)|B|$, with fixed cardinalities,
- distinct shifts in either list separate by differences
  tending to infinity in absolute value,
- each $s+\delta_i$ or $s+\delta_{i-1}$ with $s\in B$,
  $i\in I$, equals a shift in $B'$ plus a fixed integer.

Indeed label the changes in increasing order of date.
Pass to a diagonal subsequence on which every integral
linear combination of the finitely many exponent
sequences in the sum in (3) is eventually constant
or diverges in absolute value. Modulo eventually
constant sequences their group is finitely generated
and torsion free. Lift a free basis of this quotient
to the group. Use combinations of the basis with
coefficients in a large fixed integer box for $B$.
For $B'$ enlarge each side by the maximum absolute
basis coefficient in the exponent list. The ratio
tends to one with the box size. In rank zero use
the singleton zero. Fix the boxes before applying
the arithmetic theorem.

Use the following coordinates, each with the indicated
weight:
$$
 \begin{array}{c|c|c}
 \text{coordinate}&\text{range}&\text{weight}\\ \hline
 2^s X_i &s\in B',\ i\in I&\theta(m-i)\\
 2^{s+C_m}D_m&s\in B,\ D_m\ne0&0 .
 \end{array}
$$
At three also admit the linear forms $2^s3^mD_0$
of weight $\theta(m+p)$ for $s\in B$. They have
fixed rational coefficients by (3). Each weight
is at most $\theta$ times the valuation at three.
Multiply the vector by a common nonnegative power
of two to clear negative exponents. All the stated
values acquire this same factor. It has no cost
in products over infinity, two and three, and the
resulting integer vectors have height $2^{O_\eta(N)}$.

Choose a rational subspace of least dimension
containing infinitely many of these vectors. Retain
that subsequence and restrict the forms to the
subspace. On its dual let $U$ be the span of coordinate
forms below weight $t$, and $W$ the span of all
admitted forms above $t$. Ignore the finitely many
thresholds that are weights or integer multiples of
$\theta$ in the range considered.

For $0<t<\theta m$ choose $j$ with
$\theta(m-j-1)<t<\theta(m-j)$. The partial sums
$$
                2^{s+C_j}3^{m-j}D_j,\qquad s\in B
$$
belong to $U$ by the formula after (3), and to $W$
by subtraction from the full sums. The forms depend
only on how many change labels lie at or before $j$.
There are finitely many such cuts. Discard the finitely
many vectors exhibiting any cut that occurs only
finitely often. For each remaining cut its restrictions
are independent. Indeed on its infinite subsequence
a nontrivial fixed rational combination would evaluate,
up to common nonzero factors, to the same combination
of $2^s$. The largest exponent in its support dominates
the rest by separation. Here $j<m$ ensures $D_j\ne0$.
For $\theta m<t<\theta(m+p)$
use the full sums instead. Hence
$$
          \dim(U\cap W)\ge |B|\quad(0<t<\theta(m+p)).
$$

At infinity and two take the same coordinate basis
of minimum weight. At three take a basis of maximum
weight among all admitted forms. By greedy selection
the numbers of basis elements above $t$ are respectively
the dimension of the subspace less $\dim U$, and
$\dim W$. Their difference is $\dim(U\cap W)$ since
the two spans jointly generate the dual. Integrating
shows that the weight at three exceeds the minimum
by at least $|B|\theta(m+p)$.

## 3. Saving the real heights

Before a final change of forms, the norms at infinity
and two of a selected coordinate multiply to $2$
to the power of its weight times $u_i$ for a site,
or $2^{b(D_m)}$ for a terminal difference.
The costs at the sites can be reduced together.

At each $s\in B'$ take the ordered indices selected
there by the minimum basis. For each consecutive
pair $i<j$ in this selection replace the earlier
real form by the later minus the earlier, using the
original forms throughout. This is triangular with
nonzero diagonal. Its factor at $i$ is
$$
 R_{ij}=X_j/X_i-1=\prod_{i\le h<j}(1+1/(3u_h))-1>0 .
$$
For an absolute constant $c$,
$$
                   u_j R_{ij}\le c(3/2)^{j-i}.
$$
Indeed expand the product minus one by the last
chosen factor $1/(3u_h)$. Earlier factors cost at
most $(4/3)^{h-i}$, and
$u_j/u_h\le2(3/2)^{j-h}$ since
$Sx+1\le(3/2)(x+1)$. Sum the geometric series
of ratio $8/9$. Using $u_i\le(u+1)(3/2)^i$
at the first selected index, the extra log cost
per shift is now at most $\log(u+1)+qm+O(1)$.
The constant can depend on the bound on $|I|$.

The log product of all the selected absolute values
is therefore at most
$$
 |B'|\big(\log(u+1)+qm+O(1)\big)
       +|B| b(D_m)-|B|\theta(m+p).
$$
Choose $\eta$ sufficiently small in terms of the
initial bounds and $\epsilon$. As $\theta-q=1$,
the supposed violation makes this at most
$-|B|\epsilon N/2$ for large $N$.

There are only finitely many choices of all three
bases and of the real replacements. Fix them on a
subsequence. Project to the minimum coordinate basis
to identify the subspace with rational space. This
keeps the vectors integral with the same height bound.
The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
forces a proper rational subspace on a further infinite
subsequence, contradicting minimality. In dimension
one the product formula suffices. This proves (2).

## 4. Disjoint intervals before a first meeting

For (1) take $u_i=S^i x,\ v_i=S^i w$ on $0\le i\le n$.
The duration of the second list is $O(n)$, so
$\log w=O_x(n)$ by the affine identity and the
bound on $u_n$. Applying (2) to the whole pair,
where $D_n=0$, gives $K\to\infty$.

Suppose (1) fails on a subsequence. We may then
assume $R=n/(1+|e|)\to\infty$ and $K=O(\log R)$.
Put $s_0=\lceil\sqrt{n(1+|e|)}\rceil$. We exhibit
at least a fixed positive multiple of $\log R$
disjoint intervals, each requiring a number of
changes tending to infinity. In either case below
a bounded number on a sequence of chosen intervals
would permit (2) with $N=s$, the scale of the
chosen interval.

If the $u_i$ are distinct, then
$$
 w\le 2^e x\prod_{i<n}(1+1/(3u_i)),
 \qquad\log w\le |e|+O_x(\log(n+1)).
$$
The product bound follows by comparing the two
expressions at the common terminal. The second
estimate uses the harmonic sum over distinct
positive integers. Take intervals from $s$ to $4s$,
$s=4^j s_0$, $j\ge0$, $4s\le n$. At the left end
both log heights are at most $qs+o(s)$, at the right
at most $4qs+o(s)$, by $Sz+1\le(3/2)(z+1)$.
Even dropping the incoming valuation, (2) would
give $3s\le5qs+o(s)$, impossible since $3^5<2^8$.

Otherwise the first path is eventually periodic
with mean gap $\gamma\le2$ by the lap product.
Let $M$ bound its gaps. Use intervals from $n-2s$
to $n-s$ with $s=2^j s_0$, $j\ge0$, $2s\le n$.
For $t=s,2s$ the duration of the last $t$ gaps on
the second path is at most
$$
       \gamma t+O_x(1)+|e|+(M-1)K .
$$
Indeed each earlier differing gap reduces the
duration relative to the first path by at most
$M-1$. Inverting from the common bounded terminal
gives $\log v_{n-t}\le(2-\theta)t+o(s)$.
The first path is bounded throughout. Thus (2)
would give $s\le(2-\theta)s+o(s)$, also impossible.

In either case there are $\gg\log R$ intervals
because $n/s_0$ is asymptotic to $\sqrt R$.
Consecutive intervals share at most an endpoint
and no gaps. If $K=O(\log R)$, one interval per
pair of paths has a bounded number of changes.
The contradictions just obtained prove (1).
