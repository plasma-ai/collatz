---
name: theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/_proof
desc: Primitive reciprocal moment cancellation has a fixed-earliest source price, and exact full clearing separates a high-source-precision numerator branch.
tags: []
sources: []
created: 2026-10-28T01:33:20Z
updated: 2026-10-28T01:33:20Z
---

# theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/_proof

This is an author argument for a fixed-source reciprocal construction. It
does not exclude integer H1. It proves an obstruction for lower-order
interpolation with the minimum possible number of sign changes, tests a
concrete way around that obstruction, and locates the remaining arithmetic
cost. The earliest pole and the ordinary positive integer source are fixed
throughout the main argument. No formal word is asserted to have an integer
realization.

## Fixed-source data

Use the paid complete-bank relations

\[
 2^{K_i}m_{i+1}=3^{D_i}m_i+A_i,\qquad A_i>0\text{ odd},
\]

and the original-source clocks

\[
 N_0=S_0=B_0=0,\quad N_{i+1}=N_i+K_i,\quad
 S_{i+1}=S_i+D_i,\quad
 B_{i+1}=3^{D_i}B_i+2^{N_i}A_i.
\]

For one fixed ordinary positive integer bank source \(M=m_0\), put

\[
 Q_i=B_i/3^{S_i},\qquad z_i=M+Q_i.
\]

The identities used below are

\[
 0=Q_0<Q_1<\cdots,\qquad Q_i\in\mathbb Z[1/3],
 \qquad v_2(Q_j-Q_i)=N_i\quad(i<j),                 \tag{1}
\]

and, at actual odd banks,

\[
 2^{N_i}m_i=3^{S_i}M+B_i,\qquad v_2(z_i)=N_i.       \tag{2}
\]

In particular \(N_i\ge i\). These are original-prefix clocks; no reset of the
earliest pole erases them. Write

\[
 R(M)=\sum_{i=0}^k\frac{c_i}{M+Q_i},\qquad c_i\in\mathbb Z,
 \qquad c_0\ne0,
\]

and suppose the first \(r\) moments vanish:

\[
 \sum_{i=0}^k c_iQ_i^j=0\qquad(0\le j<r),\qquad 1\le r\le k. \tag{3}
\]

All integer assertions refer to the residues after full clearing, including
outside primes. Rational residues before clearing do not qualify.

## Lower moment order still charges the earliest residue

Apply (3) to

\[
 p(X)=\prod_{j=1}^{r-1}(X-Q_j).
\]

The factors in \(p(0)\) have valuation zero by (1). Terms with
\(1\le i<r\) vanish, whereas for every \(i\ge r\),

\[
 v_2(p(Q_i))=\sum_{j=1}^{r-1}N_j.
\]

Thus \(c_0p(0)=-\sum_{i\ge r}c_ip(Q_i)\) implies

\[
 v_2(c_0)\ge L_r:=\sum_{j=1}^{r-1}N_j
              \ge\frac{r(r-1)}2.                  \tag{4}
\]

This bound does not depend on how many extra residues remain free. For
\(r=1\), the empty product gives the stated trivial bound.

More generally, remove zero coefficients and let the support be
\(i_0=a<i_1<\cdots<i_\ell\). Use
\(p(X)=\prod_{j=1}^{r-1}(X-Q_{i_j})\). Its valuation at \(Q_a\) is
\((r-1)N_a\), and its valuation at every later surviving term is
\(\sum_{j=1}^{r-1}N_{i_j}\). Consequently

\[
 v_2(c_a)\ge\sum_{j=1}^{r-1}(N_{i_j}-N_a)
             \ge\frac{r(r-1)}2.                  \tag{5}
\]

The second inequality uses strictly increasing integer clocks. Translation
of the poles preserves (3), since translated monomials are linear
combinations of the original monomials of no greater degree.

## Sign-switch interpolation: all orders, one fixed earliest pole

A nonzero signed measure satisfying (3) has at least \(r\) sign changes on
its ordered nonzero support. Indeed, if it had \(s<r\), choose one point
strictly inside each of its \(s\) sign-switch gaps. A polynomial having those
points as its simple roots has degree \(s\), and its values times the
coefficients all have the same nonzero sign. Its moment sum therefore cannot
vanish, contradicting (3).

Now assume there are exactly \(r\) sign changes. For each new sign block,
take the pole at its first nonzero coefficient as an interpolation node;
denote these \(\theta_1<\cdots<\theta_r\), and set

\[
 T(X)=\prod_{j=1}^r(X-\theta_j).
\]

At every support point that is not a switch node, the quantities
\(c_iT(Q_i)\) have sign \((-1)^r\operatorname{sgn}(c_a)\). At the switch
nodes they vanish. The earliest term does not vanish.

Let \(p_{r-1}\) interpolate \(f(X)=1/(M+X)\) at the switch nodes. Direct
subtraction, or multiplication by \(M+X\), gives the exact identity

\[
 f(X)-p_{r-1}(X)
  =\frac{(-1)^rT(X)}{(M+X)\prod_{j=1}^r(M+\theta_j)}.       \tag{6}
\]

For completeness, the numerator after multiplication by \(M+X\) has roots
\(\theta_j\), degree at most \(r\), and takes value 1 at \(X=-M\). This
determines precisely the factor in (6).

The interpolating polynomial disappears under (3). Since every denominator
in (6) is positive, the remaining summands have one sign. Retaining only
the earliest term proves both \(\operatorname{sgn}R(M)=\operatorname{sgn}c_a\)
and

\[
 |R(M)|\ge\frac{|c_a|}{M+Q_a}
       \prod_{j=1}^r\frac{\theta_j-Q_a}{M+\theta_j}.        \tag{7}
\]

For a fixed earliest index \(a\), define

\[
 Z_a=M+Q_a>0,\qquad
 \rho_a=\frac{Q_{a+1}-Q_a}{M+Q_{a+1}}\in(0,1).
\]

The ratio \((\theta-Q_a)/(M+\theta)\) increases with \(\theta>Q_a\).
Equations (5) and (7) therefore give

\[
 |R(M)|\ge Z_a^{-1}\,2^{r(r-1)/2}\rho_a^r.                 \tag{8}
\]

This deals with arbitrary adaptive order \(r=r(k)\), not just fixed order.
If \(q_a=\log_2(1/\rho_a)\), completing the square yields

\[
 \frac{r(r-1)}2-q_ar
 \ge-\frac{(q_a+1/2)^2}{2}.
\]

Hence every such auxiliary satisfies the fixed positive lower bound

\[
 |R(M)|\ge Z_a^{-1}2^{-(q_a+1/2)^2/2}.                     \tag{9}
\]

If \(r(k)\to\infty\), (8) instead tends to infinity. Order zero, with no
sign changes, has the simpler lower bound \(1/Z_a\). Thus oscillating,
bounded, or unbounded choices of order cannot make this class tend to zero.

This conclusion is expressly for a fixed earliest pole. If \(a=a(k)\)
moves, \(Z_a\) and \(\rho_a\) move too, and (9) gives no uniform lower
bound. A moving-earliest argument must retain and pay its original-prefix
clock; none is supplied here.

One concrete root-safe numerator construction is already covered. Put

\[
 D(X)=\prod_{i=0}^k(X+Q_i),\qquad
 F(X)=D(X)\sum_i\frac{c_i}{X+Q_i}.
\]

Condition (3) is equivalent to \(\deg F\le k-r\), as follows by expansion
at infinity. Suppose \(\deg F=h=k-r\), with one simple root \(-\alpha\)
in each of \(h\) distinct gaps corresponding to
\(\alpha\in(Q_i,Q_{i+1})\), and no other roots. Choose its scale so that
\(F(X)>0\) on \(X\ge0\). Across adjacent poles, \(D'(-Q_i)\) changes
sign every time, whereas \(F(-Q_i)\) changes sign in exactly the selected
\(h\) gaps. Since \(c_i=F(-Q_i)/D'(-Q_i)\), there are exactly
\(k-h=r\) residue sign changes. This interlacing construction is excluded
by (9), even with growing numerator degree. Pole-root coincidences are
omitted here; zero residues must first be removed and the support version
applied.

## General numerator: exact primitive clearing

Write \(F=\kappa G\), where \(G\in\mathbb Z[X]\) is primitive,
\(d=\deg G\le k\), \(G(0)\ne0\), and \(\kappa\in\mathbb Q\setminus\{0\}\).
Choose \(H=3^h\) clearing every pole and put

\[
 a_i=HQ_i,\quad P_i=\prod_{j\ne i}(a_i-a_j),\quad
 \widehat G(T)=H^dG(T/H).
\]

The content \(g_H\) of \(\widehat G\) is a power of 3: a prime other than
3 dividing every coefficient would divide every coefficient of the
primitive polynomial \(G\). Let \(G_H=\widehat G/g_H\), which is primitive
integral. The cleared numerator is

\[
 F_a(T):=\sum_i c_i\prod_{j\ne i}(T+a_j)
       =H^kF(T/H)=C G_H(T),\qquad
 C=\kappa H^{k-d}g_H.                                  \tag{10}
\]

Because \(F_a\) is integral and \(G_H\) is primitive, \(C\) is an integer.
Evaluation at the poles gives

\[
 c_i=\frac{C G_H(-a_i)}{(-1)^kP_i}.
\]

Thus the exact least positive multiplier is

\[
 C_{\min}=\mathop{\mathrm{lcm}}_{0\le i\le k}
   \frac{|P_i|}{\gcd(|P_i|,|G_H(-a_i)|)}.                  \tag{11}
\]

The convention \(\gcd(n,0)=n\) includes vanished residues. Formula (11)
keeps every odd prime. Its residue vector is primitive: if a prime divided
all its residues, then \(F_a/p\) would be integral, so primitivity of
\(G_H\) would force \(p\mid C_{\min}\); dividing the multiplier by \(p\)
would then still clear every residue, contradicting minimality. Every other
integral vector on the same numerator ray is an integer multiple of this
one.

The valuation of a pole product is

\[
 v_2(P_i)=\sum_{j<i}N_j+(k-i)N_i.
\]

Its maximum, attained at the last two poles, is

\[
 A_k:=\sum_{j=0}^{k-1}N_j\ge k(k-1)/2.                    \tag{12}
\]

Also \(v_2(C)=v_2(\kappa)\), because every extra factor in (10) is odd.

The exact real value, useful after (11), is

\[
 R(M)=\frac{H C_{\min}G_H(HM)}{\prod_{i=0}^k(HM+a_i)}      \tag{13}
\]

for the chosen positive multiplier. No source evaluation or common content
is dropped from this expression.

## The remaining primitive numerator cost

Since \(F(0)=c_0\prod_{j=1}^kQ_j\), one has

\[
 R(M)=\frac{c_0}{M}\frac{G(M)}{G(0)}
        \prod_{j=1}^k\frac{Q_j}{M+Q_j}.                  \tag{14}
\]

Let \(\rho=Q_1/(M+Q_1)\). If \(G(M)\ne0\), the fact that \(M\) is one
ordinary integer gives \(|G(M)|\ge1\). Combining (4) and (14),

\[
 |R(M)|\ge\frac{2^{L_r}\rho^k}{M|G(0)|}.                 \tag{15}
\]

More precisely, put \(\gamma=\log_2|G(0)/G(M)|\). The lower bound on
\(\log_2|R(M)|\) is
\(L_r+k\log_2\rho-\log_2M-\gamma\). Thus \(\gamma=O(k)\) and
\(r^2/k\to\infty\) force divergence. In particular, a polynomial with
nonnegative coefficients and positive constant coefficient has
\(G(M)\ge G(0)\), so \(\gamma\le0\). This first test excludes high moment
order for that guard; it gives no exclusion at all smaller orders.

There is a stronger conclusion whenever the source numerator has not
reached the precision of the last bank. Define

\[
 \nu=v_2(G(M)),\qquad G(M)\ne0.
\]

If \(\nu<N_k\), the integer-polynomial difference identity and (2) imply

\[
 G(-Q_k)-G(M)\in 2^{N_k}\mathbb Z_{(2)},\qquad
 v_2(G(-Q_k))=\nu.
\]

Consequently the last residue forces
\(v_2(\kappa)\ge A_k-\nu\). Since every \(Q_j\), \(j\ge1\), is a
dyadic unit, \(v_2(c_0)=v_2(\kappa)+v_2(G(0))\). Using
\(|G(M)|\ge2^\nu\) in (14) proves

\[
 |R(M)|\ge
 \frac{2^{A_k+v_2(G(0))}\rho^k}{M|G(0)|}
 =\frac{2^{A_k}\rho^k}{M\,\operatorname{out}_2(G(0))},
 \qquad \nu<N_k,                                      \tag{16}
\]

where \(\operatorname{out}_2(t)=|t|/2^{v_2(t)}\). This holds at every
numerator degree, without a sign-change hypothesis.

Thus a small auxiliary in this branch must pay a constant-coefficient odd
part on the \(2^{A_k-O(k)}\) scale. Avoiding that payment requires the
genuine high-precision branch \(v_2(G(M))\ge N_k\). That branch is not
excluded: even the elementary estimate there is only

\[
 \|G\|_1 M^{\deg G}\ge |G(M)|\ge2^{N_k}.                \tag{17}
\]

The result is a source-polynomial height/precision requirement, not a
supplier of a positive numerator meeting it at useful cost.

There is also an exact interface with polynomial gain. For positive actual
degree \(d\), let
\(\eta=(v_2(G(M))-\log_2\|G\|_1)/d\) and
\(\tau=\log_2((M+Q_1)/Q_1)\). Since
\(|G(0)|\le\|G\|_1\), (4) and (14) directly imply

\[
 \eta\le
 \frac{\log_2(M|R(M)|)+k\tau-L_r}{d}.                    \tag{21}
\]

This relation retains the actual image and primitive height. It may serve
as an arithmetic consumer of additional orbit information; it is not an
exclusion of an H1-dependent construction.

## First tests of positive definite numerators

A strictly positive polynomial on the real line makes its values at every
\(-Q_i\) positive. Its residues therefore alternate at every pole, so it
has \(k\) sign changes. Positive definite numerators really do escape the
minimum-sign class when their degree is positive; they need the separate
clearing test above.

First take the primitive quadratic

\[
 G_L(X)=L^2(X-M)^2+1,\qquad L\ge1,\qquad k\ge2.
\]

It has \(G_L(M)=1\) and \(G_L(0)=M^2L^2+1\). At every late pole,

\[
 G_L(-Q_i)=L^2z_i^2+1\text{ is a dyadic unit}\quad(i\ge1).
\]

Equations (11) and (12) therefore give the exact binary multiplier
\(v_2(C_{\min})=A_k\). For odd \(M\),
\(v_2(G_L(0))\) is 1 if \(L\) is odd and 0 otherwise. Hence

\[
 |R(M)|\ge
 \frac{2^{A_k+v_2(M^2L^2+1)}\rho^k}{M(M^2L^2+1)}.         \tag{18}
\]

For fixed \(L\), the auxiliary grows. If \(L\) is adjusted with the
window, a narrow positive valley can avoid this conclusion only by paying
an exponentially large primitive constant coefficient. This is a
necessary cost, not a proof that every adjusted quadratic fails.

The same test can release almost all moment conditions. For any
\(1\le h\le k/2\), take

\[
 G_h(X)=(X-M)^{2h}+1.
\]

It is primitive, positive on the real line, and takes value 1 at \(M\).
All late pole values \(z_i^{2h}+1\) are dyadic units. For odd \(M\),
\(v_2(G_h(0))=v_2(M^{2h}+1)=1\). Thus

\[
 v_2(C_{\min})=A_k,\qquad
 |R(M)|\ge\frac{2^{A_k+1}\rho^k}{M(M^{2h}+1)}.            \tag{19}
\]

Because \(\log_2(M^{2h}+1)\le1+k\log_2M\), (19) tends to infinity
uniformly in the allowed \(h\). This defeats this specific growing-degree
centered-plus-one repair, even when very few moments remain. It is not an
exclusion of all positive definite numerators.

### Full odd content is essential even for a sum of two squares

For

\[
 g(X)=(aX-b)^2+c^2,\qquad a,b,c\in\mathbb Z,\quad c\ne0,
\]

the raw valuation satisfies
\(v_2(g(M))\le2v_2(c)+1\). Indeed, unequal valuations of \(aM-b\) and
\(c\) give twice the smaller valuation; equal valuations give exactly
twice that valuation plus 1, because two odd squares sum to 2 modulo 8.
The zero value of \(aM-b\) is covered directly by \(g(M)=c^2\).
Also

\[
 \|g\|_1=(|a|+|b|)^2+c^2,
 \qquad \frac{2^{v_2(g(M))}}{\|g\|_1}\le2.
\]

This is a raw-polynomial bound. If \(t\) is its full positive content and
\(G=g/t\) is primitive, then exactly

\[
 \frac{2^{v_2(G(M))}}{\|G\|_1}
 =\operatorname{out}_2(t)
       \frac{2^{v_2(g(M))}}{\|g\|_1}
 \le2\operatorname{out}_2(t).                            \tag{20}
\]

An odd common factor multiplies the primitive gain. Primitivity of the
triple \((a,b,c)\) does not remove this effect. The explicit first test is

\[
 (a,b,c)=(5,1,8),\qquad
 g(X)=25X^2-10X+65=5(5X^2-2X+13).
\]

At the one ordinary positive integer \(M=5\), the primitive polynomial
\(G=5X^2-2X+13\) has

\[
 G(5)=128,\quad \|G\|_1=20,\quad
 2^{v_2(G(5))}/\|G\|_1=32/5>2.
\]

The raw gain is \(128/100=32/25\), multiplied by the odd content 5. This
is only a polynomial content calculation at a fixed integer; it asserts
no H1 word realization. In particular there is no universal primitive
gain bound of 2, or degree-normalized bound of \(\sqrt2\), from the raw
sum-of-squares argument. The remaining primitive gain must be passed
through (11), not accepted before full residue clearing.

## Root, sign, and multiplier controls

The actual seed7 parameterization is \(u=8M-1\), with

\[
 \Delta(u)=\frac{9(u-7)}{4096}
           =\frac{9(M-1)}{512}.
\]

The ordinary positive bank \(M=1\) is an actual zero. A bare factor
\((X-M)^{2h}\) also vanishes at the source; no residue sign argument may
erase that root. Adding 1 produces a different positive auxiliary, whose
cost is (19); it does not prove \(\Delta\ne0\). Every use of (14)--(17)
explicitly assumes \(G(M)\ne0\).

For a signed control, the negative ternary cycle
\(-5\mapsto-7\mapsto-10\mapsto-5\) gives the bank reset
\(8(-1)=9(-1)+1\). Here

\[
 M=-1,\quad Q_i=1-(8/9)^i,\quad M+Q_i=-(8/9)^i<0.
\]

The positive-source real comparison (7)--(9) is unavailable. In the
positive \(3x-1\) chart \(y=x-1\), an even step is
\(y\mapsto(y-1)/2\), so complete tolls need not be positive and the
increasing positive-pole hypothesis must not be imported.

For a multiplier control, the positive \(5x+1\) cycle is
\(1\mapsto3\mapsto8\mapsto4\mapsto2\mapsto1\). In the chart
\(y=3x+1\), divide the boundary value \(y=4\) by 4 to obtain the bank
reset

\[
 32\cdot1=25\cdot1+7.
\]

Its original-source data are

\[
 M=1,\quad N_i=5i,\quad Q_i=(32/25)^i-1,\quad\rho=7/32.
\]

The same moment and clearing arguments apply, replacing the clearing
prime 3 by 5. They restrict the auxiliary construction even on this
cycle; they do not contradict the cycle or supply a ternary H1 argument.
The depths there remain bounded. Positivity and the multiplier have
therefore not been silently converted into an orbit impossibility.

## What survived, and the next operation

For a fixed earliest pole, lower moment order with exactly the required
number of sign changes cannot produce a vanishing reciprocal auxiliary,
at any adaptive order. This is a construction obstruction, not an
integer-H1 obstruction. Allowing more sign changes is a live repair, and
positive definite numerators give a concrete way to do it. The centered
plus-one family fails its first full-clearing test, including at growing
degree. More general positive numerators remain open.

The strongest remaining finite arithmetic task is to choose a primitive
positive numerator \(G\) with genuine source precision
\(v_2(G(M))\ge N_k\), then apply (11) and (13) with all original poles.
Alternatively, a candidate in the lower-precision branch must explicitly
pay the constant-coefficient odd part in (16). For a quadratic square
guard, the concrete unresolved issue is whether its specialized odd
content survives the additional pole-by-pole residue multiplier at useful
cost. Formula (20) shows why raw height cannot settle this issue; formula
(11) specifies the next operation exactly. A bound on that combined
quantity, or an actual family achieving useful gain after that operation,
would be new information. No such bound or family is established here.

The circuit decomposition, explicit varying-source positive quadratic control,
and split-norm padding calculation are in [[theory/g1_tower/L3887_positive_reciprocal_guard_prices/_index|positive reciprocal numerators]].
The joint paid coefficient/image minimum is in [[theory/g1_tower/L3886_paid_bank_residue_norm/_index|adaptive bank residues]].
These are author arguments; no independent standing or whole-target
conclusion is asserted.

## Verification record

The argument is author-recorded. The finite exact controls are reproducible
through the shared evidence entry point named on the claim card. They
supply no independent review and no estimate on an infinite H1 source.
