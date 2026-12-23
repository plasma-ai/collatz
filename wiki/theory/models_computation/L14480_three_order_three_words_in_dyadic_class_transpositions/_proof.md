---
name: theory/models_computation/L14480_three_order_three_words_in_dyadic_class_transpositions/_proof
desc: |
  Four swaps give a three-cycle and a permutation
  supported on one of its classes. Conjugation gives
  independent powers on the three classes. Prefix
  replacement on binary streams preserves the action.
tags: []
sources: []
created: 2026-12-23T04:44:46Z
updated: 2026-12-23T04:44:46Z
---

# theory/models_computation/L14480_three_order_three_words_in_dyadic_class_transpositions/_proof

***

We prove the [statement](_index.md) directly. Write
$r(m)=r+m\mathbb Z$ and $[A,B]$ for the canonical
transposition of disjoint classes $A,B$. Products act
from right to left.

## Four swaps

Put $C_i=i(4)$ for $0\le i<4$ and take
$$
 g=[C_0,C_1][C_1,C_2],\qquad
 t=[4(8),8(16)][0(8),4(8)].
$$
Writing $4y+i$ as $(i,y)$, the map $g$ cycles $0,1,2$
in that order and preserves $y$. It fixes $C_3$ pointwise.
The map $t$ fixes every point outside $C_0$. Write its
action on $C_0$ as $(0,y)\mapsto(0,u(y))$. For $y=2j$,
the swaps take $8j$ first to $8j+4$, then to $16j+8$.
Thus $u(y)=2y+2$ for even $y$ and
$u^k(0)=2^{k+1}-2$ for $k\ge0$. In particular $t$ has
infinite order.

## Orders and the kernel

Write $t_i=g^itg^{-i}$ for $0\le i<3$. These permutations
have disjoint supports and each acts as $u$ in its own
class coordinate. Consequently $t_0^a t_1^b t_2^c$ gives
a faithful copy of $\mathbb Z^3$. Denote this permutation
by $T(v)$ for $v=(a,b,c)$, and set $R(a,b,c)=(c,a,b)$.
Then $gT(v)g^{-1}=T(Rv)$.

Take $v=(1,-1,0)$ and $h=T(v)g$. Then $gh=T(Rv)g^2$.
Both cubes are the identity since
$v+Rv+R^2v=0$, and both maps permute the three classes
in a cycle. Thus $g,h,gh$ have exact order three. But
$g^{-1}h=T(-1,0,1)$, writing out the vector entries.
On $C_2$ this acts as $u$, giving
$$
 (g^{-1}h)^k(2)=4u^k(0)+2=2^{k+3}-6 .
$$

The vectors $v,Rv$ generate the full zero-sum lattice,
since $(a,b,-a-b)=av+(a+b)Rv$. Their permutations belong
to $\langle g,h\rangle$ by $hg^{-1}=T(v)$ and conjugation.
Every word has form $T(w)g^j$ with $w$ in that lattice
and $j$ taken modulo three. The action on the classes
determines $j$, and faithfulness determines $w$. This
proves the semidirect product description.

## Binary streams

Read each integer in base two, low bit first, using its
residues modulo all powers of two. This embeds the integers
as a dense subset of the binary streams, since each finite
prefix occurs. Replacing the prefix for $r(2^a)$ by the
prefix for $s(2^b)$ sends the expansion of $r+2^ak$ to
that of $s+2^bk$, including for negative $k$. Interchanging
the two prefixes and fixing the complement defines a
homeomorphism in $V$. The complement splits into finitely
many cylinders by cutting at the longer length. Identities
on the integers extend by continuity and nonidentities
retain their integer witnesses. Acting on the first stream
alone embeds this action in $nV$.

The four first-stream prefixes of length two give a common
partition permuted by the generators. If some finite brick
partition also allowed both generators to act by canonical
prefix replacement on every brick, inverses and products
would do the same. A word fixing each brick setwise would
then leave every prefix and every tail unchanged. The group
would embed in a finite symmetric group, contradicting the
orbit above.
