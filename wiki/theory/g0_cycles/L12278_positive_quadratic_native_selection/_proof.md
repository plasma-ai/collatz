---
name: theory/g0_cycles/L12278_positive_quadratic_native_selection/_proof
desc: "Positive gap quadratics give charged native certificates; a two-form cone has an exact unbounded-precision criterion."
tags: []
sources: []
created: 2026-10-29T11:29:26Z
updated: 2026-10-29T11:29:26Z
---

# theory/g0_cycles/L12278_positive_quadratic_native_selection/_proof

***

## Positive quadratic exclusion and its charge

Here $p$ is an odd prime, $Q,M$ are positive integers, and all forms belong
to the same actual source. On $C=r+Q\mathbb Z$ each $g_j$ is integral. Thus
the positive quadratic $F=\sum_j w_j g_j^2$ is integral and is nonzero if any
$g_j$ is nonzero. If $M\mid F(C)$, an ordinary root $z\in C\cap I$ would
give $F(z)\ge M$. Convexity gives

\[
F(z)\le H:=\max\{F(l),F(h)\}<M,
\qquad I=[l,h],
\]

a contradiction. Distinct phases of a primitive cycle give nonzero gaps:
equality of two actual labels would, by deterministic continuation, give a
shorter period. For gaps $\delta_j$ and native normalizers
$N_j=2^{a_j}p^{b_j}$, one must prove $g_j=\delta_j/N_j$ integral on the
whole ordinary class, not just evaluate a valuation at a rational point.

Let $L=\operatorname{lcm}_jN_j$. The raw integer-label polynomial is

\[
P=L^2F=\sum_j w_j(L/N_j)^2\delta_j^2.
\]

It has degree two, native divisor $L^2M$, and expanded coefficient cost at
most $4\sum_jw_j(L/N_j)^2$. The native norm is unchanged by $L^2$.
Clearing the source denominator $q$ is different: it changes the forcing
and gives $P(qx)=q^2P(x)$. This factor must be paid in the real bound.
No claim is made that this polynomial is an uncharged raw monomial minor.

The fixed divisor of $F(r+Qk)$ is the gcd of its values at $k=0,1,2$.
Indeed its degree is at most two, and the Newton expansion in
$1,k,\binom{k}{2}$ shows that this gcd divides every integer value.
The reverse divisibility follows by choosing those three arguments.
Its $\{2,p\}$ part is the native divisor used above.

## Complete fixed-precision positive-weight decision

Suppose $g_i(r),g_i'Q$ are integral, $p^t\mid g_i'Q$, and $g_i(r)$ are
$p$-units. Put $m=p^t$ and

\[
c_t=-g_2(r)^2g_1(r)^{-2}\pmod m.
\]

Then $m\mid u g_1(X)^2+v g_2(X)^2$ on $C$ exactly when
$u\equiv c_t v\pmod m$. At endpoints $e=l,h$ let
$A_e=g_1(e)^2>0$ and $B_e=g_2(e)^2>0$. The required region is

\[
u,v\in\mathbb Z_{>0},\quad
A_lu+B_lv<m,\quad A_hu+B_hv<m.
\]

Positivity bounds $1\le v<\min(m/B_l,m/B_h)$. Split these integers
where the two affine upper bounds for $u$ cross. On a piece with active
inequality $Au+Bv<m$, choose $d$ with $a=dA,b=dB$ integral. Writing
$u=c_tv+mk$, the number of positive choices at $v$ is exactly

\[
\left\lfloor\frac{md-1-(b+ac_t)v}{am}\right\rfloor
-\left\lfloor\frac{-c_tv}{m}\right\rfloor.
\]

The minus one implements strictness. Euclidean floor sums evaluate the sum
on each piece without a coefficient grid. Binary search a nonempty prefix
to find a witness; its smallest positive residue for $u$ suffices. This
decides all positive coefficients at this modulus, not all source contexts.

## Exact criterion without a precision cutoff

Let $D,a,b>0$ be prime to $p$, with
$g_1(z)=\pm a/D$, $g_2(z)=\pm b/D$ for $z\in I$. For each $t$ suppose
an available complete ordinary class $C_t=r_t+Q_t\mathbb Z$ makes both
forms integral, their slopes multiples of $p^t$, and their residues equal
to $g_i(z)$ modulo $p^t$. These are explicit context hypotheses.
Set $g=\gcd(a,b)$, $A=(a/g)^2$, $B=(b/g)^2$, so $\gcd(A,B)=1$.
With $H_{ie}=g_i(e)^2$, define

\[
\rho(s)=\max_{e=l,h}
 \left(H_{1e}\frac{s}{A}+H_{2e}\frac{1-s}{B}\right),\qquad
\rho_* =\min_{0\le s\le1}\rho(s).
\]

The minimum is found among $s=0,1$ and the crossing of the two affine
functions when it lies in the interval.

If a strict certificate at $m=p^t$ exists, residue divisibility gives
$Au+Bv=km$ with an integer $k\ge1$. Taking $s=Au/(km)$ shows
$\rho_*\le\rho(s)<1/k\le1$.

Conversely choose rational $0<s<1$ with $\rho_0=\rho(s)<1$ and put
$x=s/A$, $y=(1-s)/B$. An interior choice exists even if the minimizing
point is an endpoint, by continuity. Solve $Au+Bv=m$ by choosing $u$ in
the required residue class modulo $B$ nearest $mx$. Then

\[
|u-mx|\le B/2,\qquad |v-my|\le A/2.
\]

Therefore $u,v$ are positive and both endpoint heights are below $m$ if

\[
m>\max\left\{\frac{B}{2x},\frac{A}{2y},
 \max_{e=l,h}\frac{H_{1e}B+H_{2e}A}{2(1-\rho_0)}\right\}.
\]

This proves existence at every sufficiently large precision. The coefficients,
context lengths, and moduli in this construction are not bounded for free.
Additional powers of two in a complete fixed divisor can improve a
certificate; the equivalence here concerns the divisor $p^t$ alone.

## Ordinary controls and the remaining gap

For an ordinary root, $a/D,b/D$ are nonzero integers, hence $g/D$ is a
positive integer. Convexity on the same interval implies, for every $s$,

\[
\rho(s)\ge
 \frac{s g_1(z)^2}{A}+\frac{(1-s)g_2(z)^2}{B}
 =(g/D)^2\ge1.
\]

Thus no precision can supply a strict certificate on an actual ordinary
control. The theorem does not force $\rho_*<1$ for a hypothetical closed
positive unit source. The ordered closure and paid-height theorem needed
for that contradiction remains open. The test $z=1/5$, forms $X,(X+1)/6$,
and interval $[0,6]$ has $\rho_*=49/36$: rational nonintegrality alone does
not imply success for fixed forms and a fixed paid interval.

**Verification record.** The argument is self-contained and author-recorded.
The linked evidence checks exact positive cones, finite source certificates,
charged large-precision witnesses, and native controls. It supplies no
independent review or uniform closed-source implication.
