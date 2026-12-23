---
name: theory/models_computation/tao_power_rate/L14452_pitman_endpoints/_proof
desc: |
  The last differing step reaches a strict new low on one walk.
  This bounds its state by a geometric sum. Comparing the two
  words in the coordinate x+1 bounds the partner. The common
  parity suffix then forces equality.
tags: []
sources: []
created: 2026-12-23T03:39:10Z
updated: 2026-12-23T03:39:10Z
---

# theory/models_computation/tao_power_rate/L14452_pitman_endpoints/_proof

***

We prove the [[theory/models_computation/tao_power_rate/L14452_pitman_endpoints/_index|endpoint and minimum statements]]
by comparing two parity words. We need only their affine
formulas, the last upward exits of the common path and the
upper bound on both starts.

## 1. Reading the last exits

For the positive shortcut $T(2u)=u$, $T(2u+1)=3u+2$, let
$e_h$ be the parity of the departure $T^{h-1}x$, with one for
odd. Put $J_i=\sum_{h=1}^i e_h$, $D_i=2J_i-i$,
$A_i=-\min_{0\le j\le i}D_j$ and $P_i=D_i+2A_i$. All start
at zero. At every step $D$ rises by one or falls by one.
The step of $P$ is the same except at a strict new low of $D$,
when $A$ increases by one and $P$ rises.

Suppose $A_N=a$. Each $j=1,\ldots,a$ has a first time $h_j$
with $D_{h_j}=-j$. At this step $P$ rises from $j-1$ to $j$.
For $h_j\le t\le N$ we have $P_t\ge A_t\ge j$, so this is
the last upward exit from $j-1$ through time $N$. Thus $P$
and $a$ determine the word. Reverse those $a$ rises and keep
all other steps of $P$ to obtain $D$. This works also when
$a=0$, with no reversals.

A parity word of length $l$ selects one residue modulo $2^l$.
This is immediate for $l=0$. For $l\ge1$, suppose two starts
give the same first $l$ letters. Each common step
multiplies the state difference by $3^{e_h}/2$. Integrality
of the final difference forces the starting difference to be
divisible by $2^l$. Conversely congruence modulo $2^l$ gives
the same first parity and congruence modulo $2^{l-1}$ after
one step, and so on. There are $2^l$ residues and $2^l$ words,
so the correspondence is bijective.

Write $b=2/\sqrt3$. Take distinct positive integers $x,y\le b^N$
with equal $P$ paths through $N$. Since $b^N<2^N$, their words
differ, hence their depths differ. Name them so that
$$
                A_N(x)=a,\qquad A_N(y)=a-d,\qquad 1\le d\le a.
$$
The reversals for $y$ are the first $a-d$ reversals for $x$.
Thus at all $d$ differing steps $x$ has an even departure and
$y$ an odd one. The last such step is $h=h_a$, the first time
$D(x)$ reaches $-a$. Set
$$
              k=N-h,\qquad u=T^h x,\qquad v=T^h y .
$$
The common suffix of $k$ letters gives
$$
                            u\equiv v\pmod{2^k}.                  \tag{1}
$$

## 2. The state at a strict new minimum

First take any positive $x\le b^N$ and any time $h\ge1$ of a
strict new low $D_h(x)=-a$. For this calculation $h$ may
exceed $N$. Write $w$ for its first $h$ parities and $j$ for
the number of ones. Number their positions from the right,
starting at one, as $r_1<\cdots<r_j$. Composing the maps
$z\mapsto(3^e z+e)/2$ gives
$$
 T^h x=3^j2^{-h}x+Y(w),\qquad
 Y(w)=\sum_{i=1}^j 3^{i-1}2^{-r_i}.
$$
Indeed the addend of the one at $r_i$ undergoes $i-1$ further
multiplications by three and $r_i$ halvings including its own.
Every nonempty suffix has more zeros than ones, since $D_h$
is strictly below each earlier $D_t$. Thus $r_i\ge2i+1$ and
$$
             Y(w)<\sum_{i\ge1}3^{i-1}2^{-2i-1}=\tfrac12.
$$
As $2j=h-a$, we get
$$
            1\le T^h x<M+\tfrac12,\qquad
            M=b^{N-h}3^{-a/2}>\tfrac12.                          \tag{2}
$$
For $h\ge N+1$ this contradicts
$M\le b^{-1}3^{-1/2}=1/2$. Hence $A_i(x)=A_N(x)$ for every
$i\ge N$.

## 3. The partner at the last change

Return to the pair of section 1, so $M=b^k3^{-a/2}$. Bound
$u,v$ from above by running both prescribed words through time
$h$ from the real value $b^N$. These affine maps are increasing.
In the coordinate $s=z+1$ the even and odd updates are
$$
                 s\mapsto(s+1)/2,\qquad s\mapsto3s/2.
$$
Let $s_t,s'_t$ be these real coordinates for the words of
$x,y$, respectively. Both start at $b^N+1$. If $s'_t\le c s_t$
with $c\ge1$, a common step preserves the inequality. A
step with the first departure even and the second odd gives
$$
             s'_{t+1}\le3c(s_{t+1}-1/2)\le3c s_{t+1}.
$$
After the first $d-1$ changes we may take $c=3^{d-1}$. Retain
the subtraction at the last change. Since $s_h=M+Y(w)+1$,
$$
     v+1\le s'_h\le3^d(M+Y(w)+1/2)
                 <3^a(M+1)<6b^{2k}.                            \tag{3}
$$
For the last inequality, (2) gives $3^{a/2}<2b^k$ and hence
$3^a(M+1)=3^{a/2}b^k+3^a<2b^{2k}+4b^{2k}$.

If $k\ge5$, then $(3/2)^k>6$, so $6b^{2k}<2^k$. Both $u$ and
$v$ lie below $2^k$ by (2) and (3). Congruence (1) forces
$u=v$.

## 4. The five short suffixes

For $1\le k\le4$ we have
$M\le b^4/\sqrt3=16/(9\sqrt3)<3/2$, so $u=1$. Also
$3^a<4b^{2k}$ by (2). For $k\le2$ the right side is at most
$64/9<9$, so $a=1$. For $k\le4$ it is at most
$1024/81<27$, so $a\le2$.

Use (3) with the largest allowed $a$, since
$3^{a/2}b^k+3^a$ increases with $a$. The last column keeps
only the positive integers in range congruent to $1$ modulo
$2^k$.

$$
 \begin{array}{c|c|c|c}
 k & \text{strict upper bound on }v+1 &
        \text{upper bound on }v & \text{candidates}\\ \hline
 1 & 5                 & 3  & 1,3 \\
 2 & 3+4/\sqrt3<6      & 4  & 1 \\
 3 & 9+8/\sqrt3<14     & 12 & 1,9 \\
 4 & 9+16/3<15         & 13 & 1
 \end{array}
$$
None is $2$ modulo three, as required by the last odd step
$T(2z+1)=3z+2$ on the second word. These lengths cannot occur.

If $k=0$, then $3^a<4$ forces $a=d=1$. Only the last letter
differs, so $x\equiv y\bmod 2^{N-1}$. For $N\ge2$ this is
impossible since $b^N\le2^{N-1}$ by $3^{N/2}\ge2$. For $N=1$
there is only one positive start in range.

## 5. Meeting and continuation

Thus distinct starts with the same observation meet at $h$.
They could not have met earlier since their parities differ
at departure time $h-1$. Their sites and parity increments
agree from time $h$ onward. Both depths are constant from
time $N$ by section 2. The subsequent steps of each $P$ are
therefore the common steps of $D$. Equality of $P_N$ gives
equality of the whole future path.
