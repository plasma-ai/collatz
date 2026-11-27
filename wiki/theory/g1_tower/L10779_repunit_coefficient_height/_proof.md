---
name: theory/g1_tower/L10779_repunit_coefficient_height/_proof
desc: |
  Rationally split repunit quadratics fail, and every surviving large-depth coefficient has exponential height.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10779_repunit_coefficient_height/_proof

***

Use $H_0=2^e$, $H=H_0^2$, $T=H_0+s_1$, $k=v_3(T)$ and
$F_v(T')=2v(T')^2-sT'+s_2$ as in
[[theory/g1_tower/L10778_repunit_clock_selection/_index|L10778]].
Here $d\ge\max(256,2h)$, the signed clock is imposed, and $0<z\le Z$.
The clock and size consequences proved there and in
[[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773]], using
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], are

$$u>d^2,\quad du/4<e<du,\quad3^k\le3e<2^e,\quad du-k>du/2,$$

$$H<Y,\quad Y/H\le A^u2^{u/2},\quad
z/H<1/[Q2^{(h-1/2)(u-1)}]. \tag{1}$$

In particular $e>256$ and $e>64u$. Combining the last two bounds with
$2vT=Yz/H+s(1-H^{-1})$ gives

$$2vT<H2^u+1,\qquad v<2H_0 2^u. \tag{2}$$

The exponent simplification uses $2^{h-1/2}<Q$. These bounds hold before
any full decoder succeeds.

## The rationally split branch

The discriminant is $1-8s_2v$. It is a rational square only when $s_2=-1$
and $v=r(r+1)/2$ for a positive integer $r$. Then $s_1=-s$ and

$$F_v(H_0)=(rH_0-s)((r+1)H_0+s). \tag{3}$$

The two positive factors differ by $H_0+2s$. Since $s=-s_1$,
elementary lifting gives, for $e>1$,

$$3^{v_3(H_0+2s)}=3^{1+v_3(e-1)}\le3(e-1)<3e.$$

The smaller of their three-adic valuations is at most the valuation of
their difference. As $3^{du-k}$ divides their product, one factor is
at least $3^{du-k}/(3e)>H_0^2/(9e^2)$, using (1).
Both factors are below $(r+2)H_0$. Thus, since $H_0/(9e^2)>4$,

$$r>H_0/(18e^2),\qquad v>H_0^2/(648e^4).$$

Together with (2), this gives $2^{e-u}<1296e^4$. But $u<e/64<e/2$
and $2^{e/2}>1296e^4$ for every integer $e\ge256$. The last tail follows
from $2^{128}>1296\cdot256^4$ and $2\cdot256^8>257^8$, since the square
of the successive ratio is increasing. The preceding elementary bound
$H_0/(9e^2)>4$ holds at 256 and propagates by the same ratio argument.
This contradiction excludes the entire rationally split branch.

If a whole block $3^{du_1}$ divides $T$, $u_1\ge1$, then $e\ge3^{du_1-1}$.
The stronger common-divisor bound $3$ also holds in (3), since $H_0=s$
modulo nine. It yields $r>H_0/(18e)$ and $v>H_0^2/(648e^2)$, with the
contradictory tail already valid at $e=128$. The weaker full-cut bounds
above suffice and require no whole-block restriction.

## Published logarithm premise and all its parameters

The remaining polynomial is primitive and irreducible over $\mathbb Q$.
Let its roots be $\alpha,\alpha'$. Divisibility of $F_v(H_0)$ by three and
$H_0\equiv-s_1\pmod3$ give $v\equiv-s_2\pmod3$, so $3\nmid v$.
Both roots are three-adic units: a positive root valuation would leave the
constant term uniquely smallest, and a negative one the quadratic term.

Both complex absolute values are at most one. For $s_2=1$ they are
$1/\sqrt{2v}$; for $s_2=-1$ use $1+\sqrt{1+8v}\le4v$. The Mahler
measure is therefore $2v$, and

$$h(\alpha)=h(\alpha')=\tfrac12\ln(2v).$$

The numbers $2$ and either root are multiplicatively independent. Otherwise
conjugating a nontrivial relation would make $\alpha/\alpha'$ a root of
unity. Its trace with its inverse is

$$\alpha/\alpha'+\alpha'/\alpha=s_2/(2v)-2,$$

a rational noninteger. This contradicts integrality of a root-of-unity
trace. Rational roots are covered by the split argument and are not inserted
into this independence argument.

The external premise is the published
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent
Theorem 3]], in the notation of section 2. Its statement and definitions of
valuation, heights, $D,f,g,b'$ were read in the primary transcription; its
proof is consumed as published, not rederived. For multiplicatively
independent $p$-adic units $\alpha_1,\alpha_2$, positive $b_1,b_2$, and
$\ln A_i\ge\max(h(\alpha_i),\ln p/D)$, it gives

$$v_p(\alpha_1^{b_1}-\alpha_2^{b_2})\le
\frac{24pgD^4}{(p-1)(\ln p)^4}
\max\{\ln b'+\ln\ln p+0.4,10\ln p/D,10\}^2
\ln A_1\ln A_2,$$

where $D=[\mathbb Q(\alpha_1,\alpha_2):\mathbb Q]/f$,
$b'=b_1/(D\ln A_2)+b_2/(D\ln A_1)$, and $g\mid p^f-1$ is the common
residual unit order. These explicit parameters, not an implicit uniformity
assumption, control the changing field.

Factorization in the algebraic closure gives

$$v_3(2^e-\alpha)+v_3(2^e-\alpha')=v_3(F_v(H_0))\ge du-k.$$

Choose a root with valuation at least $(du-k)/2>du/4>e/4$. Apply the
theorem with

$$p=3,\quad\alpha_1=2,\quad\alpha_2=\alpha,\quad
b_1=e,\quad b_2=1,\quad\ln A_1=\ln3,\quad
\ln A_2=L:=\max(\ln(2v),\ln3).$$

All height and unit hypotheses have been checked. The global degree is two.
If $f=1$, then $D=2$ and $g\le2$; if $f=2$, then $D=1$ and $g\le8$.
Consequently $D^4g\le32$ in either case. Also

$$b'\le e/L+1.$$

Using $1<\ln3<6/5$, the theorem's maximum is less than
$\ln(e/L+1)+12$, and its coefficient after multiplication by $\ln A_1$
is less than $1152$. Comparing with the chosen root's lower valuation gives

$$e<4608L[\ln(e/L+1)+12]^2. \tag{4}$$

## Exponential coefficient height and the odd part

The function $t/[\ln(t+1)+12]^2$ is strictly increasing for $t>0$,
since its derivative has the sign of $\ln(t+1)+12-2t/(t+1)>0$.
At $t=2^{22}$, $\ln(t+1)<23\ln2<17$ and
$2^{22}>4608\cdot29^2$. Therefore (4) forces $e/L<2^{22}$.
When $e\ge2^{23}$, this yields $L>2>\ln3$, hence

$$\ln(2v)>e/2^{22}. \tag{5}$$

For the full-cut construction $d\ge\max(512,2h)$ gives
$e>du/4>d^3/4\ge2^{25}$, so (5) always applies. For a whole-block cut,
$d\ge\max(256,2h)$ already gives $e\ge3^{d-1}>2^{23}$.
Thus a subexponential coefficient sequence cannot supply either subclass
at its stated thresholds. No upper exclusion of exponentially large
coefficients is asserted.

For a full partner, L10778 gives $1+v_2(v)=hr$ with $r\le u$.
Write $v=2^a w$, $w$ odd. Equation (5) then gives

$$\ln w>e/2^{22}-hu\ln2.$$

At $d\ge2^{24}h$, (1) makes $hu\ln2<4he\ln2/d<e/2^{22}$.
A power-of-two coefficient, for which $w=1$, is impossible. The conclusion
concerns the full decoder and this repunit interface; it is not a condition
on every generalized cycle.
