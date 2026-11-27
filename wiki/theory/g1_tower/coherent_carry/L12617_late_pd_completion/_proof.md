---
name: theory/g1_tower/coherent_carry/L12617_late_pd_completion/_proof
desc: Every finite increasing three-run pattern can occur at genuine pd heads after the original source bitlength on a convergent integer orbit.
tags: []
sources: []
created: 2026-10-29T21:24:49Z
updated: 2026-10-29T21:24:49Z
---

# theory/g1_tower/coherent_carry/L12617_late_pd_completion/_proof

***

## Completion of a finite word

For any nonempty finite word beginning with one, let
$2^N z=3^S y+A$ be its complete affine relation.
The carry $A$ is odd because its first summand is odd and all later
added summands are even. It is a unit modulo three because its
last odd summand is a power of two and every earlier odd summand
has a factor three.

The order of two modulo $3^S$ is $2\cdot3^{S-1}$.
To see this without an external theorem, start with $v_3(4-1)=1$.
If $v_3(z-1)=k\ge1$, write $z=1+3^ku$ with $3\nmid u$.
The identity
$(1+3^ku)^3-1=3^{k+1}u(1+3^ku+3^{2k-1}u^2)$
gives $v_3(z^3-1)=k+1$. Induction yields
$v_3(2^{2\cdot3^r}-1)=r+1$ for every $r\ge0$.
The order is even modulo three; each lift multiplies it by
three, proving the assertion.

Choose arbitrarily large $t\ge2$ with
$2^{N+t}\equiv A\pmod{3^S}$. Then
$$
y=\frac{2^{N+t}-A}{3^S}
$$
is positive and odd. Its residue modulo $2^N$ is the word's
canonical parity class, so it follows the complete word and
ends at $2^t$. It subsequently reaches 1.

Increasing $t$ by $2\cdot3^{S-1}$ cycles $y$ through all three
residues modulo three: the change of the numerator has exact
3-adic valuation $S$, and its leading unit is unchanged
modulo three on successive lifts. We may therefore choose
$y$ coprime to three.

For the word $1^d0\,1^{d+1}0\,1^{d+2}0$, its three run-head
depths are $d,d+1,d+2$. Within a run each later letter loses
five in the score $3d_{n+t}-2t$ relative to its head.
Between successive heads, the score increment is three
minus twice at least two clocks, and is negative.
After the last run, all depths before the reached 1 are zero;
the head's own positive score exceeds the score at 1.
Thus all three heads are pd for the full future. They are
consecutive pd run heads because there are no other run heads
between them.

## An original predecessor with entry after its height

Let $y$ be any positive odd integer coprime to three with the
chosen future. Choose $a\ge1$ so that $3^a>2(y+1)$.
The order result supplies $g\ge1$ with
$2^g y\equiv-1\pmod{3^a}$. Put
$$
u=\frac{2^g y+1}{3^a},\qquad M=2^a u-1.
$$
Then $u$ is positive odd and
$u<2^{g-1}$. In particular $M<2^{a+g-1}$.
Its initial odd depth is exactly $a$. After those $a$ odd
steps the state is $3^a u-1=2^g y$, followed by exactly $g$
halvings to $y$ at clock $n=a+g$.
For $B=\operatorname{bitlength}(M)$ this gives $n\ge B+1$.
All full-future pd facts at and after $y$ are unchanged.

The construction uses one ordinary integer source at every
prefix, but its height depends on $d$. For a small check,
$y=91$, $a=5$, $g=3$, $u=3$ give $M=95$, $B=7$ and
entry at clock 8. The pd heads 91 and 103 then occur at
clocks 8 and 11.
