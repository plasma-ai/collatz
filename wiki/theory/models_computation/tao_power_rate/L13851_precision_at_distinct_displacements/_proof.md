---
name: theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_proof
desc: |
  The Subspace Theorem bounds the weights on each
  rational subspace. Successive kernels separate
  classes of real differences without dropping any
  prime divisibility. A path through the displaced
  integers gives the height bound.
tags: []
sources: []
created: 2026-12-13T20:02:45Z
updated: 2026-12-13T20:02:45Z
---

# theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_proof

[[theory/models_computation/tao_power_rate/L13851_precision_at_distinct_displacements/_index|..]]

***

Use the notation of the statement. All logarithms
are binary. Put $\theta=\log 3$.
We use the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
only with fixed dimension and fixed rational forms.

## 1. Weights on rational subspaces

Suppose the integer gap bound fails by $\epsilon N$
along a sequence, with $\epsilon>0$ fixed. Take a
subsequence with a fixed number $m$ of entries, a
fixed tree and $|E_i|\le 2^{KN}$ for some fixed $K>0$.
Choose a rational subspace of least dimension in
$\mathbb Q^m$ containing infinitely many terms and
keep those terms. Let $V$ be its dual. The coordinate
forms $v_i$ for $1\le i\le m$ are nonzero and distinct.
Put $v_0=0$. Each nonzero $v\in V$ vanishes at most
finitely often and $v(E)$ has bounded denominator.

By diagonal extraction over the countable space of
forms we may take the limits, for $v\ne0$,
$$
 a_p(v)=\lim\frac{(\log p)v_p(v(E))}{N},\qquad
 c(v)=K-\lim\frac{\log|v(E)|}{N}.
$$
The size and denominator bounds put them in $[0,K]$.
For any of these weights $w$, set $w(0)=+\infty$.
The spaces $V_{w,s}=\{w\ge s\}$ are rational subspaces
by the triangle inequalities. For $W\le V$ put
$$
 w(W)=\int_0^K\dim(W\cap V_{w,s})\,ds,\qquad
 L_V(W)=K\dim W-c(W)-\sum_{p\in\mathcal P}a_p(W).
$$
There are only finitely many jumps by dimension. The
integral equals the largest sum of weights over bases
of $W$. Extend bases from smaller spaces to larger
ones in the nested family to attain every bound at once.

For all rational subspaces we have
$$
                         L_V(W)\ge0 .                           \tag{1}
$$
Indeed for any fixed nonzero $W$ take the values of
one rational basis on $E$ and clear fixed denominators.
Use these integer vectors of norm $2^{O(N)}$ in the
Subspace Theorem. At each $p$ use a maximizing basis
for $a_p(W)$ and at infinity use one for $c(W)$, written
as linear forms on these vectors. The log of the
product of the local absolute values divided by $N$
tends to $L_V(W)$. A negative limit would make that
product at most a fixed negative power of the norm.
The resulting recurring proper rational subspace gives
a nonzero form of $V$ vanishing infinitely often.
In dimension one use the product formula.

## 2. A space with one basis vector per entry

For a nonempty subset $A$ of the positive indices
let $F_A$ have basis $e_i$, $i\in A$. Include $0$
when making classes but give it no basis vector.
For $0<s\le K$ partition $A\cup\{0\}$ by equality
of the images of $v_i$ modulo $V_{c,s}$. Use the
following nested spaces on $F_A$:
$$
 \begin{aligned}
 (F_A)_{a_p,s}
    &=\langle e_i:a_p(v_i)\ge s\rangle,\\
 (F_A)_{c,s}
    &=\left\{u:\sum_{i\in B}u_i=0
              \text{ for every class }B\text{ omitting }0\right\}.
 \end{aligned}
$$
At zero use $F_A$. Define $L_{F_A}$ by the same
integrals as before. We claim
$$
                  L_{F_A}(W)\ge0\qquad(W\le F_A).               \tag{2}
$$
The point of (2) is that no coordinate is lost even
when the $v_i$ are dependent.

A linear map $G:W\to V$ preserving each level of
each family satisfies
$$
 L_{F_A}(W)\ge L_{F_A}(\ker G)+L_V(GW)
                \ge L_{F_A}(\ker G).                          \tag{3}
$$
Indeed the dimension of the intersection with a level
is the corresponding kernel dimension plus the image
dimension there, and this image lies in the target level.
Integrate and use (1). The same reasoning applies to
any target already satisfying (2).

## 3. Successive kernels

Prove (2) by induction on $|A|$. For one index
$e_i\mapsto v_i$ preserves all levels and is injective.
Otherwise put
$$
        t=\min_{i,j\in A,\ i\ne j} c(v_i-v_j).
$$
Split $A$ into classes $A_1,\ldots,A_k$ by equality
modulo $\{c>t\}$, including zero in this subspace.
Here $k\ge2$. Choose a rational linear functional
$\lambda$ on $V$ vanishing on this subspace and
separating the $k$ images. Only finitely many proper
hyperplanes in the dual of the quotient are excluded.
Write $d_i=\lambda(v_i)$. Starting with any $W_0\le F_A$
take
$$
 G_j(u)=\sum_{i\in A}d_i^j u_i v_i,\qquad
 W_{j+1}=\ker(G_j|_{W_j}),\qquad 0\le j<k ,
$$
with $d_i^0=1$.

Each $G_j$ on $W_j$ preserves all levels. For the
prime weights this follows from the coordinate supports.
At a real level $s>t$ every class omitting zero lies
in one $A_h$. On it $d_i^j$ is constant, so its weighted
coefficients sum to zero and its contribution is a
combination of differences in $V_{c,s}$. The class
containing zero contributes only forms in $V_{c,s}$.
At $0<s\le t$ all of $A$ has a common image. If this
image is nonzero the needed zero sum for $j=0$ follows
from the level condition, and for $j>0$ it follows on
all of $W_j$ from
$$
             \sum_{i\in A}d_i^j u_i=\lambda(G_{j-1}(u))=0 .
$$
By (3), $L_{F_A}(W_0)\ge L_{F_A}(W_k)$.

On $W_k$ the Vandermonde matrix on the $k$ distinct
values of $d_i$ gives
$$
               \sum_{i\in A_h}u_i v_i=0
                           \qquad(1\le h\le k).                \tag{4}
$$
Now each coordinate projection from $W_k$ to $F_{A_h}$
preserves all levels. At the primes this is immediate.
For $s>t$ every class omitting zero was already in
one child. At $0<s\le t$ reduce (4) modulo $V_{c,s}$.
A nonzero common image forces the sum of the coefficients
in that child to vanish. A zero image imposes no condition.
Apply (3) to the projections successively, restricting
each to the preceding kernel. The targets satisfy (2)
by induction and the final kernel is zero. This proves (2).

## 4. The integer bound

Use the full set $A$ of $m$ indices. At level $s$ let
$r_s$ count the classes omitting zero. The real level
in $F_A$ has dimension $m-r_s$. In any spanning tree
the edges with $c(v_i-v_j)\ge s$ form a forest within
the classes and number at most $m-r_s$. Integration
and (2) give
$$
 \sum_{ij\in\mathcal T} c(v_i-v_j)
     +\sum_{p\in\mathcal P}\sum_{i\in A} a_p(v_i)
                         \le mK.
$$
Inserting the limits cancels $mK$ and contradicts
the assumed violation. This proves the integer bound.

## 5. The orbit calculation

Enlarge $\mathcal P$ to include two and three.
With $y_i=d_i/c_i$, $C=\prod_{i\in I}c_i$ put
$$
 Z_h=2^{A_h}3^{n-h}x_h,\qquad
 E_i=C\,2^{A_i}3^{n-i}(x_i-y_i).
$$
Here each $E_i$ belongs to a list entry, including at
repeated dates. These integers are nonzero and distinct.
We have $\log C=o(N)$ and
$Z_{h+1}/Z_h=1+1/(3x_h)\le4/3$, so their sizes
are at most $2^{O(N)}$.

Use the path from zero through these entries in list
order. Its first edge to $i$ has log length at most
$\log Z_i+o(N)$. For successive entries $i\le j$,
telescoping the increases and dividing by the later
value gives
$$
 \frac{|E_j-E_i|}{CZ_j}
 \le\sum_{i\le h<j}\frac1{3x_h}
      +\frac{|y_i|}{x_i}+\frac{|y_j|}{x_j}
 \le 2^{-\min_{i\le h\le j}H_h+o(N)} .
$$
Also
$$
 B(E_i)\ge A_i+\theta(n-i)+B(c_i x_i-d_i).
$$
The first two terms cancel against the corresponding
terms in $\log Z_i$. Using $\log x_i\le H_i$ gives
the asserted sum of rises.
