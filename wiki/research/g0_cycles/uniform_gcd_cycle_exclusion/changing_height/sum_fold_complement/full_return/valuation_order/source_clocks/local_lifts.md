---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/local_lifts
desc: "Exact ordinary local lifts, the limits of shadow size bounds, and arbitrary finite inverse histories with actual height divisibility."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:03:59Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/local_lifts

Let $B=2^H,c=B-1$. An exact full-modulus crossing excursion has
odd seed $0<3v<c$, $q$ normal letters of total $P$, and a final
reversal exponent $\ell>H$ with output $s>0$. Put
$m=q+1$, $A=P+\ell$, $T=A-H$, $N=3^m$, and let $R$ be
its affine numerator. Thus $cR=Nv+2^As$.

## The shadow is an identity, not a second local obstruction

For an ordinary pair $l=B\sigma+v$, the two terminal literal
valuations are $\ell+H$ and $\ell-H$. Subtracting their input
numerators and transporting through the normal prefix gives

$$\nu_2(l-\sigma)=T,\qquad
l\equiv\sigma\equiv-v/c\pmod{2^T}.$$

This needs neither closure nor primitive rank and holds over
odd-denominator rationals. For integer phases it implies

$$l-\sigma\ge2^T,\qquad l>2^T,\qquad
\sigma\ge(2^T-v)/c>2^T/c-1/3.$$

It does not alone imply $\sigma>2^{T-1}$. The pair
$(l,\sigma)=(B+1,1)$, $v=1,T=H$, satisfies the crossing inequality
and the exact shadow for every $H\ge3$, while $\sigma$ is small.
This is a countermodel to the shadow-only inference; it is not asserted
to realize a whole high word or a cycle. A stronger full-source size
claim is unproved here, not refuted by an ordinary countercycle.

For the retained height-$31$ rational return,
$l-\sigma=(B+1)2^{A-H}/(2^A-3^m)$. Its odd denominator preserves
the exact valuation while ordinary size inequalities fail. The local
$(213,35)\mapsto(5,53)$ control also satisfies the shadow with
$H=3$, $\ell=4$, and $T=1$.

For any full word, the elementary bound
$R/2^P\le2[(3/2)^m-1]$ follows by using every exponent at least
one in each summand. If $3s\ge c$ and $\ell>H$, it yields
$2^{H+1}\le2^\ell<3R/2^P<6(3/2)^m$. If the length variable
counts only normal letters $q=m-1$, the last constant is nine.
This is a necessary growth bound, not a contradiction.

## Every high cylinder has infinitely many positive odd local lifts

The endpoint identities are

$$l'=\frac{N\sigma+R}{2^T},\qquad
\sigma'=\frac{Nl+R}{2^{A+H}},\qquad l'=B\sigma'+s.$$

The condition that $\sigma'$ be odd is exactly

$$\sigma\equiv[2^T(B+s)-R]N^{-1}\pmod{2^{A+1}}.\tag{1}$$

Its least representative $\sigma_0$ is odd and positive. Every
$\sigma=\sigma_0+n2^{A+1}$, $n\ge0$, with $l=B\sigma+v$,
gives all positive odd ordinary phases with the prescribed exact
valuations. Indeed final oddness gives (1), and the endpoint identities
force the preceding parities by the parity-cylinder converse. Forward
$+1$ iteration gives positivity. Increasing $n$ increments $\sigma'$
by $2N$, so these lifts have no upper size bound.

The return map for the small coordinate is

$$\sigma'=\mu\sigma+\frac{\mu v+s/B}{c},\qquad \mu=N/2^A.$$

Modulo $2^T$, (1) is already the shadow congruence, since
$cR\equiv Nv\pmod{2^T}$. The shadow therefore removes no member
of this exact local class. The evidence replays three lifts for each of
18 retained windows: six single-two examples and twelve seed-generated
high events through height 23. All have $\mu<1$ and scalar fixed
point below one; their outputs are small. A closed source fixes the
initial $\sigma$ by its full affine return, so it cannot choose the
local lifts independently.

## Three-free seeds and arbitrary finite inverse histories

Any closed ordinary difference walk must satisfy
$\nu_3(W)=\nu_3(c)$ everywhere. Under $3W-c$ a valuation below
$\nu_3(c)$ strictly increases; one at least that large maps to
exactly $\nu_3(c)$. A minimum on a closed walk proves the claim.
This necessary source condition does not limit the single-two head to
three.

For fixed single-two parameters $J,m,Z$, set

$$N=3^m,\quad R=3^{m-J}(3^J+2^J)-2^{m+1},\quad
F=R-2^{m+1}(Z-1),\quad v_H=(2^HF-R)/N.$$

If $0<3F<N$ and one height works, the same event occurs at all
sufficient heights in its class modulo $2\cdot3^{m-1}$.
It has $s=\operatorname{oddpart}(Z-1)$ and
$\ell-H=1+\nu_2(Z-1)$. Three explicit members are:

| $J$ | $m$ | $H$ | $N$ | $R$ | $F$ | $Z$ | $s$ | $\ell-H$ | $\nu_3(c)=\nu_3(v)$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 3 | 31 | 27 | 23 | 7 | 2 | 1 | 1 | 0 |
| 3 | 5 | 340 | 243 | 251 | 59 | 4 | 3 | 1 | 1 |
| 5 | 12 | 354357 | 531441 | 593233 | 167249 | 53 | 13 | 3 | 0 |

The last height is $63+354294$. Its head clock is eight,
$v\equiv1\pmod3$, and
$\gcd(v,c)=\gcd(52,c)=1$, so the actual difference denominator is
the full $c$ and has order $H$. The middle row has $\gcd(v,c)=3$.
These are small-output events. Neither a closed ordinary source nor the
sum-gcd guard is asserted.

For any desired inverse length $h$, write $c=3^r n$, $v=3^r w$,
with $3\nmid nw$, and put $\rho=1+\nu_3(H)$. In addition
to (1), impose by CRT

$$n\sigma+w\equiv0\pmod{3^{\rho-r+h+1}}.\tag{2}$$

Here $\rho-r\ge0$. The pair $l=B\sigma+v$ is prime to three
and has $\nu_3(l-\sigma)\ge\rho+h+1$. At an inverse normal
step choose $e\in\{2,3,4,5,6,7\}$ and put

$$\widetilde l=(2^el-1)/3,\qquad
\widetilde\sigma=(2^e\sigma-1)/3.$$

Since the difference is divisible by nine, the coordinates have the same
nonzero residue modulo nine. Among the three exponents of the required
parity, two avoid divisibility of the predecessors by three. The resulting
predecessors are positive odd integers, with exact forward exponent $e$.
The difference valuation drops by one. Thus (2) permits all $h$ inverse
steps while preserving valuation at least $\rho+1$ at the last one.
The new $W$ is $(2^eW+c)/3>0$ and keeps its reduced denominator
dividing $c$: away from three this follows by invertibility modulo $c$;
at three it follows from $W=(l-\sigma)-c\sigma$ and the strict
valuation separation. Each inverse phase therefore retains the actual
difference divisor. The forward terminal reversal resets
$\nu_3(l'-\sigma')$ to $\rho$.

The evidence constructs all three rows for $h=0,1,5,20,100$ and checks
every ordinary forward and inverse phase. The high height is evaluated
by its formula; no height domain is searched. This specializes the
[[theory/g0_cycles/L2015_residual_height_unbounded_local_lifts/_index|local-lift obstruction]]
to the joint-clock examples. It supplies no global closure obstruction:
the missing input is the same one full sum return, with its original
primitive rank. The [reversal-unit criterion](_index.md) retains precisely
that return instead of an independently chosen CRT lift.
