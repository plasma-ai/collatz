---
name: theory/models_computation/tao_power_rate/L14372_recovery_from_depth_three/_proof
desc: |
  The third inverse count first determines the odd image
  set with multiplicities. Two injections between the
  residue changes of the resulting permutation force it
  to be the identity. Two swaps test the cutoffs.
tags: []
sources: []
created: 2026-12-23T00:46:58Z
updated: 2026-12-23T00:46:58Z
---

# theory/models_computation/tao_power_rate/L14372_recovery_from_depth_three/_proof

***

We prove [[theory/models_computation/tao_power_rate/L14372_recovery_from_depth_three/_index|the recovery and sharpness statements of L14372]]
by parity coding and elementary counting. Throughout, a unit
means an integer prime to three. Write $b_j=b_j^F$.

## 1. What the parity test measures

Two positive integers have the same first $i$ ordinary parities
at dates $0,\ldots,i-1$ exactly when their difference is divisible
by $2^i$. Indeed at a common parity the next difference is the
old one times $1$ or $3$, divided by two. Induct on $i$.

For any $c>0$ the parity test is equivalent to
$$
 2^i\mid T(x)-F(x)\qquad(x\ge c2^i,\ i\ge0).                       \tag{1}
$$
For necessity take $i\ge1$. At $x$ the test applies through
date $i$ and at $F(x)\ge x/2$ it applies through date $i-1$.
Hence $F(x)$ and $T(x)$ have the same first $i$ ordinary parities.
Conversely assume (1). At date $i\ge1$ use induction at $F(x)$
for date $i-1$, then the first $i$ ordinary parities at $F(x)$
and $T(x)$. Date zero is automatic.

If $D=T(x)-F(x)>0$, the input is odd. With $H=2^{v_2(D)}$,
growth on odds and (1) at scale $2H$ give
$$
 2D\le x-1,\qquad x<2cH.                                           \tag{2}
$$
Under the extra odd image conditions at $c=3$ every error is
nonnegative and divisible by three. A positive one would give
$D\ge3H$, contradicting (2). This proves the first assertion.

## 2. Recovering the odd parents at $c=9$

For the rest of the recovery argument assume the parity test at
$c=9$ and just $b_3=b_3^T$. Now (2) forbids a positive error
divisible by nine.

Let $R(y)$ be the set of odd parents of $y$ under $F$ and put
$$
 r(y)=|R(y)|,\qquad A(y)=\sum_{x\in R(y)}b_2(x),\qquad
 B(y)=\sum_{x\in R(y)}b_1(x).
$$
The parents are finite in number by odd growth. Counting the
even parent $2y$ separately gives
$$
 \begin{aligned}
 b_{j+1}(y)&=b_j(2y)+\sum_{x\in R(y)}b_j(x),\qquad b_0(y)=1,\\
 b_1(y)&=1+r(y),\\
 b_2(y)&=1+r(2y)+B(y),\\
 d(y)=b_3(y)-1&=A(y)+B(2y)+r(4y).
 \end{aligned}                                                     \tag{3}
$$
We have $A\ge B\ge r$ since doubling each source injects a
depth-$j$ fiber into the next one.

For $T$ an odd parent exists precisely at $y\equiv2\bmod3$ and
is $o(y)=(2y-1)/3$. Thus
$$
 b_2^T(y)=1+[3\nmid y]+[y\equiv8\bmod9].
$$
Indeed a unit has one of $y,2y$ in residue two, and the extra
parent of $o(y)$ occurs for $o(y)\equiv2\bmod3$. For the third
count, a multiple of three has no odd parent along its doubling
chain. In residue one modulo three, $d(y)=b_1^T(o(2y))$.
In residue two, $d(y)=1+b_2^T(o(y))$. Here $3\mid o(y)$ exactly
at $5\bmod9$ and $o(y)\equiv8\bmod9$ exactly at $26\bmod27$.
This gives the complete table.

| $y\bmod9$ | $0,3,6$ | $1,7$ | $4$ | $2$ | $5$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- |
| $d(y)$ | $0$ | $1$ | $2$ | $3$ | $2$ | $3+[y\equiv26\bmod27]$ |

If $r(y)=0$, then (3) gives
$d(y)=B(2y)+r(4y)\le A(2y)+B(4y)\le d(2y)$.
The table gives the opposite strict inequality at every
$y\equiv2\bmod3$. All such $y$ therefore have odd parents.
Multiples of three have none. Every unit has $b_2\ge2$ since
it or its double has an odd parent.

At $y\equiv5\bmod9$ both $A(y)$ and $r(4y)$ are positive,
so $d(y)=2$ forces $A(y)=1$. Its unique odd parent $x$ must
be divisible by three. The ordinary images of odd multiples of
three are precisely $5,14,23,\ldots$ in increasing order.
For every such parent we have $T(x)\le F(x)=y$, since a positive
difference would be divisible by nine. The first target must
therefore take the first available input, the second must take
the second, and so on. This exhausts all odd multiples of three
and fixes their images.

At $y\equiv1\bmod3$, $d(y)\le2$ and $B(2y)\ge1$. A remaining
odd parent would be a unit and would contribute at least two
to $A(y)$, which is impossible. At $y\equiv2,8\bmod9$ we have
$A(y)\le d(y)-r(4y)\le3$, so only one unit parent is possible.
We have recovered $r=r^T$. There is therefore a permutation $P$
of the odd positive integers, fixing all multiples of three, with
$$
 F(P(t))=T(t)\qquad(t\text{ odd}).                                 \tag{4}
$$

## 3. Locating the changes of residue

At $T(t)$ the even parent $2T(t)$ is $1\bmod3$ and has $b_2=2$
by (3). Comparing the two depth-three counts gives
$$
 b_2(P(t))=b_2^T(t).
$$
On the other hand (3) gives
$$
 b_2(T(t))=2+[P(t)\equiv2\bmod3].
$$
For even $w\equiv2\bmod3$ the only parent of $w/2$ is $w$.
Thus $b_2(w)=b_3(w/2)=b_2^T(w)$ there. In particular a change
of residue between $t$ and $P(t)$ forces $T(t)$ to be odd.

Let $S$ be the odd numbers congruent to $8\bmod9$ and put
$$
 C_i=\{t\text{ odd}:t\equiv i\bmod3,\ P(t)\not\equiv i\bmod3\},
 \qquad i=1,2 .
$$
The first comparison shows that $P(S)$ is exactly the odd sites
with $b_2=3$, all in residue two modulo three by (3). Comparing
the second formula with $b_2^T(T(t))=2+[t\equiv2\bmod3]$ gives
$$
 P(S)\setminus S=T(C_1),\qquad S\setminus P(S)=T(C_2).              \tag{5}
$$
Indeed every site of either difference is $2\bmod3$ and hence
has a unique ordinary odd parent. The only possible changes
interchange residues one and two.

If $P(t)>t$, the positive error at $P(t)$ is
$D=3(P(t)-t)/2$. With $H=2^{v_2(D)}$, (2) gives $D<9H$.
Since $D/H$ is odd and divisible by three, it is three. Thus
$$
 P(t)=t+2H,\qquad 4H<t<16H.                                        \tag{6}
$$
Every increase changes residue. Every nonidentity step of $P$
preserving residue strictly decreases.

## 4. Two injections

For $x\in C_1$ start at $P(x)$ in residue two and follow $P$
until reaching the first $y\in C_2$. A fixed point cannot be
entered from a different site by injectivity. Until $y$ all
steps preserve residue and strictly decrease, so $y$ exists
and $y\le P(x)$. This defines an injection $f:C_1\to C_2$.
Reversing from $y$ to the first predecessor in residue one
recovers $x$.

For $y\in C_2$ start at $T(y)\in S\setminus P(S)$ by (5) and
follow $P$ until leaving $S$. The start cannot be fixed, and
each step including the exit stays in residue two because
$P(S)$ lies there. Strict decrease forces an exit, which belongs
to $P(S)\setminus S$. By (5) it is $T(z)$ for a unique
$z\in C_1$, with $z<y$. This defines an injection $g:C_2\to C_1$.
Reverse from $T(z)$ until the first site outside $P(S)$.
This is $T(y)$ since every step of the chain began in $S$.
The ordinary odd parent recovers $y$.

Take $y=f(x)$ and $z=g(y)$. If $z\ge x$, then
$x\le z<y\le P(x)$, so (6) applies and the second chain has
total decrease
$$
 T(y)-T(z)=3(y-z)/2\le3H.
$$
Its last step $P(v)=u=T(z)$ drops by a positive multiple of six,
as both sites are odd of residue two. This is impossible for
$H=1$. For $H\ge2$, $u\ge T(x)>6H>9H/2$. Apply (1) at $u$
with $2^i=H/2$ to obtain
$$
 H/2\mid F(u)-T(u)=T(v)-T(u)=3(v-u)/2.
$$
Hence $H\mid v-u$ and then $3H\mid v-u$. The last step already
costs at least $3H$, forcing equality throughout. In particular
$z=x$ and $y=P(x)$.

Thus $gf$ is an injection of $C_1$ into itself with $gf(x)\le x$.
Induction in increasing order forces $gf(x)=x$ and hence
$f(x)=P(x)$ on $C_1$. As $g$ is injective, $gfg=g$ also gives
$fg(y)=y$ on $C_2$. Every member of $C_2$ therefore has its
immediate predecessor under $P$ in $C_1$.

Now suppose $y\in C_2$. Start again at $T(y)\in S\setminus P(S)$.
The first step stays in residue two. Continue in residue two
even after leaving $S$ until a change of residue is required.
There is no fixed point along this path, so strict decrease forces
a member of $C_2$ with immediate predecessor in residue two.
This contradicts the preceding paragraph. Hence $C_2$ is empty,
as is $C_1$ by the first injection. Now $P(t)\le t$ for all odd
$t$, forcing $P$ to be the identity. Equation (4) proves recovery.

## 5. Swapping two odd images

For odd $p<q$ exchange $T(p)$ and $T(q)$, leaving every other
image unchanged. The modified rule increases all odd inputs if
$T(p)>q$. To preserve counts through depth $j$ it suffices that
$b_i^T(p)=b_i^T(q)$ for $0\le i<j$. Indeed, given agreement of
the counts at depth $i$ everywhere, only the terms from $p,q$
are exchanged in the recurrence for depth $i+1$ in (3).

For any $c>9$ choose a power of two $H$ so large that
$18H+3<2cH$. Take $p=12H+3$ and $q=18H+3$. We have
$T(p)=18H+5>q$. Both errors have magnitude $9H$, so (1) holds
as every tested power of two at either input is at most $H$.
The two inputs are divisible by three and each has only repeated
doublings as ordinary predecessors. Their counts are one at every
depth, proving the all-depth example.

At $c=4$ take $H=2^{19}$, $p=2474055$ and $q=3522631=p+2H$.
Then $T(p)=3711083>q$ and $q<8H$. The errors have magnitude
$3H$, so (1) holds again. The residues of $p,q$ modulo three
are zero and one, respectively, giving both depth-one counts
equal to one. Thus the swap preserves depths one and two.
The ordinary depth-two counts at $p,q$ are one and two, so the
depth-three counts do change. Starting at $q$, the successive
values after the swap are
$$
 \begin{aligned}
 3522631&\to3711083\to5566625\to8349938\to4174969\\
        &\to6262454\to3131227\to4696841\to7045262\to3522631 .
 \end{aligned}
$$
Only the first arrow uses a changed input. The nine departure
sites are distinct and avoid one.
