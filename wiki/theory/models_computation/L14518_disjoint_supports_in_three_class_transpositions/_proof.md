---
name: theory/models_computation/L14518_disjoint_supports_in_three_class_transpositions/_proof
desc: |
  Replace the disjoint pair by its product on the orbit graph.
  Unequal supports give vertices of degree one. For equal supports,
  compare the partitions into four classes and two. Either
  a block index is invariant or their product maps a periodic
  set properly into itself.
tags: []
sources: []
created: 2026-12-24T02:02:54Z
updated: 2026-12-24T02:02:54Z
---

# theory/models_computation/L14518_disjoint_supports_in_three_class_transpositions/_proof

[[theory/models_computation/L14518_disjoint_supports_in_three_class_transpositions/_index|..]]

We prove the [claim](_index.md) on all of $\mathbb Z$ using
only the arithmetic of residue classes. Write $r(m)=r+m\mathbb Z$
with $0\le r<m$. Call a union of classes modulo some common
positive integer periodic.

## 1. Two involutions on the orbit graph

Let $\tau_1,\tau_2$ have disjoint supports. Set
$\sigma=\tau_1\tau_2$, $\tau=\tau_3$ and $T=\tau\sigma$,
applying $\sigma$ first. At every point at most one of the
first two generators moves it, in which case $\sigma$ gives
that move. Thus replacing them by the involution $\sigma$
preserves the undirected orbit graph after loops and duplicate
edges are dropped. In particular the orbits are unchanged.

We first construct a residue class in the support meeting each
orbit at most twice. If the supports of $\sigma$ and $\tau$
differ, their symmetric difference is nonempty and periodic.
Choose a class it contains. Its points have degree one. A connected graph of maximum degree
two has at most two such vertices, since a path joining two
of them already exhausts the component.

For equal supports write their common value as $\Sigma$.
We will use the following test for a periodic $U\subseteq\Sigma$.
If
$$
                 T(U)\subsetneq U,                             \tag{1}
$$
then $U\setminus T(U)$ meets each orbit of the powers of $T$
at most once. Indeed every positive iterate of a point of $U$
lies in $T(U)$. Each orbit of the two involutions is the union
of at most two such orbits, since $\sigma T\sigma=T^{-1}$ and
$\tau=T\sigma$. Moreover $T(U)$ is periodic. A swap sends a
periodic set to a periodic set by splitting its input classes
according to the common parameter modulo a period, leaving
the part outside its support fixed. Thus any residue class
in $U\setminus T(U)$ meets each $G$-orbit at most twice.

## 2. Comparing the two partitions

Write
$$
 \Sigma=A\sqcup B=C_1\sqcup C_2\sqcup C_3\sqcup C_4 .
$$
Here $\tau$ exchanges $A=r(a)$ and $B=s(b)$, while $\sigma$
pairs the four classes of the disjoint generators.

If $A$ is contained in a single $C_i$, the partner of $C_i$
lies in $B$, as do the two other classes. Hence $\sigma(A)$
is a proper subset of $B$, and (1) holds for $U=A$. The same
applies with $A,B$ reversed. Assume henceforth that each
side meets at least two of the four classes.

If no $C_i$ meets both sides, each side splits into two classes.
In the parameter $t$ of $r+at$ or $s+bt$ these are the parity
classes. Indeed two proper classes partitioning $\mathbb Z$
have reciprocal moduli summing to one, so both moduli are two.
On either side the subclass $t=2k+e$, $e\in\{0,1\}$, has
canonical parameter $k$, since for instance $0\le r+ae<2a$.
Consequently $\lfloor t/2\rfloor$ is preserved by both
involutions. Taking $r(2a)$ gives one point per block.

## 3. A class meeting both sides

Suppose one of the four classes, $C=C_i=u(c)$, meets both
$A$ and $B$. In its parameter the intersections partition
$\mathbb Z$ into two proper classes. The congruence
$u+ct\equiv r\pmod a$ has modulus $a/\gcd(a,c)$ in $t$,
giving
$$
 \frac{a}{\gcd(a,c)}=\frac{b}{\gcd(b,c)}=2 .
$$
In the parameters of $A$ and $B$ the respective intersection
moduli are therefore
$$
 \frac{c}{\gcd(a,c)}=\frac{2c}{a},\qquad
 \frac{c}{\gcd(b,c)}=\frac{2c}{b}.
$$
Both are odd by cancellation of the gcd, and both exceed one
since neither side is contained in $C$.

In a partition of $\mathbb Z$ into at most four proper residue
classes, an odd modulus $d$ can only be three. Indeed every
other modulus must share a prime with $d$, since classes of
coprime moduli intersect. If $3\nmid d$, all moduli are at
least five, giving total density at most $4/5$. If $3\mid d$
and $d>3$, then $d\ge9$ and the
other moduli are three or at least five. Three further moduli
equal to three already use all the density, while otherwise
the total density is at most $1/9+2/3+1/5<1$. This proves
the assertion by counting in a common period.

Intersecting the four classes with either side gives just
such a partition in its parameter, after removing empty
intersections. Thus $2c/a=2c/b=3$. Write $a=b=2h$, $c=3h$.
Both $r,s$ agree with $u$ modulo $h$ and are distinct modulo
$2h$, so $\Sigma=v(h)$ with $0\le v<h$. Change coordinates
by $x=v+hy$. Every class in $\Sigma$ has modulus divisible by
$h$, and a canonical residue $v+he$ modulo $hm$ becomes the
canonical residue $e$ modulo $m$, with the parameter unchanged.
In $y$ the involution $\tau$ exchanges $2t$ and $2t+1$.

The four classes in $y$ partition $\mathbb Z$ and one has
modulus three. Each other modulus is divisible by three,
since otherwise the corresponding class would intersect
the first. The three remaining classes therefore divide
between the two remaining residues modulo three, one on
one side and two on the other. The latter two are the halves
modulo six by the same two-class argument as in Section 2.
Denote the split residue by $W$ and put
$U=\mathbb Z\setminus W$ in these coordinates.

If $\sigma$ pairs the two whole classes, it pairs the two
halves of $W$ together. Both swaps preserve $\lfloor y/6\rfloor$,
as does $\tau$, so $0(6)$ gives one point per block.
Otherwise $\sigma(U)=W$. Each point of $W$ moves by one
under $\tau$, so $\tau(W)\subset U$. This inclusion is
strict since $\tau(W)$ occupies two residues modulo six
and $U$ occupies four. Now (1) applies. In both cases the
selected class pulls back to a class in $\Sigma$.

## 4. Separating the points of one class

All choices so far use finite operations on periodic sets,
so they effectively give a class $P$ meeting each orbit
at most twice. If two distinct points $x,y\in P$ lie in
one orbit, take a word $g$ in the generators with $g(x)=y$.
Choose a multiple $m$ of the modulus of $P$ with $m>|x-y|$.
The set
$$
           (x+m\mathbb Z)\cap g^{-1}(y+m\mathbb Z)
$$
is periodic by the same argument as in Section 1 and
contains $x$. Choose a residue class $Q$ in this set.
Then $Q$ and $g(Q)$ are disjoint subsets of $P$. Two
points of $Q$ in one orbit would therefore give at least
four points of $P$ in it. Hence $Q$ works. If there is
no such pair in $P$, take $Q=P$.

Each canonical swap preserves $\mathbb N_0$ since both
entries are nonnegative exactly for parameters $t\ge0$.
Thus the nonnegative part of $Q$ lies in the required
support and has all its points in distinct orbits.
