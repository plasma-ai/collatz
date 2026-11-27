---
name: theory/g2_divergence/L9399_fixed_payment_phase_replenishment/_proof
title: "Fixed-payment phase renewal — proof"
desc: "Exact phase exits and a guarded bridge replenish binary divisibility on one positive original pair, without an infinite-completion inference."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T13:45:00Z
---

# Fixed-payment phase renewal — proof

***

For $n\ge3$, $n\equiv3\pmod4$, set $h_0=n+5$ and pay $m=n-2$.
Then $(x,y)=(h_0-5,h_0-7)$ is a positive proper pair.
When $8\mid h$, direct substitution gives the literal words
$110/101$ and the returned state $(9h/8-5,9h/8-7)$.
Both words have two ones, so the level remains zero.
With $R=3^k(y+1)-x$, the successive carries are
$-1,-2,-2,-1$. Each return spends exactly three powers of two in $h$.

Write $v_2(h_0)=3a+r$, $0\le r\le2$, and
$h=9^a h_0/8^a$. The maximal phase repetitions are therefore finite.
The three exit calculations are:

| $r$ | Words | Final values | $(k,R)$ |
|---|---|---|---|
| $0$ | $0/0$ | $x=(h-5)/2,\ y=x-1$ | $(0,0)$ |
| $1$ | $10/11$ | $x=(3h-14)/4,\ y=3x-4$ | $(-1,-1)$ |
| $2$ | $111/100$ | $v=(3h-20)/8,\ (x,y)=(9v+8,v)$ | $(2,1)$ |

Every intermediate carry is at most one. For these synchronous
original pairs, $F_y/F_x=(x+R)/(x+1)$, so the finite entry has
amplitude ratio at most one throughout.
There is no permanent invariant: for $n=27,m=25$, the level-two
pole occurs at clock six with $(x,y)=(107,11)$, but clock nine
has $(x,y,R)=(121,13,5)$.

## A guarded renewal after phase exit

For the state $(h-5,h-7)$, the literal word pair

$$
U=1001110,\qquad V=1101100
$$

has four ones in each word. Its affine numerators are

$$
x_7=\frac{81(h-5)+179}{128},\qquad
y_7=\frac{81(h-7)+85}{128}.
$$

The shortcut parity cylinder for a specified word is its unique
integrality residue modulo $2^7$. Either numerator gives
$h\equiv66\pmod{128}$, so this is exactly the simultaneous guard.
Substitution yields

$$
x_7=h'-5,\quad y_7=h'-7,\qquad
h'=\frac{81h+414}{128}.
$$

After $a$ initial phase returns the guard is
$9^a h_0/8^a\equiv66\pmod{128}$.
The factor $9^a$ is part of the actual-source guard and cannot be
dropped. Writing $h_0=8^a u$, this condition forces $v_2(u)=1$,
so those are indeed exactly $a$ initial phase returns.

The phase source returns expand by $9/8$ with positive additive
term in the original $x$ coordinate. Their within-block slopes
are $1,3/2,9/4$. The minimum source-prefix slope of $U$ is $3/8$,
and all affine additive terms in the positive shortcut map are
nonnegative. Thus for $a\ge9$,

$$
(9/8)^a(3/8)>1
$$

shows that every source value in the whole guarded macro is at least
its original value. This is a floor statement on this cylinder,
not a global minimal-orbit hypothesis.

## Ordinary witnesses

For $n=2^{37}-5=137438953467$, $m=137438953465$, there are twelve
phase repetitions followed by the seven-clock bridge. At clock 43,

$$
(x,y)=(357449882107,357449882105),\qquad
h'=357449882112,\qquad v_2(h')=9.
$$

The same original, of bit length 37, has therefore replenished binary
reserve after that initial precision is exhausted. The further phase
returns at clocks 46, 49 and 52 leave reserves six, three and zero.
The first original descent is at clock 54. Complete eventual-cycle
replay gives endpoint allowance three and maximum full-envelope
excess fifteen for this particular pair.

A distinct paid witness, $n=2^{29}-5$, $m=n-2$, reaches
$(5230176587,581130731)$ at clock 30, then merges at clock 42
at value $930859067$, before any source descent below the original.
A merger is a complete transport certificate for that pair, but
one finite cylinder does not supply it for every hypothetical minimum.

## Scope and controls

Positive ternary arithmetic determines all guards, positive deposits
and the source floor. The ordinary positive $m$ never changes.
These finitely many phase states and the seven-clock bridge still
form a finite palette even when arbitrary phase waits are permitted;
they are not an escape from L4539's word-complete finite-cover
obstruction. The signed and quinary native cycles remain controls,
and infinite ordinary recurrence or completion is unproved.
