---
name: theory/g0_cycles/L10321_abc_three_ascent_cost/_proof
desc: A reduced abc triple from the second ascent transition gives uniform exponent slack and a finite exceptional set.
tags: []
sources: []
created: 2026-10-28T11:45:01Z
updated: 2026-10-28T11:45:01Z
---

# theory/g0_cycles/L10321_abc_three_ascent_cost/_proof

***

**Verification record.** Author-recorded conditional proof only. Its only
external mathematical premise is the abc statement on the claim card.

Put $v=v_0$ and use the positive cofactors of the literal source word:

$$
3^{a+1}v+2^{e-1}-1=2^{b+e}v',\qquad
3^{b+1}v'+2^{f-1}-1=2^{c+f}w. \tag{1}
$$

Here $v,v'$ are positive odd integers and $w$ is positive. These follow
by writing the consecutive ascent starts as $2^{a+1}v-1$,
$2^{b+1}v'-1$, and $2^{c+1}w-1$ and applying the two descents;
the last cofactor need not be odd. Their elimination gives exactly the
defining congruence for $v$.

Set $X=3^{b+1}v'$, $Q=2^{f-1}-1$, $Y=2^{c+f}w$ and
$g=\gcd(X,Q)$. The reduced positive triple $X/g+Q/g=Y/g$ is pairwise
coprime. Since $g$ is odd and divides $Y$, it divides $w$. Thus

$$
\operatorname{rad}((X/g)(Q/g)(Y/g))\le6v'Qw/g^2.
$$

The stated abc hypothesis yields

$$
Y\le C_\epsilon(6v'Qw)^{1+\epsilon}g^{-1-2\epsilon}
 \le C_\epsilon(6v'Qw)^{1+\epsilon}. \tag{2}
$$

Write $L=\log_2 3$, $z=\log_2v'$, $h=\log_2w$, $B=c+f$ and
$\delta=\log_2(4/3)$. Because $Q/Y<2^{-c-1}\le1/4$, (1) gives
$h<(b+1)L+z-B+\delta$. Take logarithms in (2), substitute that
upper bound for $h$, and use $\log_2Q<f-1$. The result is

$$
(1+2\epsilon)z\ge(1+\epsilon)(c+1)
 -\epsilon(b+1)L-O_\epsilon(1). \tag{3}
$$

The constant is independent of all five word parameters; the $f$ terms
cancel. The first equation of (1) gives
$\log_2v>b+e+z-(a+1)L-\delta$. With
$\eta=\epsilon/(1+2\epsilon)$ and
$A_\epsilon=(1+\epsilon)/(1+2\epsilon)$, (3) implies

$$
\log_2v\ge(1-\eta L)b+A_\epsilon c-La-O_\epsilon(1).
$$

Choose $\epsilon=1/20$ and subtract
$(L-1)(b+c-2a)/2$. The lower bound becomes

$$
(3/2-6L/11)b+(16/11-L/2)c-a-O(1).
$$

Since $3^5<2^8$, the coefficients of $b,c$ exceed $69/110$ and
$36/55$. Using $a<(b+c)/2$ leaves more than
$7(b+c)/55-O(1)$. Therefore the desired source bound holds for all
sufficiently large $b+c$, uniformly in $a,e,f$.

Only finitely many parameter tuples can remain. Bounded $b+c$ bounds
$a$, and violation of the asserted source bound bounds $v$. The first
equation of (1), with $v'\ge1$, gives

$$
2^{e-1}(2^{b+1}-1)\le3^{a+1}v-1,
$$

which bounds $e$ and then $v'$. The second equation similarly bounds
$f$ using $w\ge1$. The abc constant is not made effective here;
the finite computational boxes do not check all these possible exceptions.
