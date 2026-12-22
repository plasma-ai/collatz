---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/growth
title: "Four variance tests for the same set of failures"
desc: |
  Three short tests control the loss in a longer binary comparison.
  The result gives starting cells for both transfers.
tags: []
sources: []
created: 2026-12-20T17:00:48Z
updated: 2026-12-20T17:00:48Z
---

# Four variance tests for the same set of failures

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

At 2,950 trits and 14,663 inverse shortcuts, the [integer calculation](evidence/util/coarse.cpp)
gives at least $524442/65536$ bits of failure deficit for the
[receiver tests](receivers.md).
Three short tests and one long test constrain the same failure set.
The calculation uses [the fixed initial support](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Header/HeaderBandSeed.lean) and skips
the earlier mesh of coarse local laws. This is a mathematical
argument with finite checks, outside Lean.

## Clocks and notation

First work with an arbitrary set $G$ modulo $3^{600}$ on the prescribed
41-trit address. At $n$ trits and time $C$, a success is a path
of $C$ inverse shortcuts with $n-600$ odd inversions to $G$. A success
fraction bound applies separately on either unit digit. We can add
31 shortcuts with any number of additional odd inversions from 0
through 12. The [header widths](evidence/assets/headers.txt) cover every
residue for these counts. Using one choice per slice permutes the
remaining free coordinate, as in the
[padding argument](sweep.md).

The same argument also applies to a singleton target modulo $3^{41}$,
with $n-41$ odd inversions. Use $n\ge736$ for the 600-trit tests and
$n\ge177$ for the 41-trit tests. At fixed $n,C$ test a proposed lower
bound $0<p<1$.
If it fails, for some input digit $i$ choose a function $0\le f\le1$
on $X\bmod M$, $M=3^{n-1}$, supported on failures $i+3X$ and with
mean $1-p$. Such a function exists by scaling the failure indicator.
For $s\ge5$ and $z\bmod M$ set
$$
 U_s(z)=2^{5-s}\sum_{l=0}^{2^{s-5}-1} f(2^{-s}(z+l)),\qquad
 \nu_s=\mathbb E_z U_s(z)(1-U_s(z)).
$$
Expectations are for uniform probability unless specified otherwise.
Write $y_{q,d}$ for a proved lower bound at $n-q,C-d$.
A prefix of duration $d$ with $q$ odd inversions takes failures
to failures at these remaining clocks.

## The first 31 shortcuts

We claim
$$
 \nu_{31}\le 5(p-y_{3,31}).                                    \tag{1}
$$
Write $u=2^{31}X$ and $f_*(u)=f(2^{-31}u)$. Fix output digit $y=2$.
On the slice $u\equiv v\bmod27$ the legal shifts are
$$
 t=(2^{31}i-27y-N)/3,\qquad t\equiv-v\bmod27 ,
 \quad N=9\cdot2^a+3\cdot2^b+2^c,\quad 0\le a<b<c<31.
$$
The free output is $(u+t)/27\bmod M/27$. Thus the requirement on $N$
is a single unit class modulo 81. On each slice choose the shift $t_v$
with the smallest $N$. The [difference check](evidence/util/differences.cpp)
proves two facts for all 54 unit classes.

* The smallest $N$ is less than $13\cdot81$.
* For that class let $S$ be the set of integer quotients $\lfloor N/81\rfloor$.
  The fourfold sum of $S-S$ contains every integer from $-2485533$
  through $2485533$.

The program enumerates all triples and starts each class with the
singleton zero. Alternately add or subtract $S-\min S$ by unions
of shifted bitsets, for eight steps. All truncations discard sums.

For any integer $|a|<2^{26}$, put $v'=v+a\bmod27$. Starting from
$u$ on slice $v$, the point $u+t_v-t_{v'}$ has the same output as $u$
using the two corresponding anchors. The remaining displacement
$a-(t_v-t_{v'})$ is a multiple of 27, with quotient of absolute value
less than $2^{26}/27+13$. Thus four displacements on slice $v'$,
each a difference of two legal shifts there, suffice to finish at $u+a$.
This gives five adjacent pairs of points, for each of which the two
points share a legal output. All displacements can be fixed given $a,v$.

For points $u_0,\ldots,u_5$ in this chain,
$$
 f_*(u_0)(1-f_*(u_5))\le
 \sum_{j=1}^5 f_*(u_{j-1})(1-f_*(u_j)).
$$
Take independent Bernoulli trials with the six function values as
probabilities and use the union bound on consecutive descents.
Conditional on $v$, each $u_j$ for $j\ge1$ is uniform on slice $v'$,
and each common output is uniform in its free group. The two function
values are bounded by the same failure indicator at the common output.
Each summand thus has conditional mean at most
$1-y_{3,31}-\mathbb E[f_*\mid v']$. Average in $v$, then take $a$
to be the difference of two independent uniforms on $[0,2^{26})$.
The left side averages to $\nu_{31}$, proving (1).

### Averaging the number of pairs

We can replace the coefficient $5$ in (1) and (3) by $3.10$.
Put $W=2^{26}$ and let $a$ have the same triangular
distribution as in (1), independent of $u$. Condition first on the
destination slice $v'$. This preserves the law of $a$, since
$v'=v+a\bmod27$ is uniform given $a$. For each $a$ the initial slice
$v$ is then fixed. Set
$$
 k=\frac{a-(t_v-t_{v'})}{27}.
$$
Let $S$ be the quotients at $v'$ for digit $y=2$ and $S'$ those for
$y=1$. The required numerator class for $S'$ is the class for $S$
plus 27 modulo 81. The first point uses its anchor, but at the
second point we may use any element of $S$. This gives an additional
displacement, divided by 27, of any value in $S-\min S$. Each
subsequent pair contributes an arbitrary member of
$D=(S-S)\cup(S'-S')$ on the same slice. Thus $1+j$ pairs suffice
when $k\in E_j=(S-\min S)+jD$, with $jD$ the $j$-fold sumset.

The [average check](evidence/util/average.cpp) uses signed bitset shifts to retain
subsets of $E_1,E_2,E_3$. It starts with $S-\min S$ and at each
step takes the union of one difference with $S$ and one with $S'$.
All integers $|k|\le\lfloor W/27\rfloor+20$ are reached by step
three. For fixed $k,v'$ there are at most 27 possible $a$, one per
initial slice. Since $|a-27k|\le351$ by the anchor bound, we have
$$
 \Pr(k\mid v')\le 27(W+351-27|k|)_+/W^2 .
$$
Use two pairs, adding one for each of the first two steps missing
$k$. Over each unit class the sum of the displayed numerators for
these omissions is at most $4918477545525393<1.10W^2$.
The expected number of pairs given $v'$ is therefore at most $3.10$.
The conditional cost per pair is bounded by
$1-y_{3,31}-\mathbb E[f_*\mid v']$, nonnegative by the anchor
on that slice. This bound is independent of $a$ and applies to both
choices of output digit. Averaging over $v'$ proves the improvement.

### Allowing either output digit at the crossing

The [flexible check](evidence/util/either.cpp) reduces the coefficient to $2.435$
by also varying the starting word of the first pair. In the program
$r,V$ (the latter named `v`) denote the numerator classes for
the initial and destination slices with digit 2. They have the
same residue modulo 3. Write $Q_b$ for the quotient set in class $b$,
$m_b=\min Q_b$, $A_b=Q_b-m_b$, and $b^+=(b+27)\bmod81$.
For either slice the smallest numerator for digit 1 differs from the
one for digit 2 by $27+81\delta_b$, where
$$
 \delta_b=m_{b^+}-m_b-\lfloor(b+27)/81\rfloor .
$$
Consequently the quotient $k$ calculated with digit 1 in both
anchors would be $k+\delta_r-\delta_V$. Keeping the original $k$,
set $D=(A_V-A_V)\cup(A_{V^+}-A_{V^+})$. With $1+j$ pairs we can
reach the desired displacement whenever
$$
 k\in A_V+jD-A_r\qquad\text{or}\qquad
 k+\delta_r-\delta_V\in A_{V^+}+jD-A_{r^+}.
$$
The minus sign at the initial slice occurs because increasing its
numerator decreases its shift. All points after the first still
lie on the same destination slice. For $j=1$ the program uses both
options, for $j=2$ just the first, and for $j=3$ just $A_V+3D$.
This last set covers the required interval. Again a valid cost is
two plus the number of omissions at $j=1,2$.

Given the destination slice, each $(k,r)$ now determines at most
one $a$. Indeed the numerator class for digit 2 identifies the
initial slice, and the two anchors are fixed. Thus each omission
has conditional probability at most $(W+351-27|k|)_+/W^2$.
Summing these numerators over both tests, all $k$ and the 27
possible $r$ gives at most $1936608871752696<.435W^2$ at every
destination. This proves (1) and (3) with the smaller coefficient.

## The other windows

Use three triples $(h,d,q)$ with $d_*$ the least multiple of 31 at
least $\lceil1.585n\rceil+21$.

| $h$ | $d$ | $q$ | Radius $r$ | Relative carry bound $\epsilon$ |
| ---: | ---: | ---: | ---: | ---: |
| 31 | 62 | 5 | 2 | $1/21$ |
| 62 | 155 | 8 | 4 | $1/2000$ |
| 155 | $d_*$ | 22 | 14 | $1/30000$ |

For each row put $B=2^{d-h}$, $L=2^{h-5}$ and define
$$
 g_z(j)=L^{-1}\sum_{l=0}^{L-1} f(2^{-d}(z+j+B l)),
       \qquad 0\le j<B.
$$
Then $\bar g_z=\mathbb E_j g_z(j)=U_d(z)$ and
$g_z(j)=U_h(B^{-1}(z+j))$. In particular
$\mathbb E_z\operatorname{Var}_j(g_z)=\nu_d-\nu_h$.

Let $F$ be a normalized expansion profile for the translated binary
cube of width $d-h$ and radius $r$. In the [row construction](sweep.md)
the unit output is 2, the low binary moves have at most $r$ marks,
and a header completes each low move to exactly $q$ marks. For every
$v=(z+j+Bl)\bmod3^q$, the legal translation $t_v$ for a fixed low move
satisfies $t_v\equiv-v\bmod3^q$ and has the same value modulo $B$,
independently of $v$. Thus $j+t_v=j'+B c_v$ with a common $j'$.
All carries are in one integer interval $[a,b]$ of span $b-a\le\epsilon L$.
Indeed if $s$ header marks use the first $w$ positions of the header,
a span bound is
$$
 2+\frac13\left(((3/2)^s-1)2^w+(3^q-1)/2\right),
$$
taking the maximum over $q-r\le s\le q$. This follows by maximizing the
high positions and summing the low geometric series in $N/B$, with
$t_v=(2^d i-2\cdot3^q-N)/3$. For $q=5,s=3$ the first summand in
parentheses can be replaced by 9175616 from the
[direct enumeration](evidence/util/direct.cpp). The [rational check](evidence/util/curves.py)
verifies the bounds.

Write $H$ for the failure indicator on the output group. For fixed $z,j'$
sum over indices $l'$ with $z+j'+Bl'\equiv0\bmod3^q$ and evaluate $H$
at $(z+j'+Bl')/3^q$. We have both bounds
$$
 g_z(j)\le\frac{3^q}{L}\sum_{a\le l'<L+b}H,\qquad
 1-g_z(j)\ge\frac{3^q}{L}\sum_{b\le l'<L+a}(1-H).
$$
For the first bound, on each slice send $l$ to $l+c_v$.
For the second, each trimmed index $l'$ has a preimage $l'-c_v$
on **every** slice, and each successful output forces zero input
failure weight there. No divisibility of $L$ by $3^q$ is required.
In either case the resulting upper bound on $g_z(j)$ depends only
on $z,j'$ and is nonnegative since the binary relation contains a
permutation. Apply the expansion profile to the superlevel sets of
$g_z$ and integrate. The better of the two averages gives
$$
 \mathbb E_z\int_0^1 F(\Pr_j(g_z(j)>u))\,du
   \le 1-\tilde y,\qquad
 \tilde y=y_{q,d}-\epsilon\min(y_{q,d},1-y_{q,d}).                \tag{2}
$$

### Matching the high words across slices

Matching high words in [coarse.cpp](evidence/util/coarse.cpp) improves all three
values of $\epsilon$ to $1/300000$. Fix the number $s=q-r$ of high
marks. For a low move with $k\le r$ marks, add $r-k$ marks in the
first $r$ slots above the low positions. These added marks have no
effect on the translation modulo $B$. Let $C_0$ be the numerator
of the resulting $r$ marks. The full numerator is
$$
 N=3^s C_0 + 2^r B H_0 ,
$$
where $H_0$ uses $s$ marks in $h-r$ slots. The
[header widths](evidence/assets/headers.txt) needed here are 24, 42, 132
respectively. Preselect one such $H_0$ per unit residue modulo
$3^{q+1}$. For any given low move we require
$$
 2^r B H_0\equiv 2^d i + 3v-2\cdot3^q-3^s C_0\pmod{3^{q+1}} .
$$
As $v$ varies, the required residues for $H_0$ run bijectively
through one fixed unit digit, the same digit for every low move
because $s\ge1$.

For each selected $H_0$ on this digit use a separate carry interval
$[a_{H_0},b_{H_0}]$ over the low moves and $j$. Its span is at most
$$
   2+2^r(3^q-1)/6 .
$$
Indeed $0\le3^s C_0<2^r B(3^q-1)/2$, and the common high term
cancels in differences of carries. The [rational check](evidence/util/curves.py)
verifies the widths and span bounds. In each of the two sums
over $l'$ preceding (2), replace the prefactor $3^q/L$ by $1/L$
and sum over all $3^q$ selected $H_0$, each with its own interval.
The first sum works by injection for the unique slice assigned to
each $H_0$. In the second, each trimmed output index has a preimage
on this assigned slice. For both sums these bounds on the input are
still independent of the low move at fixed $z,j'$. Taking the same
uniform average over $z,j'$ yields (2) with the improved error.

For the first two rows the ordinary [binomial profile](headers.md)
has $F(s)-s\ge s(1-s)/c$ with $c=1.177,1.100$ respectively. This
requires only checking a quadratic minimum on each segment.
For independent copies $g,g'$ at fixed $z$ one has
$$
 \int_0^1 \Pr(g>u)\Pr(g\le u)\,du
       =\tfrac12\mathbb E|g-g'|\ge\operatorname{Var}(g).
$$
Consequently $\nu_d-\nu_h\le c(p-\tilde y)$. Denote the two adjusted
bounds by $\tilde y_2,\tilde y_3$. By the improved form of (1),
$$
 \nu_{155}\le V:=2.435(p-y_{3,31})+1.177(p-\tilde y_2)
                                  +1.100(p-\tilde y_3).          \tag{3}
$$

## A stronger comparison on the last window

Put $\alpha=1-p$ and $R=p(1-p)$. In the last window the averaging
length $2^{d_*-5}$ is at least $65536M$, since $3^{200}<2^{317}$.
Counting complete periods gives
$$
 |\bar g_z-\alpha|\le e:=\min(p,1-p)/65536 ,
$$
using the bound on both $f$ and $1-f$. For $s_u=\Pr_j(g_z(j)>u)$,
$$
 \int_0^1(s_u-\alpha)_+\,du\le
 \mathbb E_j g_z(j)(1-g_z(j))+e .                             \tag{4}
$$
To see this, divide the $j$ indices into a top part of mass $\alpha$
and the remaining bottom part, splitting a tie if necessary. The left
side is exactly the integral of $g_z$ on the bottom part. Let this
integral be $D$, and let $t$ separate the values. On top use
$g_z(1-g_z)\ge t(1-g_z)$ and on the bottom use
$g_z(1-g_z)\ge(1-t)g_z$. Adding gives at least
$D+t(\alpha-\bar g_z)\ge D-e$.

Use the [four-bit estimate](fourbits.md) for $F$ with
radius 14 and width $m$ rounded up from $d_*-155$ to a multiple of
64. As in the [usual reduction](sweep.md),
extend the input set by all possible extra bits and reduce each
wider move to the actual width. Suppose $0\le G\le F(\alpha)-\alpha$.
The two chords meeting at $\alpha$ give by concavity
$$
 F(s)-s\ge\frac G R\big(p s-(s-\alpha)_+\big).
$$
Use (4), then (3), to average this with $s=s_u$. Since
$\mathbb E_z\bar g_z=\alpha$, the average left side is at least
$G(R-V-e)/R$. Comparing with (2), writing $Y$ for this last adjusted
bound, proves that $p$ is a valid success bound whenever
$$
       R>V+e,\qquad G(R-V-e)>R(p-Y).                           \tag{5}
$$
Indeed the assumed failure of the bound led to the reverse weak
inequality. The short windows control the loss in the two chords
even at very small success or failure fractions.

## Integer checks

The [curve calculation](evidence/util/curves.py) uses the same variance rounding
as the [four-bit check](evidence/util/gaussian.py). For the density
$\phi$ and distribution function $\Phi$ of the standard normal,
write $R_0(x)=\Phi(-x)/\phi(x)$. With $\sigma=\sqrt V$ for the
rounded-up variance, $u=t/\sigma$ and $w=(\ln2)\sigma$, its
normal-plus-Laplace formula simplifies to
$$
 P_V(t)=\Phi(u)+\tfrac12\phi(u)\big(R_0(w+u)-R_0(w-u)\big).
$$
This follows by completing the square in the two tails.
For every argument $x$ of $R_0$ used here, $x>1$. Write
$I_j=\int_0^\infty s^j\exp(-xs-s^2/2)\,ds$. Then
$I_0=R_0(x)$, and integration by parts gives
$I_j/I_{j-1}=j/(x+I_{j+1}/I_j)$ for $j\ge1$ and
$I_0=1/(x+I_1/I_0)$. Start at $0<I_{21}/I_{20}<21/x$
and enclose these ratios by interval arithmetic down to $I_0$.
This avoids a large exponential multiplying a small tail.
All other interval operations use the four-bit check.

Let $T=2^{36}$. For each sampled $t$, [the curve generator](evidence/util/curves.py)
gives $m,X,Y'$ with $X/T$ rounded down from $1-P_V(t)$ and
$Y'/T$ rounded up from $1-P_V(t+13.34)$. Since $F$ is increasing,
$F(1-X/T)\ge1-Y'/T$. Include the exact endpoints. Concavity gives
the same comparison between these nodes by linear interpolation.
[coarse.cpp](evidence/util/coarse.cpp) rounds the interpolated $Y'$ upward again,
so the difference gives a lower bound for $TG$. It stores all
success fractions in units of $1/T$. The adjusted bounds in (2)
round down, and $e$ rounds up. The test function checks (5) by
integer cross multiplication, using a search for good grid points
without needing monotonicity. The products after multiplication
by $1000 T^3$ are below $10^4 T^3<2^{122}$.

At 714 trits the [initial support](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Header/HeaderBandSeed.lean) and [native count](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Header/HeaderCount.lean)
give a success fraction at least $.0696364753$ times the fraction
of native classes in $G$. The 846 required shortcuts are padded to
868 by initial doublings. Each 31-step increment can also copy any
bound from the previous time and at most 12 trits below.

## Growing the support on the first 41 trits

Let $y$ be the common address of the native classes modulo $3^{41}$.
The same initial support gives success at least $.0696364753$
for reaching $y$ at 155 trits and clock 868. Indeed the argument of
[the counting lemma](https://github.com/anotb/collatz-density-local/blob/13d5a77337e26bec24e11c0b70c441deddf3a15c/Level/Count/Header/HeaderCount.lean) applies with output precision 41, target
$\{y\}$ and 114 odd inversions. For each input digit the supported
numerators give distinct input classes by adding $3^{114}y$ and
dividing by $2^{868}$ modulo $3^{155}$.

Run the four tests with this target through 510 trits and clock 6200.
If the result at $n,C$ is $P$, the success fraction at $n+559,C$
for reaching $G$ is at least $P|G|/3^{559}$. For each successful
class modulo $3^n$ fix one word. Increasing that class by $a3^n$
increases the output by $2^C a3^{41}$, because this word has
$n-41$ odd inversions. Thus the lifts run bijectively through
the address. In particular each selected word stays legal on every
lift. Use these products, rounded down in units of $1/T$, as extra
starts in the transfer to $G$.

The additional curves for widths 192 to 960 are
generated by [curves.py](evidence/util/curves.py) using the direct CDF interval
formula in the [four-bit check](evidence/util/gaussian.py). Sample
points with enclosure width at least $1/T$ are skipped. The two
transfer calculations use identical tests at their respective widths.

## Fine transfer and replay

Use the [receiver tests](receivers.md)
with [receivers.py](evidence/util/receivers.py) rounding each native coverage down to
units of $2^{-40}$. Apply the argument separately to the nested
600-trit sets $G_j$ on which conditional failure on the remaining
$q-600$ trits is at most $2^{-j}$. If their success lower bounds are
$p_j$, the [nested transfer](nested.md)
bounds fine failure by $1-\sum_{j=1}^b2^{-j}p_j$. This fits the
$2^{-52}$ grid since $b\le15$. Use the [power rounding](nested.md)
to convert upper failure probabilities to lower deficit bounds in
units of $1/65536$. The program can skip entries, retaining a new
entry at a given trit count when it improves the previous printed
entry by more than 300 units, or is the first positive one.
