---
name: theory/models_computation/tao_power_rate/L13873_exact_depth_predecessors/_proof
desc: |
  An all-odd inverse word detects the first distinct trit.
  Lift indices count its witnesses. A sequence of transpositions
  proves sharpness when the parity loss is unbounded.
tags: []
sources: []
created: 2026-12-15T02:22:21Z
updated: 2026-12-15T02:22:21Z
---

# theory/models_computation/tao_power_rate/L13873_exact_depth_predecessors/_proof

[[theory/models_computation/tao_power_rate/L13873_exact_depth_predecessors/_index|..]]

***

Use the notation of the statement. The first calculation gives the exact depth of the first error. The last construction concerns modified maps only.

## The first depth with errors

Each site $y$ has even parent $2y$. If $y\equiv2\pmod3$ it also has
odd parent $p=(2y-1)/3$ under $T$ and $P^{-1}p$ under $F$.
Counts at depth $d+1$ sum the depth $d$ counts at these parents.
An inverse word for $T$ with $a$ odd choices is admissible on one class
modulo $3^a$. After $i$ steps with $b$ odd choices the current value has
form $(2^i y-c)/3^b$. The next odd choice fixes one more ternary digit
since $2^i$ is a unit modulo $3$. Every integral parent is positive.
Thus $D_d$ depends only on the argument modulo $3^d$. Starting with
$D_0^F=D_0=1$, parent recursion proves sufficiency of the congruence
since $D_d(p)=D_d(P^{-1}p)$ for $d\le h$.

For a changed odd $x$ let $k_x=v_3(Px-x)$, constant on its family.
Put $r=k_x+1$, $x_j=A^jx$, $p_j=A^jPx$ and $y_j=F(x_j)=4^jF(x)$.
In $D_r(x_j)-D_r(p_j)$ every word except the all-odd word cancels.
An odd inverse multiplies the value plus one by $2/3$, giving
$$
D_r(x_j)-D_r(p_j)=
[x_j\equiv-1\pmod{3^r}]-[p_j\equiv-1\pmod{3^r}].
$$
Each indicator selects one class of $j$ modulo $3^r$. Indeed
$A^jt-t=(4^j-1)(3t+1)/3$ and $v_3(4^j-1)=1+v_3(j)$ for $j>0$.
The latter holds by expansion for $3\nmid j$, and cubing adds one to
the valuation by factoring the difference of cubes. Applying this to
index differences gives a full period of distinct residues. The two
classes are disjoint since $v_3(x_j-p_j)=r-1$.

If $F\ne T$, let $k$ be the minimum $k_x$. Counts agree through $k+1$.
At depth $k+2$ the even parent cancels at every site. At $F(x)$ the
error is $D_{k+1}(x)-D_{k+1}(Px)$, zero unless $k_x=k$.
Each root with $k_x=k$ therefore contributes exactly
$$
\frac{2}{3^{k+1}}\log_4 X+O_{x,F}(1)
$$
erroneous sites through $X$, since $y_j=4^jF(x)$ and different odd
inputs have distinct images. This proves both necessities, even with
separate lower limits.

For any $N$ distinct roots with $k_x=r-1$, minimal or otherwise,
parent recursion at $y_j$ forces an error at one of
$$
(r,x_j),\qquad (r,2y_j),\qquad (r+1,y_j)
$$
on each of the two classes. These pairs of depth and site are disjoint
across roots and indices by parity at depth $r$ and odd injectivity.
All three sites lie in $[1,X]$ for $0\le j\le\log_4 X-O_{x,F}(1)$
since each grows proportionally to $4^j$. Hence
$$
\liminf_{X\to\infty}\frac{E_r(X)+E_{r+1}(X)}{\log_4 X}
\ge\frac{2N}{3^r}.
$$
Logarithmic bounds at these two depths allow only finitely many roots
with this valuation.

## Why finitely many depths suffice

On odds $F(x)\ge x$ and $|Px-x|\le x/q$ since
$2(F(x)-T(x))=3(Px-x)$. For $m>C$, prefix agreement at $x$ and
$F(x)$ gives the same first $m-C-1$ ordinary parities from $F(x)$
and $T(x)$. Matching $s$ ordinary parities is equivalent to congruence
modulo $2^s$, by induction since each common branch multiplies the
difference by an odd number and divides by two. Thus
$2^{m-C}\mid Px-x$.

Suppose $k_x\ge H$. Put $B=2^{m+1}$ and $D=2^{m-C}3^H$.
Then $|Px-x|/D$ is a positive integer. For $m\le C$ it is an even
integer since it equals $2^{C-m}|Px-x|/3^H$ and $Px-x$ is even. Yet
$$
\frac{|Px-x|}{D}<\frac B{qD}\le\frac{q+1}{q}<2.
$$
Thus $m>C$, $Px=x\pm D$ and $qD\le x<B\le(q+1)D$.
Since $q\ge3$, the minus image lies in $[B/2,qD)$ in the same octave.
The plus image lies in $[B,(q+2)D)$ in the next octave, below $2qD$,
where the required minimum doubles. Neither image can have valuation
at least $H$, and injectivity prevents a fixed image.

So $P$ sends the changed roots with $k_x\ge H$ injectively into those
with $k_x<H$. When $H=0$ there are no changed roots. Otherwise any
change forces $k<H$, so $k+2\le H+1$ and
$\liminf_{X\to\infty}E_{k+2}(X)/\log_4 X\ge 2/3^{k+1}$. Under the logarithmic
bounds there are finitely many roots for each $k_x=r-1$ with
$1\le r\le H$, hence finitely many changed roots in all.
All members of a family have the same next odd site, the odd part of
$F(x)$. An escaping orbit cannot use two members, since it would repeat
that site.

## Sharpness and examples

For $H>0$ put $D'=2^{m-C}3^{H-1}$. Now $B>(q+1)D'$. For each
sufficiently large $m$ choose
$$
x\equiv3\pmod4,\qquad
\max(B/2,qD')\le x<B-D'.
$$
The interval length is a fixed positive fraction of $B$ and $4\mid D'$.
Transpose $x,x+D'$ and all corresponding lifts under $P$, fixing
everything else. These roots lie in the same octave and have odd
$T$-images. Use one such pair or one pair in each large octave.
Disjoint families give a permutation commuting with $A$. The output
error at either root is $3D'/2\le\eta x$. Lifting multiplies the error
by $4^j$ and the input by at least $4^j$. The time to the next odd site
is unchanged, since either root output acquires exactly $2j$ factors of
two at level $j$.

For a root $t$ in this octave, $4^jt\le A^jt<4^j(t+1/3)<4^jB$,
so lifting adds $2j$ to its octave index. Hence at every input $t$,
$$
2^{\max(0,\lfloor\log_2 t\rfloor-C-1)}\mid F(t)-T(t).
$$
This suffices for prefix agreement. Indeed $F^s(t)\ge t/2^s$ and a
common ordinary branch loses at most one bit. Starting from equality,
induction gives $F^s(t)\equiv T^s(t)\pmod{2^{L-s}}$ for $0\le s<L$,
where $L=\max(0,\lfloor\log_2 t\rfloor-C)$.

All changed roots have valuation $H-1$, so counts agree through $H$.
One pair gives $E_{H+1}(X)=(4/3^H)\log_4 X+O(1)$. This coefficient
is minimal among nonidentity examples with finitely many changed roots
and agreement through $H$. A crossing between residue classes modulo
$3^H$ is necessary, and a finite permutation must cross at least twice.

For $\eta=1/4$ and $C=2$, one such pair is $27,31$. For the same
displacement and $C=8$, $H=4$ and the root permutation
$1947\mapsto2271\mapsto1951\mapsto1947$ illustrates why the image of
a high valuation matters. Its differences $324,-320,-4$ obey the bound
$|Px-x|\le x/6$ and are multiples of $4,8,4$ respectively. Extending
by lifts as above gives the required prefix agreement, yet
$v_3(324)=H$.

## The example with unbounded loss

### A seed and a sequence of pairs

Use the infinite repetition of $111011010$, with $1$ denoting an odd
input. Under $T$ each word of length $q$ specifies one residue modulo
$2^q$. Indeed, extensions of an admissible prefix by one more bit split
its class in two. Increasing the input by $2^q$ preserves those $q$
parities and increases the endpoint by $3^a$, where $a$ is the number
of ones. This proves the assertion by induction from the empty word.

Choose an integer $L\ge1$ with
$$
3^h2^{9-L}\le\min(1/6,2\eta/3).
$$
Set $G(0)=Q(0)=0$ and for $m\ge1$ put
$$
G(m)=\min\{G(m-1)+1,\lfloor m/2\rfloor,\max(0,\lfloor g(m)\rfloor)\},
\qquad Q(m)=m-G(m).
$$
Both $G$ and $Q$ have increments zero or one. The last two bounds in
the minimum tend to infinity, so $G$ cannot stabilize. Also $Q(m)\ge m/2$.

For $t=9+18n$ with $n\ge0$ take
$$
z=8\frac{2^t+1}{27}-1.
$$
This is integral since $2^9\equiv-1\pmod{27}$. Writing
$w=(2^t+1)/27$, the first four sites are $8w-1,12w-1,18w-1,27w-1$.
The first three are odd and the fourth is $2^t$, which reaches $1$.
Choose the least $n$ with $z>B$ and $m(z)\ge2(L+3)$. Then
$Q(m(z))\ge L+3$ for every allowed $g$.

Set $y_0=z$, $K_0=3$. At stage $i$ put
$$
m_i=m(y_i),\qquad K_{i+1}=Q(m_i)-L,\qquad
h_i=h+\lfloor G(m_i)/2\rfloor.
$$
Let $v_i$ be the least integer strictly above $y_i$ congruent to $y_i$
modulo $3^{h_i}$ whose first $9+K_{i+1}$ ordinary parities match the
repeated word. Put $y_{i+1}=T^9(v_i)$. The two required residues have
coprime moduli. Even if $y_i$ already meets both conditions, the next
solution is at most one full period away. Hence
$$
0<v_i-y_i\le 3^{h_i}2^{9+K_{i+1}}
\le 3^h2^{9-L}2^{m_i}\le\min(1/6,2\eta/3)y_i,
$$
using $3^{\lfloor G(m_i)/2\rfloor}\le2^{G(m_i)}$.

There are six odd steps per block. Their positive affine corrections give
$y_{i+1}>(729/512)v_i$. Thus $y_i<v_i<y_{i+1}$ and $K_{i+1}\ge K_i$
at every stage, starting with $K_1\ge3$. Removing a full block preserves
the infinite word. Inductively $y_i$ and $v_i$ share its first $K_i$
bits, so $2^{K_i}\mid v_i-y_i$.

### Swapping the outputs

Both members of each pair start with $111$ under $T$, so both are
$3\bmod4$ and are roots. The strict ordering of all pairs and uniqueness
of the root make the transpositions
$$
A^j y_i\longleftrightarrow A^j v_i\qquad(i,j\ge0)
$$
disjoint. Define $P$ by these transpositions and fix the remaining odds.
It commutes with $A$ because whole families are paired at equal levels.
Take $F=T\circ P$ on the odds and $F=T$ on the evens. The range and
lift assertions follow from $T(2t+1)=3t+2$ for $t\ge0$ and
$T(Ax)=4T(x)$ for odd $x$.
All changed inputs exceed $B$.

At level $j$ the two ordinary outputs are $4^jT(y_i)$ and $4^jT(v_i)$.
Both have exactly $2j$ factors of two, so the swap preserves the time
$1+2j$ to the next odd site. Other odd inputs have unchanged outputs and
all even steps are unchanged. The absolute output error at either member
is $4^j(3/2)(v_i-y_i)$, while the input is at least $4^jy_i$. This gives
the claimed displacement. In particular $F(x)\ge x/2$ for all $x$.

From $y_i$ the modified path goes to $T(v_i)$. At the interior odd
positions $1,2,4,5,7$ of the block, numbering from zero, the ordinary
triples are respectively $110,101,110,101,101$. The last triple uses
the next block, available since $K_{i+1}\ge3$. A changed root starts
with $111$ and any proper lift starts with $100$ since its output is
divisible by four. Thus no interior input changes. We obtain
$F^9(y_i)=y_{i+1}$. The $y_i$ grow geometrically and the intermediate
sites are at least $2^{-8}y_i$, proving escape.

One interchange of two families changes infinitely many inputs but
only two roots. Within each family the next odd value under $F$ is
constant. Two visits to the same family would repeat that value and
force periodicity. Here the path uses a fresh family at every block.
Geometric growth gives $O(1+\log X)$ pairs starting through $X$ and
$A^j u\ge4^ju$ gives $O(1+\log X)$ levels per root. This bounds the
number of changed inputs.

### Parity agreement from every start

For $x=A^j u$ with $u=y_i$ or $v_i$, the output error is divisible by
$2^{K_i+2j-1}$. We have $m(x)=m(u)+2j$ by
$A^j u=4^ju+(4^j-1)/3$, and $m(u)\le m_i+1$.
For $i\ge1$ the bound $T(t)\le2t$ gives
$y_i\le2^9 v_{i-1}<2^{10}y_{i-1}$, so $m_i\le m_{i-1}+10$.
Since $Q$ increases by at most one per index,
$$
Q(m(x))\le Q(m_{i-1})+11+2j=K_i+L+11+2j
\qquad(i\ge1).
$$
For $i=0$ we have $Q(m(x))\le m_0+1+2j$. Put
$C_0=\max(L+11,m_0+1)$ and $q(x)=\max(0,Q(m(x))-C_0)$.
At every input, including unchanged ones,
$$
F(x)\equiv T(x)\pmod{2^{\max(0,q(x)-1)}}.
$$

Fix any positive $x$. The lower bound $F(t)\ge t/2$ gives
$q(F^s x)\ge q(x)-s$. For $0\le s\le q(x)$ we have
$$
F^s x\equiv T^s x\pmod{2^{q(x)-s}}.
$$
Indeed the assertion starts at equality. For $s<q(x)$ both sites have
the same parity, so applying $T$ to both loses at most one bit. The local
congruence at $F^s x$ retains the remaining bits. This proves the
induction even when the orbit begins with arbitrarily many even steps.
Finally $G(m)\le g(m)+\max(0,\lceil-g(0)\rceil)$, so
$C=C_0+\max(0,\lceil-g(0)\rceil)$ gives the required length.

### Counts at fixed depth

The ordinary parents of $y$ are $2y$ and, only for $y\equiv2\pmod3$,
the odd integer $(2y-1)/3$. Starting from $D_0=1$, summing over parents
shows that $D_q(y)$ depends only on $y\bmod3^q$. Each odd inverse step
uses one ternary digit and an even inverse uses none.

For a permutation of the odds fixing residues modulo $3^a$, its inverse
also fixes those residues. Composing the odd rule with this permutation
replaces the odd parent by its inverse image and keeps the even parent.
At a given depth the sets of starts going through different parents on
the last step are disjoint, since the penultimate site is unique.
Induction on $q$ therefore gives equal counts through $a+1$. At the
step from $q$ to $q+1$ one needs only $q\le a$ digits of each parent.
Here $A^j v_i-A^j y_i=4^j(v_i-y_i)$ is divisible by $3^{h_i}$, so
$a=h$ works everywhere.

Fix $d\ge1$. Undo all pairs with $h_i<d-1$, including their lifts, and
call the resulting map $\widetilde F$. There are finitely many such pairs
since $m_i\to\infty$ and $G(m_i)\to\infty$. The remaining permutation
fixes residues modulo $3^{d-1}$, so $D_d^{\widetilde F}=D_d$.
If the counts at $y\le X$ differ, some start has endpoint $y$ for just
one of $F,\widetilde F$ at time $d$. At their first differing step the
common input $u$ is a removed lift, including level zero. With $r$ steps
left including that step, $1\le r\le d$ and $u\le2^r X$ since both maps
decrease by at most a factor two per step. There are $O_d(1+\log X)$
removed inputs through $2^dX$. For each $(u,r)$ the only possible
targets are $F^r(u)$ and $\widetilde F^r(u)$, regardless of how many
starts reach $u$. Taking their union proves the bound for distinct
targets.

### Why the loss cannot be bounded

Suppose the first $\max(0,m(x)-c)$ parities agreed everywhere for a
fixed nonnegative integer $c$. Write
$H=\max(0,\lceil\log_3(2^{c+1}/7)\rceil)$.
For odd $x$ with $m=m(x)>c$, the displacement gives $F(x)\ge x$.
Applying the assumed agreement at $x$ and at $F(x)$ shows that
$F(x)$ and $T(x)$ have the same first $m-c-1$ ordinary parities.
Thus $2^{m-c-1}\mid F(x)-T(x)$, so $2^{m-c}\mid Px-x$.
At $x=y_i$ this and the ternary congruence give
$$
2^{m-c}3^{h_i}\le v_i-y_i\le x/6<2^{m+1}/6.
$$
Hence $3^{h_i}<2^{c+1}/6\le(7/6)3^H$, forcing $h_i\le H$ for all
sufficiently large $i$. This contradicts $h_i\to\infty$.
