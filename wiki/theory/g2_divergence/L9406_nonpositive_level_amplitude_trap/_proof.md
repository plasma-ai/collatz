---
name: theory/g2_divergence/L9406_nonpositive_level_amplitude_trap/_proof
title: "Nonpositive-level integer amplitude trapping — proof"
desc: "Four shifted branch cases isolate the ordinary integer parity slack."
tags: []
sources: []
created: 2026-10-28T19:08:25Z
updated: 2026-10-28T19:08:25Z
---

# Nonpositive-level integer amplitude trapping — proof

***

Set $h=1/(a-2)>0$. Odd values satisfy
$T_a(z)+h=(a/2)(z+h)$; even values satisfy
$T_a(z)+h=(z+2h)/2$.

If both values are odd, $Q'=Q$. If only the output is odd,
$Q'=a^k(y+h)/(x+2h)\le1$. If both values are even, then
$a^k(y+2h)\le x+h+a^kh\le x+2h$ because $k\le0$.

It remains to consider $e=1,\delta=0$. Put $K=-k\ge0$. The integer

$$
J=a^K((a-2)x+1)-((a-2)y+1)
$$

is nonnegative by $Q\le1$, and odd by the actual parities of $x,y$.
Therefore $J\ge1$, and

$$
x+h-a^k(y+h)=a^khJ\ge a^kh.
$$

Consequently $Q'=a^k(y+2h)/(x+h)\le1$. This argument also allows
$k'=1$ when $k=0$. Induction proves the claimed trapping interval.
For $a=3$, one can equivalently write $R=3^k(y+1)-x$ and use
the even numerator of $R$ in this last case to obtain $R\le1-3^k$.

## Scope and controls

The integer slack does not follow for arbitrary real coefficients or
independently chosen formal branch words. The proof uses the positive
additive term, but also works for $a=5$; it is not a descent theorem.

For the signed ternary map, the corresponding shift is $-1$.
The local state $(x,y,k)=(10,82,-2)$ has shifted ratio $1$, while
the common even step gives $(5,41,-2)$ and ratio $10/9$.
These values lie on the native positive cycles $(5,7,10)$ and
$(17,25,37,55,82,41,61,91,136,68,34)$. The level here is assigned
algebraically; this is a counterexample to the signed all-state extension,
not an asserted paid adjacent history.

For positive three, the actual pair $(31743,31742)$ has
$(x,y,k,R)=(144797,434393,-1,1)$ at clock 20, then
$(91631,91630,0,0)$ at clock 27 and
$(137447,45815,1,1)$ at clock 28. Its first original descent is 46.
Thus the level may exit before original descent, although the trapping
lemma is respected. The exact words and lifted family are retained in
the linked paid-return sketch.
