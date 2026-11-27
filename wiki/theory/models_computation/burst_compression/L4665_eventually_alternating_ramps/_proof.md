---
name: theory/models_computation/burst_compression/L4665_eventually_alternating_ramps/_proof
title: "Eventually alternating binary ramps have no ordinary source: proof"
desc: "An explicit folded product with full price and entire nonzero tail."
tags: []
sources: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:10:00Z
---

# Eventually alternating binary ramps have no ordinary source: proof

***

Put $C_j=\sum_{a<j}\epsilon_a$, $q=8/9$, $z=128/243$, and $F(X)=\sum_{j\ge0}q^{\binom j2+C_j}X^j$. The sum converges in $\mathbb Q_2$ at $z$. Assume $F(z)=w\in\mathbb Z$ for contradiction. [[theory/models_computation/burst_compression/L4493_source_quotient_interface/_proof|The source-pair definitions and complete prefix price]] remain in force; coordinates absent from the terminal support are zero.

## Exact construction

Take $n=2t$, where $t\ge3$ is odd and divisible by three. Thus these
orders are cofinal, $n\equiv6\pmod {12}$. First suppose the local word
at $M=18n$ is alternating with $\epsilon_M=0$. Then

$$
 u_h=\lfloor h^2/2\rfloor,\qquad c=t+1.
$$

All polynomials below have integer coefficients. In a second variable
$X$, define

$$
 A(X)=\prod_{j=0}^{t-1}(1-Y^{2j+1}X),\qquad
 P(W)=\prod_{j=1}^{t-1}(1-Y^{4j}W).
$$

Let $E_*(Y)$ and $O_*(Y)$ be the sums of $Y^{\sum_{j\in S}(2j+1)}$
over respectively even and odd subsets $S\subseteq\{1,\ldots,t-1\}$.
Thus $E_*(0)=1$, $v_Y(O_*)=3$, and

$$
 E_*+O_*=\prod_{j=1}^{t-1}(1+Y^{2j+1}),\qquad
 E_*-O_*=\prod_{j=1}^{t-1}(1-Y^{2j+1}).
$$

Put $Q(X)=A(X)(O_*+E_*X)$. Write $Q_{\rm ev}$ and $Q_{\rm od}$
for its even and odd parts in $X$, without dividing coefficients by
two in the construction. Define $V_k(Y)$ by

$$
 H(X)=X^{t+1}P(X^2)
       \bigl(Q_{\rm ev}(X)+YQ_{\rm od}(X)\bigr)
       =\sum_{k=t+1}^{4t}V_k(Y)X^k.
$$

Finally set

$$
 \sigma=5t^2-2t,\qquad
 R_k(Y)=Y^{\sigma-\lfloor(k-1)^2/2\rfloor}V_k(Y).
 \tag{FP}
$$

The apparently negative powers in (FP) cancel coefficientwise. Here is
an explicit check. A term of $P$, $A$, and $O_*+E_*X$ has
indices $\ell,d,b$, respectively, where $0\le\ell\le t-1$,
$0\le d\le t$, and $b=0,1$. Its coordinate is
$k=t+1+2\ell+d+b$. If $b=1$, its $Y$-exponent is at least

$$
 2\ell(\ell+1)+d^2+((d+1)\bmod2).
$$

If $b=0$, the lower bound is
$2\ell(\ell+1)+d^2+3+(d\bmod2)$.
For each case, subtract this lower bound from
$\lfloor(k-1)^2/2\rfloor$. The resulting function is nondecreasing
in $\ell,d$. Its maximum at $\ell=t-1,d=t$ is respectively
$5t^2-2t$ or $5t^2-6t-2$. This proves integrality in (FP)
term by term, before any cancellation or primitive division.

## All gap rows vanish

For completeness the polynomial matrix is
$A(Y)_{ik}=Y^{\lfloor(i-k)^2/2\rfloor}$ on the displayed support.
Put $\ell=i-1$,
$E(W)=\sum_{2s}R_{2s}Y^{u_{1-2s}}W^s$ and
$O(W)=\sum_{2s+1}R_{2s+1}Y^{u_{-2s}}W^s$.
Expansion of the two quadratic exponents gives the row equations

$$O(Y^{-2\ell})+Y^{2\lceil\ell/2\rceil}E(Y^{-2\ell})=0,
\qquad 0\le\ell<n.$$

Substituting the displayed $H$ gives the expressions used below.


The folded equations displayed below say that, for even
$\ell=2j$, the row is zero exactly when $H(Y^{-2j})=0$.
For odd $\ell=2j+1$, its polynomial expression is a nonzero Laurent
monomial times $P(Y^{-2(2j+1)})Q(Y^{-(2j+1)})$.

All odd rows vanish because $A$ has the required roots.
For even rows $j=1,\ldots,t-1$, the factor $P$ vanishes.
The sole remaining row is $j=0$. At $X=1$,

$$
 Q_{\rm ev}(1)+YQ_{\rm od}(1)
 =\frac{(1+Y)Q(1)+(1-Y)Q(-1)}2=0.
$$

Indeed $Q(1)=(1-Y)A'B'$ and
$Q(-1)=-(1+Y)A'B'$, where
$A'=\prod_{j=1}^{t-1}(1-Y^{2j+1})$ and
$B'=\prod_{j=1}^{t-1}(1+Y^{2j+1})$.
The displayed half is only an identity over $\mathbb Q[Y]$;
the actual even/odd-part construction is integral. Hence $AR=0$
over $\mathbb Z[Y]$.

## Degree and height are paid together

The $Y$-degree of each $V_k$ is at most $4t^2-2t$.
Since the least $\lfloor(k-1)^2/2\rfloor$ on this support is
$(t^2-1)/2$,

$$
 L:=\max_k\deg R_k
 \le (17t^2-8t+1)/2\le9t^2.
$$

The sum of absolute values of all coefficients of all $R_k$ is
at most $2^{3t-2}$: the three factors contribute respectively
$2^{t-1}$, $2^t$, and $2^{t-1}$. Separating parity, inserting
monomials, and (FP)'s shifts do not increase this coefficient norm.
Consequently the entire specialization denominator gives

$$
 r=9^LR(8/9)\in\mathbb Z^{2n+1},\qquad
 \|r\|_\infty\le9^{9t^2}2^{3t-2}
 <9^{4t^2+1}2^{64t^2}=R_n.
$$

For the last inequality, $9^5<2^{16}$ already leaves more than
$48t^2-3t+2$ bits of slack. This is a direct full-coefficient
bound. It does not waive the $9^L$ charge or invoke a small free
height without reconstructing the other coordinates.

## The entire tail is nonzero

For the first tail row $i=n+1=2t+1$, the coordinate-weighted sum is
a common Laurent monomial times $H(Y^{-2t})$. In $P(Y^{-4t})$,
each factor has a unique lowest monomial, obtained by taking its
second term. The same is true of every factor of $A(Y^{-2t})$.
In $O_*+E_*Y^{-2t}$, the unique lowest monomial is $Y^{-2t}$
from the constant term of $E_*$.

Their product is the unique lowest monomial in $Q(Y^{-2t})$.
Its $X$-degree is $t+1$, which is even. Passing to
$Q_{\rm ev}+YQ_{\rm od}$ therefore leaves this term unchanged and
only raises odd-degree terms. Including $P$ and $X^{t+1}$, the
unique minimum comes from coordinate $k=4t=2n$, with coefficient
$\pm1$. In particular $R_{2n}(0)=-1$.

After substituting $Y=8/9$, all other monomials have strictly larger
two-adic valuation. Thus, in L4485's notation,

$$
 v_2(m_{n+1}(r))
 =\min_k\{v_2(r_k)+3u_{n+1-k}\},\qquad\delta(r)=0.
$$

L4485 excludes cancellation by the entire future tail, not just by a
finite truncation. L4493 then supplies the contradiction for one fixed
ordinary integer $w=F(z)$: the paid pair must eventually satisfy
$A_r=wB_r$, whereas its entire remainder is nonzero.

## Eventual alternation, controls, and exact scope

An eventually alternating word has the same local construction once
the whole interval $M+1-2n,\ldots,M+n-1$ is past its initial segment.
Choose $M=18n+s$, $s\in\{0,1\}$, so that $\epsilon_M=0$.
For $s=0$ the existing consumer applies verbatim. For $s=1$,
the same termwise denominator calculation gives, with the full original
prefix still present,

$$
 E=328n^2+142n+7,\qquad
 V=540n^2+217n+17.
$$

The coefficient-size bound is still $5\|r\|_\infty$, and the positive
quadratic precision-minus-height coefficient is unchanged. The future
tail threshold is $51n+13$, which is larger than the proved zero excess.
This proves the stated eventual-alternation exclusion at author standing.

This does not infer any extraction of an arbitrary H2 orbit into the
periodic class. The $3x-1$ cycle controls have bounded periodic burst
sizes, whereas these ramp sizes grow. The polynomial construction itself
is sign-independent. Its ordinary-integer contradiction retains a single
fixed $w$; moving finite realizers and formal two-adic sources do not
supply it. For multiplier five, the original prefix denominator alone
has leading charge $328\log_2(5)>540$; this full-price consumer fails
even before paying the newly constructed input. No control cycle is
excluded by the algebra.

## Finite checks

The literal formula is recomputed at n=6,18,30. Its degrees are 42,444,1266, and the sums of absolute coefficients are 54,2587108,138338489670. Every polynomial row and the unique lowest weighted term are checked, together with the full specialization and both anchor parities. These finite checks test the formula; the argument above supplies cofinality.

**Standing.** Author-recorded, tier 0. No independent review, general binary-word selector, arbitrary no-33 exclusion or H2 extraction is asserted.
