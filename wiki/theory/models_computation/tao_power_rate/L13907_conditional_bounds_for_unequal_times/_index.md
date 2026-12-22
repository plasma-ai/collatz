---
name: theory/models_computation/tao_power_rate/L13907_conditional_bounds_for_unequal_times
desc: |
  Assuming the effective Subspace Theorem in L13653, a
  first meeting at a strict record on one path requires unequal
  remaining times on at least a constant times
  sqrt(n ln ln n / ln ln ln n) rows.
tags: []
sources: []
id: L13907
statement: |
  Conditional on the provisional effective Subspace Theorem
  L13653. Let S be odd return under the positive shortcut T.
  Align n odd returns ending in the first equality of two
  paths u,v at y. Require distinct u departures. Use binary
  logs except ln. Let m count rows before the meeting with
  unequal remaining shortcut times and r count runs of
  such rows with equal rows on both sides before contact.
  R is the maximum log(u_i/y) at equal rows including n.
  Put L=min(R,log u_0), also admitting log v_0 in the minimum
  for distinct v departures. Write theta=log 3, a=theta-1,
  f=ln ln n/ln ln ln n. As n tends to infinity with L=o(n),
  n f/3 <= m R + (a m - R)_+^2/(4a) + o(m(R+m)).
  For m=o(n), n f/3 <= max_{0<=t<=r} t(R+a(m-t))+o(r(R+m)).
  For R=o(sqrt(n f)), m >= (sqrt(4/(3a))-o(1))sqrt(n f).
  For L<=n^(c+o(1)), 0<=c<1, m >= ((1-c)/(3 ln theta)-o(1))
  times f ln n, also for r if m<=n^(c+o(1)).
  [map: odd returns of shortcut T]
status: proved
tier: 0
depends_on: [L13653]
created: 2026-12-16T07:11:45Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13907_conditional_bounds_for_unequal_times

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13907_conditional_bounds_for_unequal_times/_proof|_proof]]: Group whole runs between equal rows. Use weighted bases
at two and three and descend through rational subspaces
with explicit control of the coefficient heights.

***

**At a first meeting, suppose the odd departures on the
first path are distinct and none exceeds the meeting site.
Then the remaining shortcut times must differ on at
least $(\sqrt{4/(3\log_2(3/2))}-o(1))\sqrt{n f(n)}$ of the
$n$ odd departures. Here $f(n)=\ln\ln n/\ln\ln\ln n$.
The estimate assumes the provisional effective Subspace
Theorem in L13653.**

Use binary logarithms except for $\ln$. On positive odd
integers put
$$
 g(x)=\nu_2(3x+1),\qquad Sx=(3x+1)2^{-g(x)},\qquad
 G_j(x)=\sum_{i=0}^{j-1}g(S^ix).
$$
Thus $G_j$ is the number of steps of the shortcut
$T(2x)=x$, $T(2x+1)=3x+2$ in $j$ odd returns.
Let $u_j=S^ju_0$ and $v_j=S^jv_0$ first agree at $j=n$.
Write $y=u_n=v_n$. Assume $u_0,\ldots,u_{n-1}$ are
pairwise distinct. Both starts may vary with $n$.

Count a row $0\le j<n$ as unequal if
$$
                    G_{n-j}(u_j)\ne G_{n-j}(v_j).
$$
Let $m$ count unequal rows and $r$ count maximal runs of
unequal rows with an equal row on each side strictly before
$n$. Put
$$
 \theta=\log 3,\qquad \alpha=\theta-1,\qquad
 R=\max_{0\le j\le n}\log(u_j/y),\qquad D=R+m .
$$
One can also take the maximum just over the equal rows
and $n$. Set $L=\min(R,\log u_0)$. If $v_0,\ldots,v_{n-1}$
are pairwise distinct one may include $\log v_0$ in this
minimum.

Assume [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]].
Along any sequence with $n\to\infty$ and
$L=o(n)$,
$$
 \boxed{\displaystyle
   \frac{n f(n)}3
       \le mR+\frac{(\alpha m-R)_+^2}{4\alpha}+o(mD) .}         \tag{1}
$$
Here $x_+=\max(x,0)$. In particular, if
$R=o(\sqrt{n f(n)})$ then
$$
             m\ge\left(\sqrt{\frac4{3\alpha}}-o(1)\right)
                                      \sqrt{n f(n)}.            \tag{2}
$$
When $m=o(n)$ the stronger estimate is
$$
 \boxed{\displaystyle
  \frac{n f(n)}3
       \le \max_{0\le t\le r} t\big(R+\alpha(m-t)\big)+o(rD).}   \tag{3}
$$
The maximum in (3) may be taken over integers.

For fixed $0\le c<1$, if $L\le n^{c+o(1)}$, then
$$
           m\ge\left(\frac{1-c}{3\ln\theta}-o(1)\right)
                                         f(n)\ln n .           \tag{4}
$$
If also $m\le n^{c+o(1)}$, the same lower bound holds for
$r$.

For example, fix an escaping odd $a$ and suppose an odd $z$
first enters the ray $(S^ja)_{j\ge0}$ at $S^iz=S^ka$.
Use the last $n=\min(i,k)$ returns of each path. If
$k\to\infty$, $i=k+O(\sqrt{k\log k})$ and $z\le k^{O(1)}$,
then $L=O(\log n)$, so (4) holds with $c=0$. Without a
size bound on $z$, one still has $L\le n^{1/2+o(1)}$.
For any fixed $0<\epsilon<1/2$, apart from
$O_{a,\epsilon}(1)$ initial rows, the larger site divided
by the smaller is at least $2-\epsilon$ at unequal rows
and at most $1+\epsilon$ at equal rows, for large $k$.
These bounds restrict possible entrances. They do not
assert that such entrances occur.

## Roadmap

The record-height bound assumes the effective Subspace Theorem
in L13653. It applies to paths that meet.
