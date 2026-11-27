---
name: theory/g2_divergence/L11328_literal_joint_potential/_proof
desc: "Complete primitive normalization, two paid triangle norms and exact transport and level charges for one ordinary source."
tags: []
sources: []
created: 2026-10-29T04:22:11Z
updated: 2026-10-29T04:22:11Z
---

# theory/g2_divergence/L11328_literal_joint_potential/_proof

The target is [[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328, which states the joint budget]]. All proofs here are author-recorded.

## Original and local normalization

Let $n\geq1$ be one integer, and let $X_t=T^t(n)$ for the shortcut map
$T(x)=(3x+1)/2$ on odd integers and $x/2$ on even integers. Its entire affine
prefix is

$$2^tX_t=3^{s_t}n+C_t,\qquad C_t\geq0.$$

Fix $r=(A,B)$ with $A>0$, $\gcd(A,B)=1$ and $E=An+B\ne0$.
Set $\nu=v_2(E)$, $\eta=v_2(A)$, $\zeta=v_3(A)$ and
$H=A+|B|$. The quality $Q=2^\nu/H$ belongs to the original ray and
does not depend on the cut. Put

$$\Lambda_t(r)=(2^tA,3^{s_t}B-AC_t)=g_t\rho_t,
\qquad P_t=\|\rho_t\|_\infty,$$

where $g_t>0$ is the complete gcd. The leading component of $\rho_t$ is
positive. Only the prime 3 can divide the odd part of $g_t$: any other
prime dividing $A$ cannot divide $3^{s_t}B$ because $A,B$ are coprime.
If $s_t>0$, the prefix deposit $C_t$ is a unit modulo 3, by its recurrence
$C_{t+1}=3C_t+2^t$ at an odd step and constancy at an even step.
It follows that the ternary part is $3^{\min(s_t,\zeta)}$; when
$s_t=0$ there is no ternary part. The binary part follows from

$$3^{s_t}B-AC_t=3^{s_t}E-2^tAX_t.$$

If $\nu<t+\eta$ the right side has binary order $\nu$; otherwise
both terms are divisible by $2^{t+\eta}$, which is the full binary part
of the first component. Thus

$$g_t=2^{\min(t+\eta,\nu)}3^{\min(s_t,\zeta)}. \tag{1}$$

Writing $A=A_0 2^\eta3^\zeta$ gives the exact leading price

$$\rho_{t,1}=A_0 2^{\max(t+\eta-\nu,0)}
                      3^{\max(\zeta-s_t,0)}. \tag{2}$$

The constant component is still needed in $P_t$; (2) alone is not the price.
The map from original rays to local rays is invertible over the rationals,
so two distinct primitive original rays remain independent at every cut.

Ordinary integrality and positivity enter through

$$2^\nu\leq |E|\leq nA+|B|\leq nH,$$

and hence $Q\leq n$. This does not apply with the same conclusion to a
2-adic original or a family of changing integers. A source-zero row has no
finite $\nu$ and is excluded throughout.

## The two-row product

For two independent rays put $N_i=P_i/Q_i$ and $R=N_1N_2$. Since the
local representatives are nonzero integer vectors, $P_i\geq1$. Therefore

$$N_i\geq\frac1n,\qquad N_i\leq nR,\qquad
P_i\leq n^2R,\qquad Q_i\geq\frac1{nR}. \tag{3}$$

In particular, a fixed-source bound on $R$ supplies both price bounds and
both positive quality bounds at once. It need not preserve an arbitrary
quality threshold during a construction.

## Literal positive-conductor rows

Use the positive cycle $1,2$. At an original endpoint $N_i$, choose a donor
time $N_i-b_i\geq0$, with cycle value $Y_i$ and preceding odd count $r_i$.
Write $a_i=s_i-r_i$. When $a_i>0$ and $3^{a_i}Y_i-X_i>0$, the positive
center

$$\frac{3^{a_i}Y_i-X_i}{3^{a_i}}$$

has a literal shortcut clearing. At each remaining conductor $q>0$, stop
after the initial even steps so its numerator $p_i$ is odd. Let $k_i$ be
the number of actual clearing steps used. It satisfies

$$2^{k_i}p_i=3^{a_i}Y_i-X_i+3^qC_i^{\rm clr}.$$

Every numerator is a unit modulo 3. Put $F_i=(3^{s_i},C_i)$ and
$W_i=2^{N_i+k_i}p_i$. For two endpoints at the same $q$ with
$N_i<N_j$ and $s_i<s_j$, define the integral conductor row

$$P_{ij}^{\rm raw}=(W_jF_i-W_iF_j)/3^q=G_{ij}r_{ij}. \tag{4}$$

The divisibility follows from the clearing identity: modulo $3^q$,
$W_i\equiv-2^{N_i}X_i\equiv-C_i$, while $3^{s_i}$ is divisible by
$3^q$. The raw leading component is nonzero because its two terms have
different ternary orders. Here $G_{ij}$ is the signed complete gcd making
the leading coefficient of $r_{ij}$ positive. Zero evaluations at $n$ are
discarded even when the coefficient vector is nonzero.

## Both triangle norms are paid

For three such clearings $i<j<k$ at a common positive conductor, put
$a=r_{ij}$, $b=r_{ik}$, $c=r_{jk}$ and

$$\alpha=W_jG_{ik},\qquad \beta=W_kG_{ij},\qquad
\gamma=W_iG_{jk}.$$

Then cancellation in (4) gives

$$\alpha b-\beta a=\gamma c. \tag{5}$$

At one common cut $t$, (5) becomes
$\alpha g_b\rho_b-\beta g_a\rho_a=\gamma g_c\rho_c$.
Both complete gcds remain in the local bound:

$$P_c\leq U_c:=
\frac{|\alpha|g_bP_b+|\beta|g_aP_a}{|\gamma|g_c}. \tag{6}$$

The original $\ell^1$ triangle inequality gives
$|\gamma|H_c\leq |\alpha|H_b+|\beta|H_a$, hence

$$Q_c\geq L_c:=
\frac{|\gamma|2^{\nu_c}}{|\alpha|H_b+|\beta|H_a}>0. \tag{7}$$

The exact evaluated precision $\nu_c$ is essential in (7); it cannot be
replaced by a coefficient count or by the maximum input quality. Thus
$N_c\leq U_c/L_c$. If $a,b$ are independent, $c$ is independent of each
of them, because all three coefficients in (5) are nonzero. Replacing the
input with larger $N$ gives

$$\frac{R_{\rm new}}{R_{\rm old}}
  \leq\frac{U_c/L_c}{\max(N_a,N_b)}. \tag{8}$$

Only actual literal triangle outputs are allowed in this deduction.
Equation (5) does not authorize an arbitrary signed kernel vector.

## Transport and conductor charges

Since both original qualities remain fixed, transport from $t$ to $u$ costs

$$\frac{R_u}{R_t}=
\frac{P_u(r_1)P_u(r_2)}{P_t(r_1)P_t(r_2)}. \tag{9}$$

For a fixed donor and endpoint the next conductor satisfies

$$W_i(q-1)=W_i(q)+2^{N_i+k_i(q)}3^{q-1}.$$

Consequently the raw row, with only its forced conductor removed, obeys

$$P_{ij}^{\rm raw}(q-1)=3P_{ij}^{\rm raw}(q)
 +2^{N_j+k_j(q)}F_i-2^{N_i+k_i(q)}F_j. \tag{10}$$

For $q>1$, the new positive-conductor row is normalized by its own complete
gcd. If it is nonzero at $n$ and independent of the retained other ray,
the exact joint charge for replacing one ray is

$$\frac{R_{\rm new}}{R_{\rm old}}=
\frac{P_{\rm new}}{P_{\rm old}}
 2^{\nu_{\rm old}-\nu_{\rm new}}
 \frac{H_{\rm new}}{H_{\rm old}}. \tag{11}$$

This is an identity, so it permits temporary increases. A same-original-ray
alias at another conductor or another endpoint costs nothing at the common
cut; changing to a different original ray must pay (8) or (11), or its
separate acquisition price. Existence of an available cheap pair does not
prove reachability from a given carried pair by these moves.

## Controls and limits

All normalization and charging identities have a native-five version, with
5 in place of 3 and positive donor cycle $1,3,8,4,2$. The signed-three
identities also hold, but the inequality $Q\leq n$ uses $n>0$ (a bound
with $|n|$ is different). The evidence retains these cycles and removes
source-zero forms. No three-specific forcing input occurs in this proof.
Nothing here bounds the accumulated charges at cofinal full-depth cuts.
