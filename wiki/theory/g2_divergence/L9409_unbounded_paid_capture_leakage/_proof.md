---
name: theory/g2_divergence/L9409_unbounded_paid_capture_leakage/_proof
title: "Proof: an ordinary lift of a rational zero and negative cycle"
desc: "A finite exact seed pays the whole original floor; an integer exponent progression leaves enough source height for arbitrarily large output-cycle amplitude growth."
tags: []
sources: []
created: 2026-10-28T20:46:54Z
updated: 2026-10-28T20:46:54Z
---

# Proof: an ordinary lift of a rational zero and negative cycle

***

This is an author-recorded proof of
[[theory/g2_divergence/L9409_unbounded_paid_capture_leakage/_index|the unbounded original-paid capture family]].
Every member has one positive integer original and one unchanged smaller
output. Different members have different originals. No limit of those
originals is used as an integer orbit.

## The finite rational certificate

Extend the shortcut map to rationals with odd denominator, taking parity
from the numerator modulo two. This auxiliary calculation defines the
finite certificate; the positive integer payments are constructed below.
Put

$$
D_0=3^{37}=450283905890997363,\qquad C=1150877825074878694,
\qquad b=-C/D_0,\qquad a=b+1.
$$

Thus $a=-700593919183881331/D_0$, with $-2<a<-1$. Write
$a_s=T^s(a)$, $b_s=T^s(b)$ and $p_s=3^{q_a(s)}/2^s$, with odd
counts strictly before the clock. The output reaches zero at clock 57,
with the following length-57, weight-37 parity word:

~~~text
011111111111001111110111001011111101100001011010010010101
~~~

Exact iteration gives:

| $s$ | $a_s$ | $b_s$ | $q_a(s)$ | $q_b(s)$ |
|---:|---:|---:|---:|---:|
| 23 | $-29166778931/3^{20}$ | $-26067415019/3^{18}$ | 17 | 19 |
| 55 | $-25$ | $-2/3$ | 39 | 36 |
| 57 | $-55$ | $0$ | 41 | 37 |
| 66 | $-25$ | $0$ | 46 | 37 |

At clock 23, $k=q_a-q_b=-2$ and $R=3^k(b_{23}+1)-a_{23}=1$.
No earlier clock has both $k<0$ and $R\le1$. From clock 55 the source
repeats the negative cycle

$$
-25,-37,-55,-82,-41,-61,-91,-136,-68,-34,-17.
$$

Its length is 11, its weight is seven, and its homogeneous multiplier is
$\lambda=2187/2048>1$. The finite prefix satisfies $p_s>1$ for
$1\le s\le66$, $p_{55}=3^{39}/2^{55}>100$, and

$$
\max_{1\le s\le66}\frac{a-a_s}{p_s-1}
=\frac{250310013292883968}{450283905890997363}<1.
$$

The maximum is at $s=1$. These are finite exact computations from the
displayed rational inputs, regenerated in `util/captures.py` of the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|shared evidence]].
The word is also checked by backward iteration from zero.

At each cycle position, $a_s$ repeats while $p_s$ multiplies by
$\lambda$ on every turn. Hence for every $s>0$,

$$
p_s>1,\qquad a_s-a\ge -(p_s-1). \tag{1}
$$

The finite check therefore supplies every source-floor inequality through
the period, rather than a sampled asymptotic estimate.

## One ordinary payment per member

Choose any integer $\ell\ge0$ and set

$$
E=6569009378645165518+9906245929601941986\ell,
\qquad m=\frac{2^E-C}{3^{37}},\qquad n=m+1.
$$

Repeated squaring verifies

$$
2^{6569009378645165518}\equiv C\pmod{3^{38}},\qquad
2^{9906245929601941986}\equiv1\pmod{3^{38}}.
$$

Both exponents are divisible by 11. Thus $m,n$ are ordinary positive
integers, $n\equiv1\pmod3$, and $E=55+11j$ for a positive integer $j$.
Since $C\equiv2\pmod4$ and $3^{37}\equiv3\pmod4$, also
$n\equiv3\pmod4$. The exponents are enormous but finite; their modular
identities require only logarithmically many exact modular operations.
No formal 2-adic output is being used as an ordinary payment.

Put $D=2^E/3^{37}$. The actual integer orbits satisfy, for $0\le s\le E$,

$$
x_s=a_s+p_sD,\qquad
y_s=b_s+\frac{3^{q_b(s)}}{2^s}D. \tag{2}
$$

At zero these are the definitions of $n,m$. At each $s<E$ the
differences from their odd-denominator shadows have 2-adic valuation
$E-s\ge1$, since every remaining factor is a power of three.
Thus the actual integer and its shadow have equal parity. Applying the
same affine branch proves (2) at $s+1$. Ordinary integrality is initially
paid by the congruence and thereafter preserved by the actual map.

The common translation cancels from $R_s=3^{q_a(s)-q_b(s)}(y_s+1)-x_s$.
Since $x_s+1>0$, the condition $Q_s\le1$ is equivalent to $R_s\le1$.
Consequently the actual pair has its first negative capture at 23, with
$k=-2$ and $Q=1$. Further, (1) and $D>1$ give for every $1\le s\le E$

$$
x_s-n=(a_s-a)+(p_s-1)D\ge(p_s-1)(D-1)>0. \tag{3}
$$

This pays the full original floor, not a new floor chosen at capture.
Equation (2) gives $y_{57}=2^{E-57}$ and $y_E=1$.

The evidence also replays the ordinary pair
$(335741867784553263103,335741867784553263102)$ through clock 66,
checking (2), capture and the original floor. It is a finite-prefix
control, not a substitute for a progression member. The induction proves
the latter's entire finite path, without simulating its enormous number
of steps.

## Height remaining after output cycle entry

At $E=55+11j$ the source shadow is $-25$, $q_a(E)=39+7j$, and
$q_b(E)=37$. Set $K=2+7j$. Then

$$
(x_E,y_E,k_E)=(3^K-25,1,K),\qquad
Q_E=\frac{2\cdot3^K}{3^K-24}>2. \tag{4}
$$

Since $n<D$, $K\ge9$ and $p_E=p_{55}\lambda^j$,

$$
\frac{x_E}{n}>\frac{p_E}{2}>50\lambda^j. \tag{5}
$$

Take $r=\lfloor j/22\rfloor$. The exact inequality $3^{77}>2^{122}$
gives $\lambda^{11}>2$, and therefore

$$
\frac{x_E}{n}>50\,2^{j/11}>4^r.
$$

For positive integers $z$, $T(z)\ge z/2$. Hence, without predicting any
source branches after $E$,

$$
x_{E+u}\ge x_E/2^u>n\quad(0\le u\le2r). \tag{6}
$$

Together with (3), this proves $E+2r<\sigma$, whether $\sigma$ is finite
or infinite. The shadow is used only through $E$; its binary credit is
not silently extended beyond that clock.

## Amplitude growth and full output depth

For a positive orbit $z_t$, let
$F_z(t)=(z_t+1)/(3^{q_z(t)}/2^t)$. An odd step leaves $F_z$ unchanged;
an even step multiplies it by $(z_t+2)/(z_t+1)$. In particular,
$Q=F_y/F_x$. After $E$ the output is exactly $1,2,1,2,\ldots$, so over
$2r$ steps $F_y$ multiplies by $(4/3)^r$. Throughout (6), $x\ge n\ge7$,
so every source step multiplies $F_x$ by at most $9/8$. Thus

$$
Q_{E+2r}>2\left(\frac{4/3}{(9/8)^2}\right)^r
=2(256/243)^r. \tag{7}
$$

The exact inequality $2^{111}>3^{70}$ gives $(256/243)^{14}>2$.
Since $r\ge(E-297)/242$ and $n<2^E$,

$$
Q_{E+2r}>2^{1+r/14}
\ge2^{E/3388+3091/3388}>2^{E/3388}>n^{1/3388}. \tag{8}
$$

The progression makes $n$ unbounded. Therefore no universal constant,
or universal $n^{o(1)}$ ceiling, bounds $Q$ after capture and before
original descent. This varies $n$ across the family; it does not assert
unbounded $Q$ for one fixed original.

After $E$, $v_2(y_t+1)$ alternates one and zero. Directly taking the
entire future supremum gives $D_y(t)=3$ at output one and $D_y(t)=1$
at output two. Thus cofinally bounded full output depth coexists with
arbitrarily large pre-descent amplitude. These outputs converge, so this
full-depth property supplies no output divergence.

## Controls and exact scope

The source shadow cycle is the sign-conjugate of the positive native
$3x-1$ cycle through 25. Its multiplier is $2187/2048$; the actual
positive-three output cycle gives the distinct gain $4/3$ used in (7).
The evidence retains that signed cycle and the positive $5x+1$ cycle
$1,3,8,4,2$. Nothing excludes native controls by a sign-blind descent
argument. The positive-three constants prove a failure of the proposed
capture bound, not global Collatz convergence.

The original cost is explicit in $n=(2^E-C)/3^{37}+1$, and every
claimed clock is finite. Neither a source-independent finite bound nor
a subpolynomial bound in this original can hold on the stated domain.
A larger original-dependent ceiling, a cofinal estimate, or an estimate
under a divergent-H2 hypothesis remains open. The sources in this family
are not proved divergent or H2; long finite shadows do not establish
either full future property.
