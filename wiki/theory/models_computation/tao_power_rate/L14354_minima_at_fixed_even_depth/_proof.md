---
name: theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/_proof
desc: |
  Compare adjacent depths by prepending one step and deleting one
  step. A negative rational cycle maximizes the affine offset at
  every depth. Its finite inverse trees transfer to positive targets.
tags: []
sources: []
created: 2026-12-23T00:41:17Z
updated: 2026-12-23T00:41:17Z
---

# theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/_proof

***

We prove [[theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/_index|L14354]]
by exact comparisons. The only enumeration needed for the
unbounded family is a test on $4926$ small numerators in Section 4.

## 1. The inverse choices

At an even departure $x$ record $y=x+1$. After the halving the
state plus one is $(y+1)/2$. Each ensuing odd step multiplies
the state plus one by $\lambda=3/2$, reducing its valuation at
two by one. We reach the next even departure with record
$$
 A(y)=\lambda^{k(y)}(y+1)/2,\qquad k(y)=v_2(y+1)-1.
$$
The domain is the odd integers at least three. At any target $z$
the full list of parents is
$$
 P_k(z)=2\lambda^{-k}z-1,\qquad 0\le k\le v_3(z).                 \tag{1}
$$
Indeed integrality requires the bound on $k$. Each listed parent
is odd with $v_2(P_k(z)+1)=k+1$. It is at least three, since for
$k>0$ we have $z\ge3^k$, and for $k=0$ we have $z\ge3$.

The inverse tree has a nonempty finite level at every depth.
The reduced denominator of $\lambda^J y$ is $2^J$, so equal prices
imply equal odd counts and then equal sources. The path from that
source is unique. Every prefix of a minimizing path minimizes the
price at its own depth and target. Indeed a cheaper prefix could
be followed by the same suffix, multiplying both prefix prices by
the same positive factor. At depth one the price is $2z-\lambda^k$,
least at $k=v_3(z)$. In particular every minimizer of positive
depth starts at a record different from $2\bmod3$, by (1) with
this largest exponent at the first step.

For a word $W=(k_0,\ldots,k_{h-1})$ of total $J$ the formal
composition is
$$
 A_W(y)=2^{-h}\lambda^J y+C(W),\qquad
 C(\varnothing)=0,\qquad C(Wk)=\lambda^k(1+C(W))/2.             \tag{2}
$$
Here $Wk$ appends the exponent $k$. At fixed target and depth,
minimizing the price is equivalent to maximizing $C(W)$ among
legal words.

## 2. The least possible change at a switch

Fix a target and depths $h,h-1$ with $h\ge1$. Let the respective
minimizers be $y,z$ and the odd counts $a,b$. Put $d=a-b$ and
$m=v_3(z)$. Prepending $P_m(z)$ to the shorter path gives
$\lambda^a y\le\lambda^b(2z-\lambda^m)$. Deleting the first
step of the longer path gives
$\lambda^b z\le\lambda^{a-k(y)}A(y)=\lambda^a(y+1)/2$. Thus
$$
          \lambda^m\le 2z-\lambda^d y\le \lambda^d.             \tag{3}
$$
Equality on the right means $A(y)=z$ by uniqueness. In this
case $k(y)=d=m$ by the first-step comparison. Conversely $d=m$
forces equality. A switch, meaning $A(y)\ne z$, requires $h\ge2$
and $d>m$. In that case the odd integer
$$
 r=2^{d+1}z-3^d y\quad\text{satisfies}\quad
 2^{d-m}3^m\le r<3^d,\qquad v_3(r)=m.                           \tag{4}
$$

For $d=1$ the interval $[2,3)$ contains no odd integer. At $d=2$
and $m=1$ there is no odd multiple of three in $[6,9)$. At $d=2$
and $m=0$ the choices are $5,7$. The latter gives $z\equiv2\bmod3$,
impossible at positive depth. For $d=3$, (4) and $z\not\equiv2\bmod3$
leave $13,19,25$ at $m=0$ and $15,21$ at $m=1$. No choice remains
at $m=2$.

We eliminate the following cases. In the third column reduce
$3^d y=2^{d+1}z-r$ modulo $2^{d+2}$ using oddness of $z$.
Substitution in $A$ then gives the first $s$ exponents in the
fourth column and $u=A^s(y)$ in the fifth, for $t\ge0$.

| $d$ | $r$ | $y$ | Prefix $W$ | $u$ | $C(W)$ |
| --- | --- | --- | --- | --- | --- |
| 2 | 5 | $16t+11$ | $(1,0)$ | $6t+5$ | $7/8$ |
| 3 | 19 | $32t+7$ | $(2,0)$ | $18t+5$ | $17/16$ |
| 3 | 25 | $32t+21$ | $(0,1,0)$ | $6t+5$ | $17/16$ |

In each row the prefix uses fewer than $d$ odd steps. Since
$a\ge d$, a next step exists, with exponent $k=k(u)$. We have
$u\equiv2\bmod3$, so $3^{k+1}$ divides $A(u)$. Use (1) with
$k+1$ there and prepend $s$ zero exponents. The new offset is
$$
 \lambda^{k+1}(1-2^{-(s+1)})\ \ge\ (21/16)\lambda^k
 >\lambda^k(1+C(W))/2.
$$
This contradicts prefix optimality. Hence every switch has
$d\ge3$, and if $d=3$ then $r\in\{13,15,21\}$. Also (3) gives
$z>\lambda^d y/2\ge27y/16$ at every switch.

The following are exact switch examples. For each row enumerate
the two levels of (1), replay each source by the shortcut and
minimize the fractions $3^J y/2^J$ on each level. The columns
$N,N'$ count paths of depths $h,h-1$ respectively. The
[[theory/models_computation/tao_power_rate/L14354_minima_at_fixed_even_depth/evidence/_index|integer and rational checks]]
reproduce the table.

| Target | $h$ | $N,N'$ | $y,z$ | $a,b$ | $d,m,k(y),r$ |
| --- | --- | --- | --- | --- | --- |
| 23 | 8 | $38,25$ | $313,529$ | $7,4$ | $3,0,0,13$ |
| 278175 | 8 | $87,56$ | $108415,411639$ | $16,11$ | $5,1,6,51$ |
| 33501 | 9 | $107,69$ | $17407,99139$ | $17,11$ | $6,0,9,89$ |
| 47 | 10 | $70,44$ | $1213,10369$ | $9,2$ | $7,0,0,1633$ |

The first row attains three. The second permits $3\mid z$ at
a switch, and the third has $d<k(y)$.

## 3. Five excluded prefixes

For $3\mid y$ and $y>3$ the words on the left cannot begin a
minimizing path. Let $a,b$ range independently over $\{1,2\}$.

| Proposed $W$ | Rival $V$ |
| --- | --- |
| $(2,2,2,2,2,1,1,1,2,2,a,b)$ | $(0,0,15,1,2,0,0,1,0,a,0,b-1)$ |
| $(2,2,2,2,2,1,1,2,2,1,1,2)$ | $(0,0,15,1,1,2,1,1,0,0,0,0)$ |

Both words have length 12. If $W$ has total $J$, then $V$ has
total $J+1$. Substitution in (2) gives
$$
 C(V)-C(W)=2^{-12}\lambda^{J+1},\qquad
 A_V(2y/3-1)=A_W(y).
$$
The five offset identities are also checked by the program.
The rival source is an odd integer at least three. To see that
the formal composition is legal, take its last exponent $k$.
Before that step the formal value has denominator a power of
two, so the integer terminal is divisible by $3^k$. Applying
(1) gives the preceding record and enforces the exponent.
Repeating recovers the entire legal word. Its price is smaller
by $\lambda^{J+1}$, which proves the exclusion.

## 4. A periodic word with optimal finite intervals

Use the formal records $-w/139$ with $w>139$ odd. On this set a
step that stays in the set has numerator rule
$$
             w\longmapsto \lambda^k(w-139)/2,\qquad
             k=v_2(w-139)-1.
$$
Indeed $139$ is odd. As $3\nmid139$, the inverse choices into
a record with numerator $z>139$ have numerators
$139+2\lambda^{-k}z$ for $0\le k\le v_3(z)$. All are odd and
above 139. Direct substitution gives the cycle
$$
 7395\xrightarrow{2}8163\xrightarrow{2}9027
       \xrightarrow{2}9999\xrightarrow{1}7395.                  \tag{5}
$$

The finite fact we need is that no other odd numerator strictly
between 139 and 9999 reaches (5). The
[program](evidence/main.py) runs the following test. Of the $4929$
odd integers in that interval, omit the three in (5). From each
remaining start iterate until the numerator is at most 139 or repeats.
Reject on reaching any of the four cycle values, or if the
stopping test has not succeeded after 45 steps. All $4926$ starts
stop, and the maximum length is 45. A repetition outside the
cycle rules out a later visit by determinism. A numerator at
most 139 cannot enter from below by the inverse formula.

Consequently every competing history ending at (5) has all
numerators above 9999 before its first entry. For depth $h$ and
terminal numerator $w_h$, multiply the step identities to obtain
$$
         \lambda^J w_0=2^h w_h
                  \prod_{i=0}^{h-1}(1-139/w_i)^{-1}.             \tag{6}
$$
The factors decrease strictly with $w_i$. A history different
from the cycle history has strictly smaller factors before
entry and identical ones from entry onward. The common end and
the length after entry fix the phase of (5). Thus the cycle
history maximizes $\lambda^J w_0$. Its record is negative, so
it minimizes $\lambda^J(-w_0/139)$ and maximizes the offset
in (2). This works at each phase and every finite depth.

## 5. Positive targets

At any fixed depth the complete inverse tree at a rational
terminal in (5) depends on finitely many ternary digits. In
detail, at a node $z$ one needs $v_3(z)+1$ digits to fix all
the choices of $k$. Agreement modulo $3^D$ at the node gives
agreement modulo $3^{D-k}$ after the inverse with exponent $k$.
Starting with precision zero at the leaves, require at each
internal node the maximum of $v_3(z)+1$ and the required child
precisions plus their respective $k$. All valuations are finite
and there are only finitely many nodes.

Apply this to depth $4q$ ending at $-7395/139$. There are
arbitrarily large positive odd targets in its resulting residue
class. Their inverse trees have the identical sets of words, so
(2) ranks their histories by the same offsets. Follow the branch
corresponding to $q$ laps of (5). Its positive starting record
is unbounded with the terminal, by the positive slope in (2).
For $0\le i<j\le4q$, the subtree of depth $j-i$ ending at
the record at $j$ includes every competing history for that
interval. Its offsets again agree with those at the corresponding
phase of (5). Thus the interval minimizes its price.

The first three slopes of a lap are $9/8$ each and the last is
$3/4$. Their product is $2187/2048$, so every nonempty prefix
from the indicated phase has slope greater than one. The lap
fixes $-7395/139$. For an integer realization starting at $y$
this gives
$$
 139A^{4q}(y)+7395=(2187/2048)^q(139y+7395).
$$
It follows that $2^{11q}\mid139y+7395$. No fixed positive $y$
can realize arbitrarily many such laps.
