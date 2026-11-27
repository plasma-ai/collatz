---
name: research/spine_potential/source_certificate_interfaces/maps
title: Explicit maps, content and height costs
desc: Derivations for original-prefix pullback, rational carry lifts, polynomial and nonlinear evaluation, and the distinct signed-packet charge, with exact root controls.
tags: []
sources: []
created: 2026-10-26T22:33:46Z
updated: 2026-10-31T22:10:48Z
---

# Explicit maps, content and height costs

These author-recorded derivations support the
[[research/spine_potential/source_certificate_interfaces/_index|eight-construction comparison]].
They compare certificates, without proving any of the cofinal lower suppliers.
The finite identities below are self-contained. Conditional structural inputs
and external dependencies are identified at their point of use.

## Original source, full content and fixed changes of chart

Fix $x_0=n\ge1$, $Y=n+1$, $z_t=x_t+1$. The literal branches are
$z\mapsto3z/2$ when $x$ is odd and $z\mapsto(z+1)/2$ when $x$ is even.
Write

$$
2^t z_t=3^{O_t}Y+E_t,\qquad P_t=3^{O_t}/2^t,\quad R_t=E_t/2^t.
$$

For a nonzero integral pair $F=(A,B)$ let $g=\gcd(A,B)>0$ and
$F^*=F/g$. Only $F(Y)\ne0$ is eligible. Then

$$
G_1(F^*)=
\frac{2^{v_2(F(Y))}\operatorname{odd}(g)}{|A|+|B|}.
\tag{1}
$$

Indeed $v_2(F^*(Y))=v_2(F(Y))-v_2(g)$ and its height is
$(|A|+|B|)/g$. This is full **pair** content. Polynomial coefficient
content and the gcd of the single integer value are different quantities.
The elementary bound $2^{v_2(F^*(Y))}\le|F^*(Y)|\le Y\|F^*\|_1$
gives $G_1\le Y$.

For a fixed original chart $M=(\alpha Y+\beta)/\delta$, $\delta>0$,
the affine polynomial $aM+b$ maps to
$(\alpha a,\beta a+\delta b)$, with evaluation $\delta(aM+b)$ and
height at most
$C_0(|a|+|b|)$, $C_0=\max(|\alpha|+|\beta|,\delta)$.
Full content division therefore gives gain at least
$2^{v_2(\delta)}2^{v_2(aM+b)}/(C_0(|a|+|b|))$.
For the original odd bank $Y=2^{d_0}M$ this factor is one. For
$M=n=Y-1$ it is at least $1/2$. These are fixed chart costs;
a moving tail source requires the prefix calculation below instead.

## Moving local form to the original source

Take a primitive local pair $(u,v)$, $L=uz_t+v\ne0$. Substitution gives

$$
F=(3^{O_t}u,E_tu+2^tv),\qquad F(Y)=2^tL.
$$

For a prime different from two and three, a common divisor of both
coefficients would divide both $u$ and $v$. At two the first coefficient
is an odd multiple of $u$, so the common valuation is
$b=\min(t,v_2(u))$. If $3\mid u$, then $v$ and $L$ are units at three.
Otherwise the first coefficient has valuation $O_t$, while
$E_tu+2^tv=2^tL-3^{O_t}uY$ gives the capped valuation
$c=\min(O_t,v_3(L))$. Consequently

$$
g=2^b3^c,\quad
\nu_Y(F^*)=t+v_2(L)-b,\quad
\|F^*\|_1=\frac{2^t(P_t|u|+|R_tu+v|)}{2^b3^c},
$$

$$
G_1(F^*)=
\frac{3^{\min(O_t,v_3(L))}2^{v_2(L)}}{P_t|u|+|R_tu+v|}.
\tag{2}
$$

This checks the full map in
[[theory/g2_divergence/L4311_primitive_prefix_pullback/_index|L4311]].
The multiplier-prime factor depends on $L$, not just the two coefficients
before evaluation or the endpoint $z_t$. If $L=0$, primitivity forces
$(u,v)=\pm(1,-z_t)$ and the image is $\pm3^{O_t}(1,-Y)$: it is still
a root. Nonprimitive local data must first lose their entire local gcd.

The retained ordinary seed $703$ has $Y=704$, $t=8$, $z_t=6015$,
$3^{O_t}=2187$, $E_t=192$. The local pair $(-4,3)$ has value $-24057$
and local gain $1/7$. Its original pair is $(-8748,0)$, with full gcd
$8748=4\cdot3^7$, and its primitive gain is $64$. Thus an unweighted
local norm cannot replace the denominator in (2).

## Evaluated pair to a complete carry bank

Let $t_j=j+e_j$ be the zero-indexed odd times, put $e_{-1}=0$,
$c_j=2^{e_j}-2^{e_{j-1}}$, $f(q)=\sum c_jq^j$, and $\theta=2/3$.
For $0\le m<N$ define the **entire rational kernel**

$$
K_{m,N,\mathbb Q}=\{P\in\mathbb Q[q]:\deg P\le m,
 [Pf]_j=0\ (m<j<N)\},\quad B_P=[Pf]_{\le m},
$$

$$
\pi_m(P)=3^m(P(\theta),B_P(\theta)),\quad
D_m(P)=\sum_{i=0}^m|p_i|2^i3^{m-i}.
$$

Use its real extension and full lattice $K_{m,N,\mathbb Q}\cap\mathbb Z[q]$.
For $z$ in the image, $h(z)=\min_{\pi_m(P)=z}D_m(P)$ is attained.
At rational $z$ an optimal lift is rational: this is an attained rational
linear program. Clearing it by an integer $k$ gives an integral row with
image $kz$; if $z$ is primitive its full image gcd is exactly $k$.
Thus $D_m(kP)/k=h(z)$, as in
[[theory/g1_tower/L3184_primitive_quotient_width/_index|L3184]].
The rational-lattice convention is essential to this clearing assertion.

There is also a completely explicit, possibly nonoptimal section. Choose
two integral kernel rows $P_1,P_2$ with independent images
$v_i=(a_i,b_i)$, costs $d_i$, and determinant
$\Delta=a_1b_2-a_2b_1\ne0$. For $z=(a,b)$ set

$$
S(z)=\frac{(b_2a-a_2b)P_1+(-b_1a+a_1b)P_2}{\Delta}.
\tag{3}
$$

It satisfies every original kernel equation and $\pi_m(S(z))=z$.
Multiplying by $|\Delta|$ gives an integral row with full gcd
$|\Delta|$ for primitive $z$. Its normalized cost is exactly $D_m(S(z))$,
and

$$
h(z)\le C\|z\|_1,\quad
C=\frac{\max(|b_2|d_1+|b_1|d_2,\ |a_2|d_1+|a_1|d_2)}{|\Delta|}.
\tag{4}
$$

The optimal constant for this norm comparison is
$C_{m,N}=\max(h(1,0),h(0,1))$ by the triangle inequality and testing
the coordinate units. Rank one admits only its image line; rank zero
admits no nonzero certificate. In particular an H2 source has not been
given the H1 rank-return theorem merely by applying (3).

With prefix budget $H$ and $\nu=\nu_Y(z)$, (4) gives

$$
G_C^H(z)\ge\frac{G_1(z)}{C_{m,N}2^{\max(\nu-H,0)}}.
\tag{5}
$$

For the full H2-to-carry composition insert the primitive pair from (2),
with $\nu=t+v_2(L)-\min(t,v_2(u))$. This accounts for the original
prefix, evaluation-dependent gcd, complete kernel, and capped precision.
The remaining requirement is an admissible cofinal bank selection for which
the right side of (5) grows without bound. An estimate for
$h(z)/\|z\|_1$ only on the selected directions would suffice and can be
weaker than a bound for $C_{m,N}$. Neither estimate is supplied here.

In the other direction the coefficients of $f$ are nonnegative. The
column of the first image coordinate at $p_i$ is
$w_i=2^i3^{m-i}$; the column of the second is
$w_i f_{\le m-i}(\theta)$. Hence

$$
\|\pi_m(P)\|_1\le(1+f_{\le m}(\theta))D_m(P),\quad
G_1(z)\ge\frac{G_C^H(z)}{1+f_{\le m}(\theta)}.
\tag{6}
$$

The retained
[[theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/verify/carry_width_reading|carry reading]]
gives, on distinct prefixes of this one integer,
$Y+f_{\le m}(\theta)\le H_n$ with
$H_n=2n\exp(K/3)$, $K=8/(1-2^{-1/40})$, conditional on its L6000 input.
Thus (6) has a source-dependent constant cost on a divergent integer
orbit. This reuses that reading; it is not a new audit of its upper bound.
It proves no membership in either prescribed H2 return family.

Successive carry banks have an additional cost. The half-shift
$(P,B)\mapsto q(P,B)/2$ preserves image and $D$ while sending
$(m,N)$ to $(m+1,N+1)$. An extra cancellation equation with discrepancy
$\delta$ can be corrected by $u$ with $\pi(u)=0$, $\delta(u)=1$.
If its least cost is $R$ and the discrepancy operator has norm $W$, then
$h_{\rm new}(z)\le(1+WR)h_{\rm old}(z)$, by subtracting
$\delta(qP/2)u$ from the shifted lift. The rank hypotheses and the
absence of an accumulated bound are exactly those of
[[theory/g1_tower/L3189_charged_quotient_transport/_index|L3189]].
Circuits describe the full optimization domain by
[[theory/g1_tower/L3197_weighted_kernel_circuits/_index|L3197]], but do
not estimate these factors. The dyadic rounding in
[[theory/g1_tower/L3192_integer_gain_saturation/_index|L3192]] approaches
the same bank's width, with its root-direction cost still present.

## Polynomial values, jets and sampled products

For $F(X)=\sum_{i=0}^h f_iX^i$, $h\ge1$, at one fixed positive
original bank $M$, use the integer Horner pair

$$
a=\sum_{i=1}^h f_iM^{i-1},\qquad b=f_0.
$$

Its value is $F(M)$ and
$|a|+|b|\le\max(1,M)^{h-1}\|F\|_1$. Full image content $g_E$ gives

$$
G_M((a,b)/g_E)\ge
\frac{2^{v_2(F(M))}}{\max(1,M)^{h-1}\|F\|_1}.
\tag{7}
$$

Here $G_M$ uses $M$ as evaluation parameter; the fixed chart above
returns it to $Y$. If $F$ already lost polynomial content $c$, use
$v_2(F(M)/c)=v_2(F(M))-v_2(c)$ and norm $\|F\|_1/c$.
Any further pair content is included by (1), never charged twice.
Thus unbounded valuation-minus-log-height **per degree** gives unbounded
affine gain. Without that degree payment, a growing-degree assertion
does not follow from (7).

For a nonzero $k$th Hasse derivative at $M$, apply (7) to $F^{[k]}$:
its degree is at most $h-k$, norm at most $\binom hk\|F\|_1$, and
precision is the available precision of that jet, not of $F$ itself.
Constants use their direct height bound. Squarefreeness or a squarefree
family gcd supplies a nonzero value or first derivative at a root only
when the stated family and common margins are retained. It does not
prove that a chosen derivative belongs to the original coefficient bank.

For the projected-minor family the exact value character instead supplies
nonvanishing directly. Let $E=\min_i v_2(P_i(M))<\infty$,
$\Gamma=\sum\mathbb ZP_i$, choose $P_0$ attaining $E$, and put
$e_i=P_i(M)/2^E\bmod2$. Its kernel is

$$
K=2\mathbb ZP_0+\sum_i\mathbb Z(P_i-e_iP_0),
\qquad \{F:v_2(F(M))=E\}=P_0+K.
$$

Rounding the coordinates of $P_0$ in a basis $B_i$ of $K$ gives
$F\in P_0+K$ with $\|F\|_1\le R=\frac12\sum_i\|B_i\|_1$.
Then (7) pays at most $(h-1)\log_2M$ in addition to that exact norm.
With full coefficient rank, rounding around the constant coordinate
vector $\lceil R\rceil(1,\ldots,1)$ gives a nonnegative member of norm
at most $(h+2)(R+1)$. These are the explicit constructions in
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/projected_cosets|the projected-coset argument]].
No rank or index estimate bounds $R$ by the desired rate.

One converse has a precise different destination. Under
[[theory/g1_tower/L3431_sampled_primitive_cosets/_index|L3431's sampled product hypotheses]],
the odd-saturated product module has Taylor ideals
$2^{(r-k)\tau_{r-k-1}}\mathbb Z_2(X-\rho)^k$ for $k<r$, with
leading ideal $\mathbb Z_2$. If an affine $P$ has
$v_2(P(\rho))\ge\tau_{r-1}$, the $k$th Taylor coefficient of $P^r$
has valuation at least $(r-k)\tau_{r-1}$, so $P^r$ belongs to that
module. Some odd multiple belongs to the actual integer product lattice.
Its full primitive normalization has per-degree margin at least
$\tau_{r-1}-\log_2\|P\|_1$. If actual valuation $\nu$ is larger,
the actual per-degree margin is at least $\nu-\log_2\|P\|_1$.
Unbounded affine surplus permits selection with $\nu\ge\tau_{r-1}$
and $r\to\infty$, so it supplies membership and an actual-value margin.
To use only the family's common guaranteed precision
$V_r=r\tau_{r-1}$, one still needs
$\tau_{r-1}-\log_2\|P\|_1$ unbounded at those same indices; an
uncontrolled gap between $\nu$ and $\tau_{r-1}$ cannot be discarded.
This map preserves a nonzero value at $M$ and residue escape. It says
nothing about membership in the separately
projected minors, the released three-order Padé image, or an older
unpadded Hankel family.

For the released-order calibration, the map is simply
$(a,b)\mapsto a+243bX$. The condition $3\nmid a$ excludes every
integer root; raw norm is $|a|+243|b|$. Full gcd division can only
improve its guaranteed gain by its odd part. The exact minimizer of
[[theory/g1_tower/L3440_rank_two_character_minimum/_index|L3440]]
does not provide a bound for this minimum on moving images.

## Nonlinear evaluation and the missing linear lift

For the quadratic section set
$\mathcal P=A f+(3q-2)C f^2$, with the degree bounds and exact window
or coefficientwise congruences specified in
[[theory/g1_tower/L3485_weighted_window_saturation/_index|L3485]].
At $q=2/3$ the quadratic factor vanishes, giving
$a=3^L A(2/3)$, $b=3^L B(2/3)$ and integer value $-aY-b$.
If the residual has certified precision $T$, the pair has guaranteed
gain $Q_T=2^T\operatorname{odd}(\gcd(a,b))/(|a|+|b|)$, at most its
actual $G_1$. Positive-cone or integer-root-free selection supplies
nonvanishing; a zero evaluated pair supplies nothing.

The exact image update of
[[theory/g1_tower/L3483_evaluation_fiber_quotient/_index|L3483]] keeps
the full coefficient kernel $K$, evaluation map $E$, and shared fiber
$F=\ker E$. For image-basis lifts $k_i$ and simultaneous residual
map $\ell$, an image $\sum a_iE(k_i)$ survives exactly when
$\sum a_i\ell(k_i)\in\ell(F)$. Its least scalar is the order of
this class in $\mathbb Z^s/\ell(F)$, if torsion. Transport by $k$
changes the guaranteed gain by $2^{\Delta T-v_2(k)}$; it leaves the
fully primitive direction unchanged. Odd lifts cancel from this pair
statistic, but can be expensive in a coefficient norm.

The equality
$\Gamma_T^{\rm odd}=2^s\Lambda_{T-s}(Y)$ in L3485 yields the exact
cone optimum $B_{T-s}(Y)$. Its finite-jet saturation requires the stated
full row rank and Smith bound $\kappa\le J+1$. These hypotheses are
not supplied for arbitrary H1. Even when effective precision grows,
$B_v(Y)\le Y$ and $B_v(Y)\to Y$ at a fixed positive integer.

Deleting the quadratic term does **not** in general give a row of
$K_{L,N}$. At ordinary seed $3$, use
$f=(7q^2-6q^3)/(1-2q)$, $L=3$, $N=5$, $A=49$, $C=8$.
The coefficient of $q^4$ in $Af$ is $784$, whereas that in
$(3q-2)Cf^2$ is $-784$. The nonlinear row meets the cancellation
constraint, with $B=343q^2+392q^3$, but $A$ alone fails it.
The evaluated pair is $(1323,7252)=49(27,148)$; its primitive value
at $Y=4$ is $256$. A separate valid rational carry lift is

$$
P=1-\frac{16}{7}q^2+\frac{24}{7}q^3,
\qquad \pi_3(P)=(27,148),\qquad D_3(P)=573/7.
$$

This is a finite counterexample to dropping the quadratic term, not to
existence of a lift. Formula (3) constructs lifts at rank two; (5) is
the still-required quantitative bound after selecting the bank.

General nonlinear auxiliaries also admit a charged affine map. In the
notation of
[[theory/g1_tower/L3480_nonlinear_orbit_certificate/_index|L3480]],
$a_k=3^L A_k(2/3)$, $b=3^L B(2/3)$ and
$C_Y=\sum_{k=1}^D a_k(-Y)^k-b$. Put
$a=\sum_{k=1}^D(-1)^ka_kY^{k-1}$ and $b'=-b$.
This pair evaluates to $C_Y$. If $H$ bounds the auxiliary coefficient
heights and $F_L=f_{\le L}(2/3)$, positivity of the coefficients of
$f$ gives

$$
|a|+|b'|\le3^{L+1}H
\left(\sum_{k=1}^D Y^{k-1}+\sum_{k=1}^D F_L^k\right)
<6\,3^L H(Y+F_L)^D.
\tag{8}
$$

For the last inequality use $Y\ge2$,
$Y^{k-1}+F_L^k\le(Y+F_L)^k$, and sum the geometric bound.
The original lower precision is
$T=M+1+\sigma_D(M-L)$. If the complete coefficient vector
$(a_1,\ldots,a_D,b)$ has gcd $g_0$, it divides this pair, so (8)
gives affine gain at least $2^T\operatorname{odd}(g_0)$ divided by
the right side of (8), provided $C_Y\ne0$. Every dependence on
$D,L,Y,F_L$ remains charged. The fixed-degree short-nonzero supplier
of L3480 passes through this bound; no arbitrary growing-degree
height assertion is inferred.

## The two H2 image families and three different costs

In a balanced return bank, initial coefficient relations satisfy
$\sum c_i=\sum c_i z_{\tau_i}=0$. Their full initial polynomial is
$\lambda(c)(Z-Y)$. A genuine relation has $\lambda(c)\ne0$;
formal identities have $\lambda(c)=0$. At a singleton split,
[[theory/g2_divergence/L4308_singleton_relation_coset/_index|L4308]]
gives the complete coset

$$
F_y=a(1,-Y)+\epsilon yW,\qquad y\in r+q\mathbb Z,
\quad W(Y)=2^{N+k}(2z_s-1).
$$

Thus $F_y(Y)\ne0$ precisely when $y\ne0$. On the supplied combs
$a$ is odd and the first coordinate of $W$ is even, so the full
content is odd; primitive precision is $N+k+v_2(y)$. The numerical
gcd still controls the full primitive height. Moving fronts are required
by the fixed-front stabilization result; merely taking $v_2(y)$ large
does not supply a growing ratio. Equation (2) applies to any local
description of such a nonzero image without changing its source.

For adaptive completion let $\gamma,\mu$ denote the full coefficients,
$T_0$ their latest original start, and $N_j$ their aligned shifted value.
The selected sparse circuits of
[[theory/g2_divergence/L4364_arbitrary_return_source_selector/_index|L4364]]
have

$$
A_j=3^{\Omega'_j}A_0,\quad
B_j=-YA_j+2^{T_0+j}N_j,\quad
v_2(A_0)=v_2(\gamma_{T_0})<T_0+j.
$$

At an odd $N_j$, the pair gcd therefore has dyadic valuation
$v_2(\gamma_{T_0})$, giving primitive precision
$T_0+j-v_2(\gamma_{T_0})$. Sparse source survival uses finite deposits
at the source's retained conditional standing; cofinal odd firing uses
[[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|the parity aperiodicity that L13250 states for divergent orbits]].
Neither gives a waiting-time or
height bound. Original starts are pd; shifted ends need not be.
The full raw/adaptive comparison is
$F_{{\rm ad},j}=3^{\Omega'_j-\Omega_j}F_{{\rm al},j}+2^{T_0+j}K_j$,
with every $K_j$ retained as in
[[theory/g2_divergence/L4363_aligned_residue_correction/_index|L4363]].
Vanishing of one correction does not imply vanishing of later ones.
L4363 and L4364 are stale through [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]].

For either finite image map $\phi:K\to\mathbb Z^2$, rank two implies
that a multiple of every primitive direction $z$ occurs. If $k_0$ is
the least positive scalar and $\phi(c_0)=k_0z$, all lifts are
$kc_0+\ker\phi$, $k\ne0$. The optimization of
[[theory/g2_divergence/L4366_primitive_direction_quotient_cost/_index|L4366]]
minimizes a **raw** integral weighted cost $W(c)$ over this set. It
does not minimize $W(c)/(|k|k_0)$ or the coordinate height $\|z\|_1$.
For a rational polyhedral norm the content-normalized minimum instead
equals the rational quotient norm
$\min_{\phi(p)=z}W(p)$, by the same rational-lift proof as above.
These distinctions remain even when all three problems are computable.
The finite rank-two images do not identify the admissible coefficients
or cofinal useful banks of the two H2 constructions.

## Signed packets keep a different price

A packet collapses to the exact affine pair

$$
A=b2^{u_0}3^e,\quad B=\sum_{i\ge1}c_i2^{u_i}3^{v_i},
\qquad AM+B=\sum_i x_i.
$$

Nondegeneracy and finite valuation exclude a zero total. With
$g=\gcd(A,B)$ its primitive affine gain is exactly
$2^V\operatorname{odd}(g)/(|A|+|B|)$. The available elementary
bound from the packet clocks is only

$$
|A|+|B|\le rP2^V3^E.
\tag{9}
$$

The $2^V$ factor is absent from the packet quality
$V-\lambda\log_2P-\kappa E$. Thus the specified quality and
cofinal distinctness do not, by this map, yield unbounded affine gain.
An extra cancellation/content estimate for $|A|+|B|$ is missing.
This identifies an unproved transfer, not a counterexample to every
possible quantitative reduction.

The existing packet consumer remains the fixed-dimensional inequality
retained in
[[theory/g1_tower/L3532_envelope_signed_packets/_index|L3532]]:
$V\le\log_2(MP)+\varepsilon\log_2(MP2^V3^E)+C(r,\varepsilon)$.
It consumes Evertse's published Theorem 2 through that source's stated
specialization, with no fresh review of the external proof here. Choosing
$\varepsilon$ with
$(1+\varepsilon)/(1-\varepsilon)<\lambda$ and
$\varepsilon\log_2(3)/(1-\varepsilon)<\kappa$ bounds $P,E,V$
for quality above one. It gives finiteness at fixed $M,r$, not a
constant uniform in $r$ or an effective cutoff. Formula (9) must not
replace that consumer by the affine one without the missing estimate.

## Exact root and normalization controls

At ordinary seed $7$, the initial carry coefficients are
$(0,0,0,1,6,56,64,128)$. For $(m,N)=(3,5)$ the kernel constraint is
$p_1=-6p_0$, and

$$
\pi(P)=(-81p_0+12p_2+8p_3,8p_0),\quad
D(P)=135|p_0|+12|p_2|+8|p_3|.
$$

Solving for $p_0=b/8$ gives
$h(a,b)=135|b|/8+|a+81b/8|$. The triangle inequality proves
$|8a+b|\le8h(a,b)$, and $(1,0)$ attains width $8$.
Its rational optimal lift is $q^2/12$, with no integral lift at
that primitive target: when $b=0$, $12p_2+8p_3$ is a multiple of four.
Clearing gives gcd $12$ and cost $12$, so
$2^{v_2(96)}\operatorname{odd}(12)/12=8$.
Also $h(0,1)=27$, demonstrating that pair height and lift cost are
not interchangeable. The row $1-6q+6q^2+q^3$ has image $(-1,8)$
and value $7-n$; multiplication by $-9/4096$ is the retained
$9(n-7)/4096$ calibration. This actual root remains excluded.

At ordinary seed $3$, the orbit is $3,5,8,4,2,1,2,1,\ldots$ and
$Y=4$. Its word series is $(7q^2-6q^3)/(1-2q)$. With $P=2q-1$,
$B=-7q^2+6q^3$, so $Pf=B$ exactly. At degree three the image is
$(9,-36)$, full gcd $9$, and weighted cost $63$. Thus the direction
$(1,-4)$ belongs to every $K_{3,N}$ with $N>3$ and to the nonlinear
section with $C=0$; it evaluates to zero throughout.

It also has genuine return-bank membership. Use cuts $(0,1,5)$ with
shifted values $(4,6,2)$ and coefficients $(2,-1,-1)$. The coefficients
sum to zero and annihilate those values. At common scale $2^5$ the
prefix pairs are $(32,0)$, $(48,0)$, $(9,28)$, so their combination
is $(7,-28)$. The balanced kernel is generated by this coefficient
vector and its source multiplier is $7\ne0$. These cuts are globally
pd, with depths $(2,1,1)$, as follows from the displayed finite orbit
and the exact $(1,2)$ tail. This is an initial genuine root, not a
nonzero first-failure image, not a prescribed sparse circuit with all
later constraints, and not a divergent H2 source.

For multiplier $p$ and sign $e$, keep $y=(p-2)x+e$, with odd branch
$py/2$, even branch $(y+e)/2$, and reset
$2^{g+d'}M'=p^dM+e(2^g-1)$. In particular $5x+1$ retains
$y\equiv1\pmod3$. The positive $3x-1$ cycle is $5,7,10,5$,
with $y_0=4$, word series $q^2/(1-2q^2)$, and evaluated root
$(-1,4)$ from $(e p^2 A(2/p),p^2B(2/p))$.
The positive $5x+1$ cycle is $1,3,8,4,2,1$, with $y_0=4$,
series $7q^2/(1-8q^2)$, and root $(-7,28)$.
The sign in this evaluation is required by $y_0+e f(2/p)=0$.

Both cycles have odd bank $M=1$, depth $d=2$, with gaps respectively
$1$ and $3$. Set $A=p^d$, $B=2^{g+d}$, $t=e(2^g-1)$ and
$D=A-B$. Their compressed packet has first terms
$DA^rM+tA^r=0$, since respectively $(D,t)=(1,-1)$ and $(-7,7)$.
Deleting this bank-containing zero subsum is forbidden by the packet
consumer. These checks preserve the literal recurrence, integrality,
root exclusion and nondegeneracy. They make no divergence claim about
a cyclic control and no infinite claim from varying finite realizers.
