---
name: theory/g0_cycles/L14472_first_descent_cone_and_normalized_cofactors/_proof
desc: |
  Skip impossible intervals of second run lengths by a persistent
  high bit. Compare sorted signed exponents modulo 2^128 and use
  a two-logarithm estimate for the tail. Eliminate the second run
  under a separate radical inequality.
tags: []
sources: []
created: 2026-12-23T04:46:43Z
updated: 2026-12-23T04:46:43Z
---

# theory/g0_cycles/L14472_first_descent_cone_and_normalized_cofactors/_proof

***

Use the [card's notation](_index.md). The reduction to the
strict cone and the estimate at large $a$ come from
[[theory/g0_cycles/L10342_first_descent_cost_slices/_index|L10342]].
The [exact checks](evidence/_index.md) cover the two finite
ranges and the conditional constants.

## 1. First run through 2048

Write $t=b+e$ and $D=6a+15(e-2)$. By L10342, $U>1$
implies the strict cone $r^{35}<2^{24b-D}$. Inside this
cone, $e\le a+1$, $r<2^b$ and $11b<50(a-e+2)$.
Thus for $1\le a\le2048$ and $2\le e\le a+1$ it suffices
to test the intervals
$$
 \lfloor D/24\rfloor+1\le b\le\lfloor(50(a-e+2)-1)/11\rfloor.
$$
Their lower ends increase and their upper ends decrease with
$e$, so the first empty interval ends that row.

Let $X=(1-2^{e-1})3^{-a-1}$ in the 2-adic integers.
For each $b$, $r$ must be the residue of $X$ modulo $2^t$
in $[0,2^t)$. The numerator $3^{a+1}(r-X)$ has valuation
exactly $t$ if and only if bit $t$ of $X$ is set. This
is precisely the odd quotient test. For all these intervals
$t+1\le5\cdot2048+8$, since
$t<50a/11+2$. One inverse of $3^{a+1}$ at that precision
suffices for all $e$ at this $a$.

If $2^p\le r<2^{p+1}$ then bit $p$ remains set as $b$
increases. Hence at this and every later $b'$ with
$24b'\le35p+D$ the cone fails. Skip that entire interval.
Otherwise test bit $t$ and advance by one. This covers
$5\,116\,969\,988$ positions with only the following
odd-quotient candidates, in order $(a,r,b,e,v)$,
$$
 (1,7,4,2,1),\quad(4,5,4,2,19),\quad(11,1,5,5,519).
$$
Testing $r^{35}$ leaves only the last. There
$U=(94588/131072)^3<1$.

## 2. All first runs with small normalized cofactor

First suppose $3\nmid r$ and $r<2^{20}$. At $a\ge2^{48}$
the strict cone is impossible by L10342. Indeed it requires
$$
 a<270400\max(\ln(4a+8),10)^4\max(1,\log_2 r).
$$
On $2^k\le a<2^{k+1}$ with $k\ge48$ the right side is below
$270400(k+4)^4\cdot20$. This is less than $2^k$ at $48$
and grows by a factor at most $(53/52)^4<2$ per band.

For $2049\le a<2^{48}$ we have $b>a/4$ in the cone.
In particular
$$
 3^{a+1}r\equiv 1-2^{e-1}\pmod{2^{128}}.                       \tag{1}
$$
Test $e=2,\ldots,129$, where the last target represents all
$e\ge129$. Every odd residue has a unique representation
$\sigma 3^u$ with $\sigma=\pm1$ and $0\le u<P=2^{126}$.
Indeed $v_2(9^{2^j}-1)=j+3$ by repeated squaring. Thus
$9$ generates all residues equal to one modulo eight,
and sign and exponent parity fix the residue modulo eight.

For each sign, sort the exponents of the $349525$ eligible
cofactors of both signs into their respective lists.
For a target with exponent $w$ take its strict predecessor
$u$ on the circle in the matching list, wrapping at zero.
The least positive difference $(w-u)\bmod P$ is then the
least positive exponent in (1) for this target. A coincident
exponent would next occur at $P$, later than the strict
predecessor difference. Both lists have at least two entries,
as witnessed by $1,11$ and $5,7$. There are $22369538$
matching pairs. The least positive difference over all targets is
$$
 4660377413715857819105918907948
 \qquad(r=558481,\ e=9).
$$
It exceeds $2^{48}$, excluding the whole intermediate range.

To compute the exponents remove the sign and parity first.
If the residual power of nine has exponent divisible by $2^j$,
bits $j+3$ through $j+2+w$ distinguish the next $w$ exponent
bits. In fact two choices differing by $2^j d$ with
$0<|d|<2^w$ have powers whose difference has valuation
$j+3+v_2(d)<j+3+w$. Use blocks of at most twelve bits,
divide out each recorded power, and check that the last
residual is one.

Finally replace $(a,r)$ by $(a+i,r/3^i)$ for $i=v_3(r)$.
This keeps the row and multiplies $2^{D-24b}r^{35}$ by
$(64/3^{35})^i$. A cone row therefore normalizes into the
cone, necessarily to the unique row of Section 1. Its ratio
is $1/512$, so every preimage with $i\ge1$ has ratio greater
than one. This proves the classification.

## 3. Transfer to three ascents

Take positive $a,b,c$ and $e,f\ge2$. Put
$$
 C=3^{b+1}(2^{e-1}-1)+2^{b+e}(2^{f-1}-1).
$$
Let $r$ be the least positive solution of
$3^{a+b+2}r+C\equiv0\bmod 2^{b+c+e+f}$. It is odd.
Reduction modulo $2^{b+e}$ gives an integral first quotient
$v$. Dividing out that power gives
$3^{b+1}v+2^{f-1}-1=2^f W$ with $2^c\mid W$.
Hence $v$ is odd and both quotients are positive.
By the terminal implication of L10342, $U\le1$ yields
$(3/2)^{b+v_2(W)-2a}\le r^2$, as required since $c\le v_2(W)$.

## 4. Conditional elimination

Assume $C'\le\kappa\operatorname{rad}(A'B'C')^\gamma$
for coprime positive integers $A'+B'=C'$, with $\gamma>1$.
Write $\alpha=\log_2 3$, $\delta=1-1/\gamma$,
$\lambda=\log_2\kappa$, $x=\log_2 r$ and $h=2^{e-1}-1$.
As in [[theory/g0_cycles/L10347_conditional_first_cost_tail/_proof|L10347]],
divide $3^{a+1}r+h=2^tv$ by $g=\gcd(3^{a+1}r,h)$.
The radical is at most $6rhv/g$ by bounding the three factors
by $3r,h/g,2v$. Thus $2^tv\le\kappa(6rhv)^\gamma$
since $g^{1-\gamma}\le1$.

The row gives $3^{a+1}r>3\cdot2^{e-1}$, so
$v<4\cdot3^a r/2^t$. Substituting this upper bound for
$v^{\gamma-1}$ and $h<2^{e-1}$ gives
$$
 b<\lambda/\gamma+\alpha+2\delta+\alpha\delta a+(1+\delta)x.
$$
Also $3^{b+1}v+1<4\cdot3^b v$, so
$\log_2 U<6-3e+3\alpha(a+b)-6a-7x$. Eliminating $b$ gives
$$
 \log_2 U<6-3e+3\alpha(\alpha+2\delta+\lambda/\gamma)
       -(6-3\alpha(1+\alpha\delta))a
       -(7-3\alpha(1+\delta))x.                               \tag{2}
$$
The coefficient subtracted at $a$ is positive exactly when
$\gamma<\alpha^2/((\alpha+2)(\alpha-1))$. This threshold is
specific to (2). At the threshold $\delta=(2-\alpha)/\alpha^2$
and the coefficient subtracted at $x$ is still positive,
since $3/2<\alpha<8/5$ gives $3\alpha+6/\alpha-3<7$.

Outside the two slices $a\ge2049$ and $x>20$.
For each pair $(\gamma,\lambda_{\max})$ in the card, substituting
$\alpha<317/200$ by $3^{200}<2^{317}$ keeps both subtracted
coefficients positive and gives
$$
 3\alpha(\alpha+2\delta+\lambda_{\max}/\gamma)
 <2049(6-3\alpha(1+\alpha\delta))+20(7-3\alpha(1+\delta)).
$$
Thus $U<1$ there as well. No numerical radical inequality
is assumed for the two slices themselves.
