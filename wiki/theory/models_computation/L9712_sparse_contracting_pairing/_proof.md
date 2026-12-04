---
name: theory/models_computation/L9712_sparse_contracting_pairing/_proof
title: "Proof of L9712"
desc: "Pairing contracting sparse blocks."
tags: []
sources: []
created: 2026-10-29T03:30:00Z
updated: 2026-10-29T03:30:00Z
---

# Proof of L9712

***

Use the P/Q definitions of [[theory/models_computation/L9711_sparse_expansion_descent/_index|L9711]],
whose full production envelope is used below. Put $R=P^3Q$, $V=P^2Q$,
of types $(70,111)$ and $(53,84)$, and write
$F_R=ax+\alpha$, $F_V=bx+\beta$. Direct calculation gives

$$
c_0=\frac{410819791}{5077565},\quad
c_R=\frac{34348268351406243964986459488327485}{92992924274172212949676178524199},
\quad c_V=-\frac{196585412452431639552925439}{40432553845953101497907}.
$$

Let $\delta=c_R-c_V$ and $T(x)=(32x-4)/3$.
Then $0<a<1<b$, $a^2b<1$, $c_R>c_0$, and
$F_V^{-1}(c_R)>c_0$. For $x\geq c_0$ every production of R or V
is at most T of its ending cut, and one attains it. This is also
checked directly by coefficient comparison at $c_0$; the final Q
endpoint dominates earlier P endpoints since the P slope squared
times the Q slope exceeds one. The claim uses these word checks,
not just the two aggregate slopes.

Pure V fixes a negative point and pure R fixes the noninteger $c_R$.
Every ordinary source uses both. All its cuts exceed $c_R$ by the
same increasing-below-the-fixed-point argument as for P/Q. Its greatest
cut X follows V and begins an R-run; hence $M=T(X)$.

## Native floor

At X, incoming exponent three gives $X\equiv2\pmod3$. If
$N_R=2^{111}\alpha$, the outgoing R word requires

$$
3^{70}X+N_R\equiv2^{111}\pmod{2^{112}}.
$$

The least positive simultaneous representative is

$$
L=5480438818006206029326126183088123
\pmod{15576890575604482885591488987660288}.
$$

Thus the actual ordinary source satisfies $X\geq L$. This necessity
uses its exact native valuations; it is not a rational-cycle floor.

## Return and integral recovery

For $\ell\geq1$ define

$$
A_0=a^\ell,\quad p=3^{70\ell},\quad q=2^{111\ell},\quad K=p+q,
\quad\lambda=\frac{A_0b+1}{b(A_0+1)},\quad\rho=A_0b\lambda.
$$

Let $H(x)=\lambda x+(1-\lambda)c_V$. We have
$1/b<\lambda<1$ and $0<\rho<1$, the latter because $bA_0^2<1$.
Since R ends in V, write $W=R^\ell=ZV$. Replace WW by WVZ,
leaving V unchanged. Counts are unchanged. In coordinates $t=x-c_V$,
V is $bt$ and W is $A_0t+e$, where $e=(1-A_0)\delta$.
The translations of WWV and WVW are $b(A_0+1)e$ and
$(A_0b+1)e$. Their ratio is $\lambda$. Appending and cancelling
V proves $F_{WVZ}H=HF_{WW}$; also $F_VH=HF_V$.

Writing $N_V=2^{84}\beta$ gives explicitly

$$
H(x)=\frac{(3^{53}p+2^{84}q)x-N_Vq}{3^{53}(p+q)}.
$$

Thus at an ordinary cut the target denominator divides $3^{53}K$.
Same-type closure and $\gcd(D,K)=1$ make it integral. Positivity
and every intermediate native valuation follow from the bounds below
and the forward/backward denominator argument in L9711. The preserved
$E<2n$ excludes a terminal target.

## Every production and both attained peaks

Put

$$
B_\ell=c_V+\frac{b(1-A_0^2)\delta}{1-bA_0^2}.
$$

This decreases with $\ell$: the displayed function increases with
$A_0^2$, which decreases. Exact arithmetic gives $B_1<530<L$.
Also $B_\ell>F_V(c_R)$, so at the largest source cut
$H(X)>F_V^{-1}(X)>c_R$. At smaller cuts
$H(c_R)>F_V^{-1}(c_R)>c_0$. These bounds keep every macro used
in the production comparison above $c_0$.

In the extension WVW from H(X), W contracts toward $c_R$.
The inserted V ends at
$Z_\ell(X)=\rho X+(1-\rho)B_\ell$.
All R/V productions in this extension are at most
$T(\max\{H(X),Z_\ell(X)\})$. Its prefix WVZ has the same bound.
Every other pair starts at a cut at most X; monotonicity gives the
same bound even if its own H cut is below $c_R$. The neutral V
immediately preceding X attains $T(H(X))$ and the inserted V in
the first pair at X attains $T(Z_\ell(X))$. Consequently

$$
M'=\max\{\lambda M+(1-\lambda)T(c_V),
\rho M+(1-\rho)T(B_\ell)\}<M.
$$

The strict inequality uses $X\geq L>B_\ell$. The proof treats
all $\ell$ and all allowed run lengths. Finite checks through
$\ell=8$ in the evidence are checks of the identities and inequalities,
not a replacement for the monotone argument.

The rational fixture $R^4V^4$ has type $(492,780)$,
$\gcd(D,13)=13$ and $\gcd(D,K_1)=1$. Its source denominator is
prime to thirteen whereas $(37x+3)/26$ has denominator divisible by
thirteen. The new target is faithful and has smaller complete height.
Every Q is isolated, so L9711's nontrivial Q-run grouping is unavailable.
This fixture separates the two sufficient source languages.


[[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/extended_sources/evidence/_index|Executable evidence]] reconstructs the finite exact calculations used here.
