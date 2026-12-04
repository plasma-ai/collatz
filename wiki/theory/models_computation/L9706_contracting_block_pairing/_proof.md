---
name: theory/models_computation/L9706_contracting_block_pairing/_proof
title: "Proof of L9706"
desc: "Three larger macro alphabets admit a same-type constructor whose complete height is controlled by actual native input congruences."
tags: []
sources: []
created: 2026-10-28T22:14:00Z
updated: 2026-10-28T22:14:00Z
---

# Proof of L9706

***

All words are in application order. Put
$P=12122,Q=1212122,U=P^2Q,V=PQ,R=UV^s$ with $s\in\{0,1,2\}$.
Their types are $(17,27),(12,19),(17+12s,27+19s)$ for U,V,R.
Write $F_R(x)=ax+\alpha$, $F_V(x)=bx+\beta$, and set

$$
b=\frac{531441}{524288},\quad\beta=\frac{1662005}{524288},\quad
c_R=\frac{\alpha}{1-a},\quad c_V=-\frac{1662005}{7153},\quad
\delta=c_R-c_V,\quad c_0=\frac{319}{13},\quad T(x)=\frac{16x-4}{3}.
$$

Direct calculation gives $0<a<1<b$, $a^2b<1$, $c_R>c_0$ and
$F_V^{-1}(c_R)>c_0$ for each of these three s. The block $UV^3$
is expanding; no claim for it is included.

## Full source height and actual ordinary input

For $x>c_0$, each P or Q has complete maximum $T(F_P(x))$ or
$T(F_Q(x))$. This follows by expanding its five or seven productions:
each has leading coefficient at most the displayed bound, the difference
is nonnegative at $c_0$, and one production attains it. In $x-c_0$
coordinates, P has slope $243/256$, Q has slope $2187/2048$ and
positive translation $729/208$; their slope product exceeds one.
Consequently the final Q endpoint in either $P^2Q$ or PQ exceeds all
earlier P endpoints. Each subsequent V also increases the cut.
Therefore every R or V has complete maximum $T$ of its ending cut.

Pure V has a negative fixed point, and each displayed $c_R$ is
nonintegral. An ordinary positive source contains both R and V. All its
macro cuts exceed $c_R$: below that point R increases and V strictly
increases, and neither map sends a point above it below it. Such a
cycle cannot meet the lower half-line. Its greatest cut X follows V
and starts an R-run, and $M=T(X)$.

At that cut, the incoming exponent 2 gives $x\equiv1\pmod3$.
If R has type $(n_R,E_R)$ and numerator $N_R$, its exact outgoing
native cylinder is

$$
3^{n_R}x+N_R\equiv2^{E_R}\pmod{2^{E_R+1}}.
$$

This congruence gives an odd integral endpoint, and the elementary
forward/backward denominator argument gives all intermediate native
valuations. Combining it with the incoming congruence yields the least
positive representatives below; thus $X\geq L_s$.

| s | $c_R$ | $L_s$ | Modulus |
|---|---|---|---|
| 0 | $595002959/5077565$ | 586557307 | 805306368 |
| 1 | $539279502558559/1738366812781$ | 396654238115707 | 422212465065984 |
| 2 | $403548442786221609839/420491770248316829$ | 193880360612537968507 | 221360928884514619392 |

These are exact cylinder calculations, not bounds inferred from a census.
For $s=0$, the shorter outgoing P prefix and incoming exponent 2 already
give $x\equiv379\pmod{1536}$, which suffices below.

## Constructor and closure

Let $\ell\geq1$ divide half of every R-run length. Define

$$
A=a^\ell,\quad p=3^{n_R\ell},\quad q=2^{E_R\ell},\quad K=p+q,
\qquad\lambda=\frac{Ab+1}{b(A+1)},\quad\rho=Ab\lambda,
$$

and $H(x)=\lambda x+(1-\lambda)c_V$.
Then $1/b<\lambda<1$ and $0<\rho<1$; the latter is equivalent
to $bA^2<1$. Write $W=R^\ell=ZV$, possible since R ends in V.
Leave V unchanged and replace $WW$ by $S=WVZ$. The types agree.

The identities are $F_VH=HF_V$ and $F_SH=HF_{WW}$.
To prove the second, append V and compare WWV with WVW. In
$t=x-c_V$ coordinates, V sends $t$ to $bt$ and W sends it to
$At+e$, where $e=(1-A)\delta$. The translations of WWV and WVW
are $b(A+1)e$ and $(Ab+1)e$. Their ratio is $\lambda$ and their
slopes agree. Cancelling the appended V proves the identity for S.
Thus every permitted cyclic grouping gives a closed target of the same type.

## Exact complete maximum

Put

$$
B_\ell=c_V+\frac{b(1-A^2)\delta}{1-bA^2}.
$$

This decreases with $\ell$, since $b(1-z)\delta/(1-bz)$ increases
with z and $A^2$ decreases. Exact calculation gives

$$
B_1<195\ (s=0),\qquad B_1<517\ (s=1),\qquad B_1<2703\ (s=2).
$$

Hence $X\geq L_s>B_\ell$ for every ordinary source in the statement.
Also $B_\ell>F_V(c_R)$, so
$H(X)>F_V^{-1}(X)>c_R$. At the smallest source cuts,
$H(c_R)>F_V^{-1}(c_R)>c_0$, preserving positivity and the
endpoint-production formula throughout the construction.

In the extension WVW starting at H(X), the W cuts contract toward
$c_R$. The inserted V ends at

$$
Z_\ell(X)=\rho X+(1-\rho)B_\ell.
$$

All R/V productions inside this extension are at most
$T(\max\{H(X),Z_\ell(X)\})$. The actual prefix S obeys the same
bound. Every other pair begins at a source cut at most X, so monotonicity
bounds all its productions as well, even if its starting H cut is below
$c_R$. A neutral V contributes at most $T(H(X))$.

The source V immediately preceding X gives a target neutral V attaining
$T(H(X))$. The inserted V in the first WW pair starting at X attains
$T(Z_\ell(X))$. Both are actual productions, so

$$
M'=\max\{\lambda M+(1-\lambda)T(c_V),
\rho M+(1-\rho)T(B_\ell)\}<M.
$$

Every unhalved production is charged. The strict inequality uses the
actual ordinary condition $X\geq L_s$, rather than a real fixed-point
argument or a fictitious lower bound for rational cycles.

## Integral recovery and resonance

The cut map can also be written

$$
H(x)=\frac{(3^{12}p+2^{19}q)x-1662005q}{3^{12}(p+q)}.
$$

For an integral source cut its denominator divides $3^{12}K$. Same-type
closure also makes it divide $D=2^E-3^n$, which is coprime to six.
Thus $\gcd(D,K)=1$ recovers an integral positive target cut.
Forward and backward denominator divisibility then gives integral
intermediate labels; the cyclic equations force oddness and exact native
valuations. Source nonterminality gives $E<2n$, so the same-type target
is nonterminal as well.

For $\ell=2^j$, the values $K=3^{n_R\ell}+2^{E_R\ell}$ are pairwise
coprime. Indeed modulo an odd common prime divisor, the ratio
$3^{n_R}/2^{E_R}$ cannot have both of the distinct prescribed
power-of-two orders. Each K is odd and coprime to six.

For R=U, $K_1=263357891=3607\cdot73013$ and
$K_2=34691580209148553$. The two positive-conductor words below
have U-run lengths divisible by four, so $\ell=2$ satisfies the
recovery condition where $\ell=1$ fails:

| Source | Type | $\gcd(D,K_1)$ | $\gcd(D,K_2)$ |
|---|---|---|---|
| $U^{304}V^{601}$ | (12380,19627) | 3607 | 1 |
| $U^{36508}V^{73012}$ | (1496780,2372944) | 73013 | 1 |

Positivity of D follows from $ab^2<1$ and the displayed counts.
These are conditional ordinary implications, not asserted integer cycles.
If every available K resonates, the actual source quotient residue or
another compatible constructor is still needed. Repeating a word does
not enlarge its maximal R-run lengths. All Q's in these alphabets are
isolated, so this construction addresses patterns different from a
common grouping of nontrivial Q-runs.
