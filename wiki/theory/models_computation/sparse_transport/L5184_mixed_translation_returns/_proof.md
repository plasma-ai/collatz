---
name: theory/models_computation/sparse_transport/L5184_mixed_translation_returns/_proof
title: "L5184: Mixed translation returns and guarded logarithmic cost \u2014 proof"
desc: "Exact paired return cylinders, source clocks and a logarithmic merger bound when at most four groups expand."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# L5184: Mixed translation returns and guarded logarithmic cost — proof

***

## Quotient and original family

Use $T(x)=(3x+1)/2$ for odd $x$ and $T(x)=x/2$ for even $x$.
Normalize an even argument to its odd part before applying $\pi$.
For odd $x$, write $x+1=2^k3^s v$, with $(v,6)=1$; then
$\pi(x)=(k+s,v)$, $\mathcal R(x)=2^{k+s}v$ and
$Q(j,v)=\pi(\operatorname{oddpart}(3^jv-1))$.
The absorbing state $(1,1)$ is killed in occupation sums.

Put $N_0=2098057969659$ and $n=N_0+3\cdot2^{59}l$, $l\ge0$.
These originals have $\pi(n)=(2,(n+1)/4)$ and $R=n+1$.
Their prescribed companion is $m=(3n+11)/4$, with
$\mathcal R(m)=(R+4)/2<R$.
Literal evaluation of the prefixes gives

$$
T^{53}n=z=\frac{3^{36}n+699598486275416597}{2^{53}}
 =34961727489583+64\cdot3^{37}l,\qquad T^{51}m=z+6.
$$

The corresponding completed quotient clocks are 16 and 10.
The affine comparisons at $n=N_0$ and of their slopes give
$16R<z$ and $z+61<(50/3)R$.

## Exact words and endpoint normalization

An O denotes the odd shortcut and E the even shortcut. In the table,
the rule name E is distinct from the even letter E inside a word.

| Rule | Source word | Companion word | Joint guard on z | Source endpoint |
| --- | --- | --- | --- | --- |
| D | OOOOEOOOEEEEOE | OEEEEOOOOOOEOE | 18415 modulo 32768 | $(6561z+11185)/16384$, odd |
| P | OOEEEOOOOEO | OEOOOEEEOOO | 4035 modulo 4096 | $(2187z+8479)/2048$, odd |
| E | OOEEEOEOEOOOEO | OEOOOEOEEOOOEE | 3075 modulo 16384 | $(6561z+59165)/16384$, common |

To check any row, compose its word as $(3^a x+b)/2^L$ and fix the
parity of every intermediate numerator. The companion carries are
70123, 7645 and 19799 respectively. Subtraction leaves difference six
in D and P and zero in E, since $6\cdot6561+19799=59165$.
D/P endpoint oddness supplies one additional binary bit.
These computations give precisely the displayed joint cylinders.
The evidence independently checks every odd residue modulo $2^{15}$.

At $z=3075+16384h$, the E endpoint is $1235+6561h$.
It is even exactly when $h$ is odd. The source word ends O, so this
case completes one extra source burst before normalization; the
companion already ends EE. A D contributes three bursts on each path,
a P two, and the odd-endpoint E contributes four. Thus for
$r\ge1$ groups $DP^{p_i}$ followed by E, with $S=\sum p_i$,

$$
q_n=20+3r+2S+\epsilon,\qquad q_m=14+3r+2S,
\qquad g=q_n+q_m=34+6r+4S+\epsilon.
$$

Here $\epsilon$ is zero or one according to the endpoint parity.
These are clocks of the displayed paths, not an assertion of first
meeting. The signed prefix correction has norm at most $g$.
For $DP^{14}E$ with an even endpoint the literal clocks are 235/233
and the quotient clocks are 52/45. Omitting $\epsilon$ would be false.

## Groups retain both primes

Put $u=(z+61)/4$, $c=152597/6561$ and
$a_p=3^{7p+8}/2^{11p+14}$. A group has the exact map

$$ u'=a_p(u+c). $$

Its input D guard is $u\equiv4619\pmod {8192}$, so $u\ge4619$.
A next D has $u'\equiv4619\pmod {8192}$; a terminal E has
$u'\equiv784\pmod {4096}$. Therefore

$$
v_3(u')=7p,\qquad
v_2(6561u+152597)=
\begin{cases}14+11p&\text{next D},\\18+11p&\text{terminal E}.\end{cases}
$$

The ternary statement uses $152597\equiv2\pmod3$.
An arbitrary grammar exit need not have integral $u'$; the growth
bound below is asserted only at the stated integer endpoints.

For $p\le13$,

$$
u'/u\le\rho:=\frac{3^{99}}{2^{157}}
 \left(1+\frac{152597}{6561\cdot4619}\right)<\frac{19}{20}.
$$

For any $p$, integrality implies that the positive integer
$t=(6561u+152597)/2^{14}$ is divisible by $2^{11p}$; also $t<u$.
Consequently

$$
p\le\frac{\ln u}{11\ln2},\qquad
u'=t(2187/2048)^p\le t^\gamma<u^\gamma,
\qquad \gamma=\frac{7\ln3}{11\ln2}<\frac{101}{100}.
$$

The last strict comparison is $3^{700}<2^{1111}$.
The leading coefficient contracts for $p\le13$ and expands for
$p\ge14$, since $3^{99}<2^{157}$ but $3^{106}>2^{168}$.

## Logarithmic merger cost

Let $K$ count the expanding groups, $n_s=r-K$, and $\Gamma=101/100$.
For $h=\ln u$, each small group lowers $h$ by more than $1/20$;
a large group gives $h'<\Gamma h$. Divide $h$ by $\Gamma$ to the
number of large groups already used. The final $h$ is positive, so

$$
n_s<20\Gamma^K\ln u_0,\qquad
\sum_{p_i\ge14}p_i\le\frac{K\Gamma^K\ln u_0}{11\ln2}.
$$

Since the small groups contribute at most $13n_s$ to $S$ and
$11\ln2>4$, the exact clock bound gives

$$ g<35+6K+(1160+K)\Gamma^K\ln u_0. $$

For $K\le4$, use $1164\Gamma^4<1212$, $u_0<5R$ and $\ln5<2$:
$g<1212\ln R+2483$. Also $(R+4)/2\le8R/9$.
L5167 therefore applies to the admitted corrections. The terminal
guard and bound on $K$ remain hypotheses; this is not exit coverage.

## Finite realization and exact exits

D sends $18415+32768h$ to $7375+13122h$; P sends
$4035+4096h$ to $4313+4374h$. Each maps its binary cylinder
bijectively onto odd binary integers. A finite D/P code starting D
therefore has one joint binary preimage for any prescribed odd final
residue. Write its source map $(Az+B)/C$, where $A=3^a$, $C=2^L$.
For precision $K\ge15$, solve

$$
Az_0+B+64\cdot3^{a+37}l\equiv C\rho\pmod {C2^K},
\qquad z_0=34961727489583.
$$

The initial D fixes the required low six bits. The solutions form one
class modulo $2^{L+K-6}$, hence contain arbitrarily large nonnegative
$l$. The final values have step $3^{a+37}2^K$. Thus every binary
residue is realizable, but not every positive endpoint value; the
ternary constraints survive. No infinite original is inferred.

For $z+61=2^\nu w$ with $w$ odd, the exact classification is
P iff $\nu\ge12$; D iff $\nu=2$ and $w\equiv4619\pmod {8192}$;
E iff $\nu=6$ and $w\equiv49\pmod {256}$.
P changes $(\nu,w)$ to $(\nu-11,3^7w)$.
After D, $\nu'=v_2(6561u+152597)-12$, so the maximal P run has
$p=\lfloor(\nu'-1)/11\rfloor$ and terminal valuation
$((\nu'-1)\bmod11)+1$. The first resulting state outside D/E is an
exit. A D-ending exit has $v_3(z+1)=0$; a P-ending one has $v_3(z+1)=1$.
After $DP^p$, $v_3(z+61)=7p$. These conditions follow directly from
the affine numerators and cannot be assigned independently.


## Verification scope

This is an author-recorded proof. The linked evidence checks exact
finite identities and witnesses; no independent review, all-source
coverage or global positive occupation bound is asserted.
