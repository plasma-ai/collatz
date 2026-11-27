---
name: theory/g0_cycles/L13061_paired_rational_period_superposition/_proof
desc: "Disjoint periodic forcing patterns give primitive long rational cycles with small logarithmic height."
tags: []
sources: []
created: 2026-10-30T10:33:27Z
updated: 2026-10-30T11:32:46Z
---

# theory/g0_cycles/L13061_paired_rational_period_superposition/_proof

This is the author-recorded proof of [L13061](_index.md).

## Native maps and denominators

At block boundaries the native maps are

$$F_0(z)=\frac{9z}{16},\qquad
F_1(z)=\frac{27z+1}{32},\qquad
F_2(z)=\frac{81z+5}{64}.\tag{1}$$

Their domains in the two-adic integers are respectively
$0\pmod {16}$, $13\pmod {32}$ and $11\pmod {64}$.
These are disjoint, and each domain is exactly the integrality condition
of its displayed map. The native odd-row exponents are $22,122,1122$.

For a word write $F_w(z)=(Qz+\tau)/P$, with $P=2^A$ and
$Q=3^K$. Concatenation gives
$\tau_{uv}=Q_v\tau_u+P_u\tau_v$. If $P>Q$ and $\tau>0$,
the positive fixed point is $z=\tau/(P-Q)$. Its reduced denominator
$d$ is prime to six. Every prefix produces a rational with that same
denominator and an integer numerator. Indeed, for a cut $w=uv$,

$$Q_u\tau_w+\tau_u(P_w-Q_w)
 =P_u(Q_u\tau_v+P_v\tau_u).\tag{2}$$

This removes the entire dyadic prefix denominator. Conversely the numerator
at each step stays coprime to $d$, since its multiplier is a power of three
and its dyadic divisor is a unit modulo $d$. Thus every prefix has the native
domain and preserves the same denominator. The disjoint domains imply that
a repeated block state would repeat the symbolic itinerary. A primitive
block word therefore has distinct block states before its full return.

## Equal-multiplier macros

Take

$$U=(21)^{17}1^7.$$

Obtain $V$ by changing the ninth occurrence of $21$ to $12$, using
zero-based positions 16 and 17. Both macros have 41 blocks, seventeen
label-two blocks, $A=222$ and $K=140$. Write

$$F_U(z)=\frac{Qz+c}{P},\qquad
F_V(z)=\frac{Qz+c'}{P},\quad P=2^{222},\quad Q=3^{140},$$

where

$$c=6970454087972381648519556460432186202433290891428092209645496981221,$$

$$c'=7041612381119239995568518015832780098972199359254507837136187053797.$$

Here $P>Q$ and $c'>c>0$. Set $\ell=c/(P-Q)$ and
$h=c'/(P-Q)$. Both contracting affine maps preserve $[\ell,h]$.
Every prefix of either macro, evaluated at either endpoint, belongs to
$(14,58)$. This is an exact finite check of the 41 prefixes of each
specified word, reproduced by the evidence. Since the prefixes are
increasing affine maps, any concatenation whose macro boundary lies in
$[\ell,h]$ has every block state in $(14,58)$. Every periodic
concatenation does have its boundary values in that interval: its fixed
point is a positive weighted average of the two macro fixed points, and
the interval is preserved.

The eight consecutive ones at the end of each macro are the only maximal
one-runs of length eight. All other one-runs have length at most two, in
both $U$ and $V$. These runs mark the macro boundaries intrinsically.
Any period of a concatenation is consequently a multiple of 41.

## Disjoint periodic masks

Fix $k\ge2$ and distinct pairwise coprime integers $p_0,\ldots,p_{k-1}>1$,
each coprime to $k$. Put

$$n=k\prod_{j=0}^{k-1}p_j,\qquad m_j=kp_j,$$

and define a binary cyclic sequence of length $n$ by

$$b_i=\sum_{j=0}^{k-1}{\bf1}_{i\equiv j\ ({\rm mod}\ m_j)}.\tag{3}$$

The supports are disjoint modulo $k$, so $b_i$ is zero or one. Its
primitive period is exactly $n$. To see this, the density of ones in
the residue class $j$ modulo $k$ is $1/p_j$. A period shift permutes
these classes and preserves their densities. Distinctness of the $p_j$
forces the shift to be zero modulo $k$. On each class, the resulting shift
is then zero modulo $p_j$. Pairwise coprimality gives a multiple of $n$.

Use macro $V$ at the positions with $b_i=1$, and $U$ elsewhere.
The boundary markers show that the full block word has primitive period
$41n$. It has $r=17n$ expanding blocks. Positivity and native rational
realization follow from (1)-(2); all its block states lie in $(14,58)$.

Put $C=c'-c$. Linearity of the affine recurrence gives its fixed point
at macro position zero exactly as

$$z_0=\frac{c}{P-Q}+C\sum_{j=0}^{k-1}
 \frac{Q^{m_j-1-j}P^j}{P^{m_j}-Q^{m_j}}.\tag{4}$$

For one summand, expand the period-$m_j$ affine recurrence with a single
nonzero translation at position $j$. Its fixed point is the displayed
fraction. Summing those recurrences and the constant-translation recurrence
proves (4); repeating them to their common period changes no fixed point.

The common reduced denominator therefore satisfies

$$d\mid\mathop{\rm lcm}_{j}(P^{m_j}-Q^{m_j}),\qquad
d< P^{k\sum_jp_j}.\tag{5}$$

The factor $P-Q$ divides every denominator in (4). With
$z_{\min}=a_{\min}/d<58$, this yields

$$Y=17a_{\min}+5d<991d<2^{10+222k\sum_jp_j}.\tag{6}$$

## No fixed power of logarithmic height pays the period

For fixed $k$, choose $p_j=1+(j+1)k!t$, with positive integer $t$.
These numbers are pairwise coprime and coprime to $k$. In fact a common
divisor of $p_i,p_j$ is coprime to $k!t$ and divides $j-i$; every
prime dividing $j-i$ divides $k!$, so such a divisor is one.

Then $r=17k\prod_jp_j$ grows as a positive constant times $t^k$,
whereas (6) bounds $\log_2Y$ by a constant times $t$.
Given any prescribed $C_0>0$ and $p>0$, take an integer $k>p$
and then sufficiently large $t$. This gives
$r>C_0(\log_2Y)^p$, as claimed. In particular no fixed stretched
exponential lower bound for rational height in $r$ survives this family.

## Polynomial height survives the whole constructed family

There is also an opposing bound which locates the obstruction precisely.
Put $D_k=P^k-Q^k$ and

$$A_j=\frac{P^{kp_j}-Q^{kp_j}}{P^k-Q^k}.$$

The Euclidean identity for differences of powers, with $P,Q$ coprime,
gives $\gcd(P^{kp_i}-Q^{kp_i},P^{kp_j}-Q^{kp_j})=D_k$ for
$i\ne j$. Thus the $A_j$ are pairwise coprime and the common
denominator in (4) is $L=D_k\prod_jA_j$.
Write its integer numerator as $N$. Modulo $A_j$, all terms vanish
except

$$N\equiv C Q^{kp_j-1-j}P^j\prod_{i\ne j}A_i\pmod {A_j}.$$

The factors other than $C$ are units modulo $A_j$. It follows that
$\gcd(N,\prod_jA_j)=\gcd(C,\prod_jA_j)\le C$. Therefore

$$\gcd(N,L)\le D_kC,\qquad
d\ge\frac{\prod_jA_j}{C}>P^{k\sum_j(p_j-1)-1}.\tag{9}$$

The strict inequality uses $0<C<P$, verified directly from the
displayed macro constants, and $A_j\ge P^{k(p_j-1)}$.
Set $S=\sum_j(p_j-1)\ge k$. Since $\log_2p_j\le p_j-1$,
$\log_2k\le k$ and $\log_2 41<6$,

$$20\log_2B<20(6+k+S)<222(kS-1)<\log_2d.$$

For the middle inequality, its difference is
$(222k-20)S-342-20k$, at least $222k^2-40k-342>0$ for
$k\ge2$. This proves $d>B^{20}$ for every guarded cycle in the
family, not just the displayed tests. The exponential and polylogarithmic
period proposals fail; this polynomial-height proposal survives their
actual counterexamples. No such bound for arbitrary paired cycles is
proved here.

## Polynomial height under arbitrary mixing of the two macros

The same polynomial conclusion holds for every primitive concatenation of
the displayed guarded macros $U,V$, without a periodic-mask decomposition.
Here is a general separation argument. Let $M$ distinct paired macros of
one block length have common denominator $P=2^A$, common numerator
multiplier $Q<P$, and translations $c_j$. Their periodic macro states lie
in the invariant interval

$$I=\left[\frac{\min_jc_j}{P-Q},\frac{\max_jc_j}{P-Q}\right],
\qquad \Delta=|I|.$$

Indeed an extremal periodic state outside this interval contradicts its
predecessor equation. Write the states with their common odd reduced
denominator $d$. If two states share $t$ consecutive macros, exact
integrality and the oddness of $Q$ give $P^t\mid a_i-a_j$.
When $P^t>d\Delta$, they must coincide. The native disjoint block
domains make the subsequent itinerary unique, so a primitive macro cycle
of length $n$ has $n$ distinct such prefixes. Thus $n\le M^t$.

For $n>1$, take the least $t\ge1$ with $P^t>d\Delta$.
There are distinct integer numerators, hence $d\Delta\ge1$ and
$P^{t-1}\le d\Delta$. Consequently

$$d\Delta\ge(n/M)^{\log P/\log M}.\tag{10}$$

For the displayed $U,V$, $M=2$, $P=2^{222}$ and
$\Delta=C/(P-Q)<1$. Hence $d>(n/2)^{222}$.
For $n\ge4$, the exact inequality
$4^{202}>2^{222}41^{20}$ implies $(n/2)^{222}>(41n)^{20}$.
The ten primitive binary words of lengths one through three satisfy
$d>(41n)^{20}$ by direct exact reconstruction in the evidence.
The long run of eight label-one blocks identifies the macro boundaries
as before, so the primitive block period is $B=41n$. This proves
$d>B^{20}$ for every primitive concatenation of these two macros.

The alphabet matters. Allowing all seventeen independent swaps of
$21$ to $12$, followed by seven label-one blocks, gives $M=2^{17}$
distinct macros with the same $P,Q$. Endpoint monotonicity verifies
that their whole invariant interval stays above eleven at every block
phase. Formula (10) then gives only the exponent $222/17<15$.
That is a limitation of this bound, not a counterexample to a stronger
denominator estimate. Nor does a fixed pair of macros cover arbitrary
paired cycles. The
[[research/g0_cycles/paired_input_cylinders/cancellation_repairs|whole-branch
polynomial supplier and localized-rotation alternative]] retain these
remaining gaps explicitly.

## Explicit counterexample

Set $k=2$, $(p_0,p_1)=(53,59)$. Formula (4) specializes to

$$z_0=\frac{c}{P-Q}
 +\frac{C Q^{105}}{P^{106}-Q^{106}}
 +\frac{C P Q^{116}}{P^{118}-Q^{118}}.\tag{7}$$

This is a complete exact specification of the input; the binary schedule
is $b_i=1$ precisely at $i=0\pmod {106}$ or $i=1\pmod {118}$,
for $0\le i<6254$. Reduction and native replay give 256414 blocks,
$r=106318$, a 49287-bit denominator and $17a_0+5d<2^{49295}$.
Consequently $Y\le17a_0+5d$ and

$$Y^2<2^{98590}<2^{106318}=2^r.$$

Also $(5d)^2<2^r$, which is the negation of
$d\ge2^{r/2}/5$. Every block state exceeds fourteen, so rooting at
the actual minimum supplies the stated minimum-rooted counterexample.

A smaller control uses $U=20$, $V=02$, with $P=1024$, $Q=729$,
$c=45$, $c'=80$, and $(p_0,p_1)=(41,43)$. It has 7052 blocks,
$r=3526$, a 1659-bit denominator and a boundary height below $2^{1662}$.
This control does not have minimum above eleven; (7) supplies that guard.

## Ordinary returns are different

Let the reduced positive fixed point of any word be $a/d$, and let
$P=2^A$ be its cylinder modulus. Its ordinary admissible inputs obey

$$dz-a\equiv0\pmod P.\tag{8}$$

Indeed $D=P-Q=gd$ and $\tau=ga$ with $g$ odd, so the usual
congruence $Qz+\tau=0\pmod P$ is equivalent to (8).
A return also requires $z\ge a/d$. Thus

$$dz-a=jP,\quad j\ge0.$$

If $d>1$, the value $j=0$ is impossible for integer $z$, and
$z\ge P/d$. The constructed rational cycles therefore need very large
ordinary lifts. In the exceptional case $d=1$, $j=0$ is exactly an
ordinary periodic point. This argument does not remove that endpoint.
It explains why the counterexamples refute the rational-height supplier
without refuting the ordinary statement.
