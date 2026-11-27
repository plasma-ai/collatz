---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/shadows_and_descent
desc: |
  Exact real and finite shadow consumers, Gaussian correction failures,
  and cubic trace descent retain the arithmetic supplier gap.
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/shadows_and_descent

These are author-recorded arguments and finite tests, with
[replay code](evidence/_index.md). They concern literal coefficient
sources. No price-preserving identification with L3002's nonlinear
bank-polynomial lattice is asserted. Their root problems are
analogous, but such an identification remains unproved.

## Real shadow with its height hypothesis

Let $q=2/3$ and $\Phi=\sum c_nZ^n$ with nonnegative integer
coefficients satisfying $c_n\le C2^{\gamma n}$, where
$0\le\gamma<\log_2(3/2)$. Put
$r=2^\gamma q<1$ and $\eta_N=Cr^N/(1-r)$.
For nonzero $B\in\mathbb Z[Z]$, $\deg B\le D$, set
$A=[B\Phi]_{\le D}$ and assume
$\operatorname{ord}(B\Phi-A)\ge N>D$.
Suppose one positive ordinary integer $Y$ satisfies
$q^k\Phi_2(q)=-Y$, with $k\ge0$. Then

$$
u=3^{D+k}B(q),\quad v=2^k3^DA(q),\quad J=uY+v
$$

are integers, and, writing $E=B\Phi-A$,

$$
J=-2^k3^DE_2(q),\quad v_2(J)\ge N+k,\qquad
J=3^D\bigl((3^kY+2^k\Phi_{\mathbb R}(q))B(q)-2^kE_{\mathbb R}(q)\bigr).
$$

For each coefficient index $i$,

$$
q^i\sum_{m\ge N-i}c_mq^m
\le C2^{-\gamma i}\frac{r^N}{1-r}\le\eta_N.
$$

Thus $|E_{\mathbb R}(q)|\le\|B\|_1\eta_N$. In particular

$$
3^D\|B\|_1\left[3^kY+2^k(\Phi_{\mathbb R}(q)+\eta_N)\right]
<2^{N+k}
$$

forces $J=0$, and then

$$
|B(q)|\le \frac{2^k\|B\|_1\eta_N}{3^kY}.
$$

This is a shortness implication with all coefficient-height factors
present. It does not assert that every contact multiplier is short.
If $B(q)\ne0$, integrality also gives $|B(q)|\ge3^{-D}$; a
contradiction requires the displayed upper bound to be smaller.
Omitting $\|B\|_1$ from that comparison is invalid.
A small evaluation alone neither locates a polynomial root nor
proves a common factor. The nonzero evaluation or coprimality
condition cannot be discarded.
[[theory/g1_tower/L3313_exceptional_contact_exclusion/_index|L3313 supplies a different exceptional-contact conclusion]]
with its own cofactor height and coprimality hypotheses.

The exact greedy digit-source tests have the following domain.
Their coefficients lie in $\{0,1\}$, and the shifted dyadic bank
is the indicated positive integer.

| $D,N,k,Y$ | Returned rows | Exact roots | Nonroots | Roots forced by the displayed conservative bound |
| --- | --- | --- | --- | --- |
| $24,44,0,5$ | $6$ | $5$ | $1$ | $0$ |
| $40,74,0,5$ | $8$ | $7$ | $1$ | $2$ |
| $40,74,2,20$ | $8$ | $6$ | $2$ | $0$ |
| $48,88,3,56$ | $10$ | $4$ | $6$ | $0$ |

These check normalization and the implication, not an asymptotic
nonroot supplier.

## Finite shadow removes the radius split

For any nonnegative source, whether or not its real series
converges, define

$$
F_t=\sum_{n\le t}c_nq^n,\quad
\Delta_D(B)=\sum_{i=0}^Db_iq^i(F_D-F_{D-i}),\quad
H=3^kY+2^kF_D.
$$

Truncating the convolution gives
$A(q)=\sum_i b_iq^iF_{D-i}$, hence

$$
J=3^D\bigl(HB(q)-2^k\Delta_D(B)\bigr).
$$

With
$T_D(B)=\sum_i|b_i|q^i(F_D-F_{D-i})$ and
$\|B\|_q=\sum_i|b_i|q^i$, this implies

$$
|\Delta_D(B)|\le T_D(B),\qquad |J|\le3^D\|B\|_q H.
$$

If the actual dyadic precision is $W$, the two inequalities

$$
3^D\|B\|_qH<2^W,\qquad |B(q)|H>2^kT_D(B)
$$

make $J$ both nonzero and smaller than its divisor, a contradiction.
The finite identity is checked on 80 explicit coefficient choices.
No convergence or H1 premise is needed for the identity.

For $B(0)=1$ and $\sum_{i\ge1}|b_i|q^i<1$, both $B(q)>0$ and
$A(q)\ge(1-\sum_{i\ge1}|b_i|q^i)F_D>0$ when $F_D>0$.
This recovers the positive-head criterion. The unresolved input
is still a legal integral head with adequate contact and height.
The finite identity repairs the analytic radius obstruction,
without supplying that arithmetic input.

## Sign and multiplier controls

The claim that a $3x-1$ cycle must have source radius below $2/3$
is false. The actual cycle $(5,7,10)$ has $d=2,g=1$ and
$\Phi(Z)=1/(1-2Z^2)$, of radius $1/\sqrt2>2/3$.
At $q$, $\Phi(q)=9$ and $q^2\Phi(q)=4$.
Its minus-sign bank factor is $3^2\cdot4-2^2\cdot9=0$.
The sign separation, not convergence alone, is decisive.

A positive plus-sign periodic bank has period multiplier
$\Gamma=(3/2)^P2^{-G}<1$, because its affine increment is positive.
Its source radius is therefore $2^{-G/P}<2/3$; a universal bound
by $1/2$ is not needed or asserted.
For seed seven specifically,

$$
\Phi(Z)=1+6Z+56Z^2+\frac{64Z^3}{1-2Z},\qquad
q^3\Phi_2(q)=-8.
$$

Its radius is $1/2$, so this rational expression at $q$ is the
dyadic value, not a convergent real sum. The bank is $Y=8$, or
$M=1$ after the initial depth three. The evidence also retains
$4(1-8(2/5)^2)+7(2/5)^2=0$ for the multiplier-five control.
No cyclic root is dropped.

## Gaussian contact fails on the whole perturbed sources

For the exact quadratic source with
$p_i=i(i+1)/2+6i$, use $r=\lfloor5j/8\rfloor$ and

$$
B_0=\sum_{\ell=0}^r(-2)^\ell Z^{\ell(j+6)}
              {r\brack\ell}_Z,\quad
D=p_{j-1}+r(r+1)/2,\quad N=p_j+r(j+6).
$$

[[theory/g1_tower/L3317_growing_gaussian_cancellation/_index|L3317 proves the Gaussian contact and weighted norm bounds]]
for exact quadratic clocks. Including the initial shift six
gives exact order $N+j+r+6$.
Apply the same multiplier to the full Thue source with
$p_i-p_{i-1}=i+6+\tau(i)$ and coefficients $2^i$.
Its weighted tail still tends to zero, so its sign is good.
The contact identity is what fails.

For the full h=3 source use
$p_0=1$, $p_i-p_{i-1}=1+\lceil i/3\rceil$ and coefficients
$2^i$. Its initial $Z$ is already included. The tested
class-zero multiplier has parameters $a=3,b=3,t=8$ in L3317,
but is applied to the entire source, with its original bank $Y=2M$.

| Source, $j$ | $D$ | Intended contact | Actual contact | Full order $W$ | Graph saving after actual odd content |
| --- | --- | --- | --- | --- | --- |
| Quadratic, $24$ | $534$ | $894$ | $894$ | $939$ | $>97$ bits |
| Thue, $24$ | $546$ | $906$ | $547$ | $578$ | $<-297$ bits |
| h=3, $24$ | $1258$ | $2098$ | $1259$ | $1331$ | About $-660.92$ bits |
| Quadratic, $60$ | $2827$ | $4632$ | $4632$ | $4735$ | About $287.76$ bits |
| Thue, $60$ | $2857$ | $4662$ | $2858$ | $2924$ | About $-1607.77$ bits |
| h=3, $60$ | $7597$ | $12442$ | $7598$ | $7776$ | About $-4266.91$ bits |

The graph price here uses the full absolute coefficient evaluation,
not a claimed minimum over evaluated images.
At all four tested cuts $j=24,36,48,60$, multiplicative
corrections $B=B_0H$ of degrees $e=j,3j$ cannot restore $N$:
the equations
$\sum_{\ell=0}^e H_\ell[B_0\Phi]_{n-\ell}=0$ for
$D+e<n<N$ have full column rank modulo 1000003.
For h=3 this remains true at the additional degrees
$140,225,327,437$ respectively.

Additive corrections $B=B_0+H$, $\deg H\le e$, keeping numerator
degree $D$, fail separately. Their coefficient matrix has modular
rank $e+1$ and the augmented matrix rank $e+2$. Since the
augmented matrix has exactly $e+2$ columns, these nonzero minors
prove inconsistency over the rationals. No height assumption
on $H$ is used.

These are finite refutations of two repair spaces. Larger spaces,
different cuts and evaluated contacts remain possible. The failure
is not a lack of sign control or a theorem against the complete
literal contact lattice.

## Cubic trace descent and its raw price

Let
$\theta(Q)=\sum_{i\ge0}2^iQ^{i(i+1)/2+4i}$, $Q^3=Z$ and
$\omega^3=1$. The entire h=3 source satisfies

$$
\Phi(Q^3)=\frac{Q^3}{3}
  \sum_{\ell=0}^2(1+\omega^\ell Q)\theta(\omega^\ell Q).
$$

For $i\bmod3=0,1,2$, the theta exponent is respectively $0,2,2$
modulo three. The trace therefore retains exactly one of the
two summands for each $i$, at exponent $3p_i$. This is a
termwise proof; the evidence also compares coefficients through
$Z^{10000}$.

Use L3317 with $a=1,b=4,t=2$ to obtain $B_Q,A_Q$ of degree
at most $D_Q$ and contact $N_Q$, where

$$
D_Q=(j-1)j/2+4(j-1)+r(r+1)/2,\qquad
N_Q=j(j+1)/2+4j+r(j+4).
$$

Write $B_Q=b_0(Z)+Qb_1(Z)+Q^2b_2(Z)$. Its norm and adjugate are

$$
B_Z=b_0^3+Zb_1^3+Z^2b_2^3-3Zb_0b_1b_2,
$$

$$
c_0=b_0^2-Zb_1b_2,\quad
c_1=Zb_2^2-b_0b_1,\quad
c_2=b_1^2-b_0b_2,\qquad
B_Q(c_0+Qc_1+Q^2c_2)=B_Z(Q^3).
$$

If $(1+Q)A_Q=a_0(Z)+Qa_1(Z)+Q^2a_2(Z)$, the integral
descended numerator is
$A_Z=Z[a_0c_0+Z(a_1c_2+a_2c_1)]$.
No rationality of an individual conjugate is inferred from the trace.

For $j\ge24$ and $11\le r<j$, L3317's first residual group is

$$
(-1)^r2^{j+r}Q^{N_Q}\prod_{v=1}^r(1-Q^v).
$$

The next group begins at $N_Q+j+5$, and the nonconstant
adjugate terms begin at degree at least $j+4$.
The coefficients through degree eleven of
$(1+Q)\prod_{v=1}^r(1-Q^v)$ are

$$
1,\ 0,\ -2,\ -1,\ 0,\ 1,\ 1,\ 1,\ 1,\ 0,\ 0,\ 0.
$$

Multiplying the eleven finite factors proves this list. The trace
then gives the exact first exponent $n$ and dyadic order $W$:

| $N_Q\bmod3$ | $n$ | $W$ |
| --- | --- | --- |
| $0$ | $N_Q/3+1$ | $n+j+r$ |
| $1$ | $(N_Q+5)/3$ | $n+j+r+3$ |
| $2$ | $(N_Q+10)/3$ | $n+j+r$ |

In the middle case the normalized residual begins
$-2+Z+Z^2+0Z^3+O(Z^4)$, whose displayed value at $q$ is
$-8/9$, of exact order three; the remaining integral tail has
order at least four. In the other cases the leading coefficient
is odd. Later groups and adjugate terms start beyond these tests.

For $r/j\to5/8$, $W/j^2\to3/8$ and
$\deg B_Z=r(j+4)$. Also $B_Z(q)\to1$: L3317's Gaussian norm
bound on $|Q|=q^{1/3}$ bounds each conjugate's nonconstant
part by a geometric sum with ratio
$2|Q|^{j+4}/(1-|Q|)$, tending to zero.
With $D=\max(\deg A_Z,\deg B_Z)$, the raw graph price satisfies
$P\ge3^D|B_Z(q)|$. Consequently

$$
\limsup\frac{W-\log_2P}{j^2}
\le\frac{3-5\log_2 3}{8}<-0.61.
$$

This rules out payment by this raw norm-descended graph in this
regime. A quadratic polynomial or evaluated gcd dividend is not
excluded; it would need proof.
The finite tests divide the entire polynomial gcd and compute
the complete evaluated gcd. At $j=24,25,36,48,60$ the polynomial
gcd degree is zero, and the resulting graph margins are
approximately $-379.96,-381.74,-810.97,-1479.83,-2287.60$.
Contact is below $D$ in these examples, so these are evaluated
approximants, not members of a claimed high-contact lattice.

The raw descent tradeoff and the two finite correction failures
motivate changing the full auxiliary space or its evaluated
combination. They do not exclude another invariant construction.
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335 already excludes the h=3 tape by a different mixed-grid argument]]
at author standing. Excluding that tape does not prove this
multiplier supplier, L3002, or the arbitrary-H1 transfer.
