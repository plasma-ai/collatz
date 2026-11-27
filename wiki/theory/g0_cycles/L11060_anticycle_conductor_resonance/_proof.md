---
name: theory/g0_cycles/L11060_anticycle_conductor_resonance/_proof
desc: "Ordinary S pays a finite conductor factor; exact target spectra and prime orders isolate the unresolved positive resonance."
tags: []
sources: []
created: 2026-10-29T02:35:00Z
updated: 2026-10-29T03:58:30Z
---

# theory/g0_cycles/L11060_anticycle_conductor_resonance/_proof

## Ordinary admission from a common affine factor

Let n,b be positive integers and Q,sigma integers. Write
$p=3^n$, $r=2^b$, $c=r-p>0$ and
$C(S)=(pS+Q)/r$. Suppose a fixed edge is
$F(S)=(3S+\sigma)/2$. Set

$$
X=S+\sigma,\qquad L=Q+\sigma c,\qquad
K=L/(2^{v_2(L)}3^{v_3(L)}).
$$

Assume $L>0$. The block consisting of $l\ge0$ fixed edges followed by C
has the equation

$$
X_{\mathrm{next}}=
\frac{3^{n+l}X+2^lL}{2^{b+l}}.                         \tag{1}
$$

For a cyclic order with total length t and clock a, unrolling (1) at any
boundary gives $DX=LT$ for an integer T, where $D=2^a-3^t>0$.
Since D is prime to six, $\gcd(D,L)=g:=\gcd(D,K)$. Ordinary boundary
integrality therefore implies

$$
\frac Lg\mid X                                                   \tag{2}
$$

at every boundary. K retains its prime multiplicities; replacing it by a
squarefree kernel would invalidate this argument in general.

Let w be a positive exponent word of length n and clock b, with

$$
\rho(w)=\sum_{i=0}^{n-1}3^{n-1-i}2^{w_0+\cdots+w_{i-1}},
\qquad \gamma=\frac{\rho(w)+c}{L},\qquad z=\gamma X-1.
$$

The change of variable turns F into $z\mapsto(3z+1)/2$ and C into
$z\mapsto(pz+\rho(w))/r$, exactly the composed unit map for w.
If $g\mid \rho(w)+c$, (2) makes z an integer at every boundary.
It is odd: $\rho(w)$ and c are odd, and g is odd, so
$(\rho(w)+c)/g$ is even.

Concatenate the actual words, l ones followed by w. The resulting closed
target has multiplier $3^t/2^a<1$ and positive forcing, so its initial
value is $\rho(v)/D>0$. This proves positivity without assuming that the
affine expression for z was positive in advance. At any internal phase,
forward transport from an integer boundary gives a dyadic denominator;
the rotated closed-word formula gives an odd denominator. Their
intersection is integral. The rotated numerator and D are odd, so every
phase is odd and each prescribed exponent is the exact valuation.

If a periodic profile q for w satisfies $w_i=\alpha_i+q_{i+1}-q_i$ and
$0\le q_i\le H_i$, repeat it on the copies and keep its boundary value
constant along the fixed edges. This gives a boxed target. Its source
numerator is $N(q)=2^{q_0}\rho(v)$, hence is divisible by D. A box-free
word still supplies the ordinary cycle needed for leastness, but it is
not a boxed construction. If $a<2t$, the target cannot be the fixed cycle
at one, whose exponent at every step is two. Its primitive period is at
most t, so it contradicts a globally least nonfixed source of period 2t.

This criterion uses the entire ordinary S conductor. Rational full U
alone does not imply (2).

## A literal template where the universal factor fails

The retained source word, root and all signed states are in
[assets/template.json](evidence/assets/template.json). At root 25 of the
forcing-251 control, four initial fixed edges precede a U anticycle with
initial state $(h,U)=(2,3)$ and final state $(-2,-3)$. Its data are

$$
\begin{aligned}
\alpha={}&(1,1,3,2,1,1,1,3,1,1,1,1,1,1,2,5,2,1,3,2,2),\\
H={}&(2,4,4,2,1,2,2,2,0,3,4,4,6,6,6,5,1,1,1,1,2).
\end{aligned}
$$

Both physical exponent tracks are positive. The full signed recurrence
$2^{\alpha_i}U_{i+1}=3U_i+2^{\max(-h_i,0)}-2^{\max(h_i,0)}$
is checked at every edge, including the antiperiodic seam. Reflection
preserves alpha and H. Fixed edges have $(\alpha,H)=(1,2)$ and
$\sigma=5$. Direct composition of the S forcings $1+2^{H_i}$ gives

$$
\begin{aligned}
(n,b)&=(21,36),& Q&=560836332719,\\
c&=58259123533,&
L&=852131950384=16K,\\
K&=53258246899=11\cdot13\cdot53\cdot191\cdot36791.
\end{aligned}
$$

For each divisor g of K, test whether a positive word of length 21 and
clock 36 has $g\mid\rho(w)+c$. The complete classifications are:

| Target restriction | Minimal failed divisors | Maximal successful divisors |
| --- | --- | --- |
| A periodic q in the full box | 21449153, 7027081 | 25348999, 5261113, 1447589 |
| No box restriction | 1004872583, 372435293 | 278838989, 91352053, 77297891, 1447589 |

Failure is upward closed under divisibility; success is downward closed.
Every one of the 32 divisors lies in exactly one of these classes.
The positive words and profiles for the maximal successes are retained
explicitly. The negative entries are recomputed by the complete method
below. In particular, no factor with denominator supported on 2 and 3
can work: such a factor would require $K\mid\rho(w)+c$.

Restoring the four fixed edges yields $(t,a)=(25,40)$ and

$$
D=252223018333=251\cdot1004872583,\qquad
\gcd(D,K)=1004872583.
$$

There is no positive 25-word of clock 40 whose numerator is divisible
even by D/251. Thus keeping the actual conductor and allowing box-free
targets do not repair this rational control. Its full unit U is integral,
but its S at the displayed root has denominator 251. The ordinary
forcing-251 physical cycle is not an ordinary unit source.

## Completeness of the finite calculation

A positive word of length n and clock b is uniquely determined by prefix
positions $0=b_0<b_1<\cdots<b_{n-1}<b$; its last prefix endpoint is b.
Split the exponent interval at $s=\lfloor b/2\rfloor$. If j positions
are below s and $m=n-j$ are at least s, then

$$
\rho(w)=3^m
\sum_{i<j}3^{j-1-i}2^{b_i}
+2^s\sum_{i<m}3^{m-1-i}2^{b_{j+i}-s}.                \tag{3}
$$

Enumerate all j for which both sets fit. Join the two finite lists by
their residues modulo g, using the required sum $-c$. The lists cover

$$
\sum_j {s-1\choose j-1}{b-s\choose n-j}
={b-1\choose n-1}
$$

words. This is 3247943160 for the bare template and 25140840660 for
the restored control, represented without visiting every pair individually.

For the boxed test put $A_i=\sum_{k<i}\alpha_k$. The constraints are
$0\le q_0+b_i-A_i\le H_i$. Each half list carries the exact finite set
of allowable q_0 values. A joined word is boxed exactly when the two sets
intersect. Retaining one left list for each pair (residue, allowable set)
preserves existence. The terminal condition is automatic because both
clock sums equal b. This includes every possible q_0, not just zero.

The evidence rechecks the four minimal failed cases, verifies the seven
maximal-success certificates, checks all 32 divisor implications, and
rechecks the restored-control failure. Small complete direct enumerations
also check the implementation's residue and box bookkeeping. There is no
bounded source census or numerical approximation in this calculation.

## Ordinary sources are confined to a positive resonance

Take an odd number J of reflected anticycles and let $L_f$ be the total
number of fixed edges, distributed arbitrarily. Then

$$
t=21J+L_f,\qquad a=36J+L_f.
$$

For a prime p dividing K put $x=2^{36}/3^{21}$ and $y=2/3$ modulo p.
The condition $p\mid D$ is $x^Jy^{L_f}=1$. Modulo 53, y has order 13,
$x^{13}=23$, and 23 has order four. Hence $53\mid D$ implies $4\mid J$,
impossible here. Thus $\gcd(D,K)$ divides

$$
g_*=1004872583=11\cdot13\cdot191\cdot36791.
$$

The box-free spectrum supplies a target for every proper divisor of
$g_*$. A globally least ordinary source must therefore have $g_*\mid D$.
For its four primes, $xy^4=1$ and the exact orders of y are respectively
10, 4, 95 and 18395. Consequently

$$
g_*\mid D
\quad\Longleftrightarrow\quad
L_f-4J\equiv0\pmod{1398020}.                         \tag{4}
$$

Even without leastness, $53\nmid D$ and (2) imply that every ordinary
boundary X is a positive multiple of at least $16\cdot53=848$.
Equation (1) has the form

$$
X_{i+1}=\lambda_iX_i+\mu,\quad
\lambda_i=\frac{3^{21}}{2^{36}}\left(\frac32\right)^{l_i},
\quad \mu=\frac L{2^{36}}.
$$

If $L_f\le4J$, then $\lambda_i\ge3^{21}/2^{36}$ and the cyclic product
gives the contradiction

$$
\begin{aligned}
1&=\prod_i\left(\lambda_i+\frac{\mu}{X_i}\right)\\
&\le
\left[
\frac{3^{25}}{2^{40}}\left(1+\frac{L}{3^{21}\cdot848}\right)
\right]^J
=\left[\frac{928683288666}{1099511627776}\right]^J<1.
\end{aligned}
$$

Combining this with (4), every least-source survivor must satisfy
$L_f=4J+1398020k$, $k\ge1$. The exact integer comparison
$2^{1054}<3^{665}$ implies, from $D>0$,

$$
250J>1398020\cdot389\,k=543829780\,k.
$$

Since J is odd, $J\ge2175321$. This lower bound does not exclude the
unbounded positive resonant stratum.

## Controls and exact limitation

The affine identity is forcing covariant: with forcing f, its change of
variable is $z=\gamma(S+\sigma f)-f$. It therefore supplies no sign
separation by itself. The literal multiplier-three positive-forcing
template and the ordinary divisor (2) are additional assumptions.
Native $3x-1$ and $5x+1$ cycles do not have these literal template data;
their absent antecedents are not a control result separating the maps.
The occupied forcing-251 control expressly retains its nonordinary unit S.

The negative spectrum concerns one stationary common factor, the same w
at each visit. It does not rule out visit-dependent corrections, dependence
on the complete order, a different-clock descent, or mixed forms using
all physical minima. No positive ordinary source in the remaining stratum
is exhibited. The general half-target implication remains open.
