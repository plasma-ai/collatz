---
name: theory/g0_cycles/L2357_split_denominator_additive_excess/_proof
desc: "All-output valuation excess over binary order is unbounded even when every denominator prime is one modulo four. Exact argument and scope."
tags: []
sources: []
created: 2026-10-27T15:44:50Z
updated: 2026-10-27T15:44:50Z
---

# theory/g0_cycles/L2357_split_denominator_additive_excess/_proof

***

For each $j\ge1$, choose the first positive $m$ for which

$$
\frac23<\frac{2^{m-1}(2+3\cdot2^j)}{3^m}<1.
$$

Such $m$ exists: increasing $m$ multiplies the middle expression by
$2/3$, and equality to one is impossible. Put

$$
C_0=3^m-2^m-3\cdot2^{m-1+j},\qquad E=3^m-2^m.
$$

Then $0<C_0<3^{m-1}$ and both $C_0,E$ are ternary units. Require

$$
2^H=E/C_0\pmod {3^{m+1}}.
\tag{1}
$$

The order of two modulo $3^r$ is $2\cdot3^{r-1}$. For completeness,
$4\equiv1+3\pmod9$, and cubing a number with exact valuation
$\nu_3(x-1)=a\ge1$ increases that valuation by one. This proves the
order formula by induction. Thus (1) puts $H$ in one class $H_0$
modulo $2\cdot3^m$. Modulo nine its right side is the inverse of
$1+3\cdot2^{j-1}$, so $H_0$ is two or four modulo six.

The same order formula lets us solve

$$
2^{k-1}=H_0/2\pmod {3^m}.
$$

Arbitrarily large $k$ in this class give $H=2^k$ satisfying (1).
Choose $H>m+j$ and sufficiently large for the positive quantities below,
and put $B=2^H$,

$$
d=(B-1)/3,\qquad v=(C_0B-E)/3^{m+1}.
$$

The seed is odd integral and $0<3v<d$. Moreover

$$
v-d=\frac{2^m[1-(1+3\cdot2^{j-1})B]}{3^{m+1}},
\tag{2}
$$

so $\nu_2(v-d)=m$. Under a normal letter one, the difference from
$d$ is multiplied by $3/2$. Equation (2) therefore forces the first
$m-1$ valuations to equal one. The first output is negative by the
crossing-seed inequality, and later normal outputs stay negative.
Finally

$$
3^m v-d(3^m-2^m)=-2^{m-1+H+j}.
$$

After the first $m-1$ divisions, the last numerator is exactly
$-2^{H+j}$. The endpoint is $-1$, with valuation $H+j$. The displayed
identity also proves $\gcd(v,d)=1$: an odd common divisor would divide
a power of two.

Since $H=2^k$,

$$
d=\prod_{i=1}^{k-1}(2^{2^i}+1).
$$

Any prime factor of the $i$th factor has binary order exactly
$2^{i+1}$ and hence is one modulo four. Also
$\operatorname{ord}_d(2)=H$: it divides $H$, but a proper divisor of
this power of two is at most $H/2$, while $d>2^{H/2}-1$.
This proves the unbounded excess. The output one is noneligible since
$d>3$, and the selected $H>m+j$ keeps $H+j<2H+2$.
For $k\ge4$, $21845=5\cdot17\cdot257$ divides $d$, so L2355
excludes the whole sufficiently large family from the joint-clock class.

## Compact symbolic instance

For $j=2$, take $m=5$, $C_0=19$, $E=211$ and $k=67$. With
$H=2^{67}$ and $B=2^H$ the path is

$$
\frac{19B-211}{729}
\longmapsto-\frac{31B+65}{243}
\longmapsto-\frac{29B+19}{81}
\longmapsto-\frac{19B+5}{27}
\longmapsto-\frac{11B+1}{9}
\longmapsto-1.
$$

Its letters are $(1,1,1,1,H+2)$. The finite certificate is
$H\equiv92\pmod{486}$ and $B\equiv625\pmod{729}$. The evidence
checks twenty symbolic parameter choices and every integral odd phase
without allocating the astronomical powers. These tests support the
written construction; they are not finite evidence for all $j$ in lieu
of the proof. No sum return, inverse paired grid or original primitive
rank is supplied by these seed paths.
