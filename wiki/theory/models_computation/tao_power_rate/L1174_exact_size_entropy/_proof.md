---
name: theory/models_computation/tao_power_rate/L1174_exact_size_entropy/_proof
title: "Exact-size entropy identities and rate equivalence"
desc: "Positive information identities, bounded ternary ratios and height Fourier inversion preserve the size variable in the mixing problem."
tags: []
sources: []
created: '2026-10-24T22:56:41Z'
updated: '2026-10-24T22:56:41Z'
---

# Exact-size entropy identities and rate equivalence

***

All entropies use natural logarithms. The argument proves the statement on
[[theory/models_computation/tao_power_rate/L1174_exact_size_entropy/_index|the exact-size entropy card]]
at author standing. The only source theorem needed for the
superpolynomial assertion is Tao's Section 7, Proposition 7.3, the
[[../library/tao_2019_almost_all_orbits/proposition_7_3|polynomial bound on the positive white-point majorant]]. Its proof is not
reconstructed here. The size-twist extension and entropy transfers are
proved below. The exponential equivalence instead uses the first section of
[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_index|L1150's conditional theorem]].

## 1. Entropy under an independent head

Write $\mu_n=\mathcal L(X_n)$ and
$\mathcal E_n=n\log3-H(X_n)$, with $\mathcal E_0=0$.
Reduction modulo $3^{n-1}$ sends $X_n$ to the law of $X_{n-1}$.
Thus

$$\delta_n=\mathcal E_n-\mathcal E_{n-1}
 =\log3-H(D\mid L)
 =D_{\rm KL}(\mu_n\Vert P_{n-1,n}\mu_n)\geq0.$$

For a head $w=(a_1,\ldots,a_m)$ independent of the $k$-letter tail,

$$X_{k+m}=Y_w+3^m2^{-A_w}X'_k\pmod{3^{k+m}}.$$

For fixed $w$ this is injective on the tail residue group. Since each
geometric letter has entropy $\log4$, the entropy chain rule gives

$$\mathcal E_{k+m}
 =\mathcal E_k+H(w\mid X_{k+m})-m\log(4/3). \tag{1}$$

Given the output lower residue and the head, the tail lower residue is
known; the tail top digit is transported by a permutation. Averaging the
conditional top-digit entropy proves

$$\delta_{k+m}=\delta_k-I(w;D\mid L). \tag{2}$$

For $m=1$, (1) also gives
$\delta_n=H(a_1\mid X_n)-\log(4/3)$.
These identities imply that $\delta_n$ is nonincreasing.

For the joint law $\nu_n(r,h)=\Pr(X_n=r,A_n=h)$, the projection $P$
acts on $r$ at each fixed $h$. Therefore

$$D_n^A=D_{\rm KL}(\nu_n\Vert P\nu_n)
 =\log3-H(D\mid L,A_n)
 =\delta_n+I(D;A_n\mid L). \tag{3}$$

Knowing $w,L,A_{k+m}$ determines both the tail lower residue and its
size $A_{k+m}-A_w$. The same conditional-entropy argument gives

$$D_{k+m}^A=D_k^A-I(w;D\mid L,A_{k+m}). \tag{4}$$

In particular $D_n^A$ is nonnegative and nonincreasing. Posterior
entropies here are averaged over the observation; they are not
pointwise entropy lower bounds on each posterior.

## 2. Bounded ternary ratios and the exact-size bridge

For a probability $q$ on three points, define
$z(q)=\sum_{d=0}^2q_d\exp(2\pi i d/3)$. Parseval gives

$$\sum_d(q_d-1/3)^2=\frac23|z(q)|^2.$$

The Hessian of $\sum q_d\log q_d$ is bounded below by the identity
on the simplex. The upper bound by chi-square gives

$$\frac13|z(q)|^2
 \leq D_{\rm KL}(q\Vert U_3)\leq2|z(q)|^2. \tag{5}$$

The same upper bound, using $|q_d-1/3|\leq2/3$, gives
$D_{\rm KL}(q\Vert U_3)\leq2\|q-U_3\|_1$.
These estimates involve conditional ratios at most three. No bound on
the global density $3^n\mu_n$ is required.

Put

$$J_n=\|\nu_n-P\nu_n\|_1,\qquad
 M_n=\sup_\tau\|\lambda_{n,\tau}-P\lambda_{n,\tau}\|_1,$$

where $\lambda_{n,\tau}(r)=\sum_h\nu_n(r,h)e^{ih\tau}$.
Averaging (5), and applying Pinsker to the joint probabilities, yields

$$\frac12J_n^2\leq D_n^A\leq2J_n,\qquad
 \frac13V_n^A\leq D_n^A\leq2V_n^A. \tag{6}$$

The same bounds without size compare $\delta_n$ to untwisted finest
oscillation and the normalized conditional energy $V_n$.

Fourier inversion in $h$ gives

$$(\nu_n-P\nu_n)(r,h)
 =\frac1{2\pi}\int_{-\pi}^{\pi}
       (\lambda_{n,\tau}-P\lambda_{n,\tau})(r)e^{-ih\tau}\,d\tau.$$

Each height slice therefore has norm at most $M_n$. For every fixed
$R>2$, the negative-binomial tail bound implies

$$M_n\leq J_n
 \leq(\lfloor Rn\rfloor+1)M_n+2\Pr(A_n>Rn)
 \leq(Rn+1)M_n+C_Re^{-c_Rn}. \tag{7}$$

For a primitive frequency, the uniformly lifted measure has zero Fourier
coefficient. Hence

$$|\Phi_n(\xi,\tau)|\leq M_n\leq J_n\leq\sqrt{2D_n^A}. \tag{8}$$

L1150 Section 1 proves that (H) implies an exponential bound for $M_n$.
Equations (5)-(8) prove all the claimed equivalences of existence of
positive rates. They do not identify the best exponents.

## 3. The polynomial source bound also keeps exact size

In Tao's Section 7.1, condition on all paired sums
$b_j=a_{2j-1}+a_{2j}$. The factor $e^{i\tau A_n}$ is then fixed, except
for the last unpaired letter when $n$ is odd; condition on it as well
and discard its unit-modulus factor. The internal pair averages and
their absolute values are unchanged. Thus the white-point majorant
in the [[theory/models_computation/tao_power_rate/notation|shared notation]]
bounds $|\Phi_n(\xi,\tau)|$ uniformly in $\tau$.
Tao's Proposition 7.3, display (7.10), bounds that same positive
expectation by $C_Bn^{-B}$ for every fixed $B>0$.
This is a proof of the twist extension, not an assertion that the
[[../library/tao_2019_almost_all_orbits/proposition_1_17|extracted untwisted proposition]]
already states it.

For completeness the polynomial Fourier-to-oscillation transfer can be
made explicit. Let $\sigma=\log_2 3$ and

$$W=\sum_{j\geq1}3^{j-1}2^{-A_j}.$$

For $\delta=1/2$,

$$\lambda=\mathbb E(3/2^a)^\delta
 =\frac{\sqrt3}{2\sqrt2-1}<1,\qquad
 \mathbb EW^\delta
 \leq3^{-\delta}\sum_{j\geq1}\lambda^j<\infty. \tag{9}$$

Fix a large constant $D_0$. Stop a head at its first crossing
$A_r>\sigma n-D_0\log_2 n$. Retain only heads with

$$r\leq0.9n,\quad
 a_j\leq(D_0/2)\log_2 n\ (j\leq r),\quad
 Y_r\leq n^{D_0/4}.$$

For sufficiently large $n$, the discarded probability is at most

$$Ce^{-cn}+n^{1-D_0/2}+Cn^{-D_0/8}. \tag{10}$$

The first bound is a geometric-sum Chernoff estimate, the second a
union bound, and the third follows from (9) and $Y_r\leq W$.
Each retention condition is measurable from the stopped head, so its
tail stays independent.

For a retained head, put $l=A_r$. Then

$$\sigma n-D_0\log_2 n<l
 \leq\sigma n-(D_0/2)\log_2 n,$$

and its positive integer numerator satisfies
$2^lY_r\leq3^n n^{-D_0/4}<3^n$.
At fixed $r,l$ these numerators are distinct: subtract the last odd term
$3^{r-1}$, recover $a_r$ by its two-adic valuation, divide by $2^{a_r}$,
and repeat; $a_1$ is recovered from the total $l$.
Congruence modulo $3^n$ is therefore injective on the retained head set.

Every head atom has absolute weight $2^{-l}$, including the size twist,
so its collision sum is at most $2^{-l}$. At each primitive frequency
the independent tail, of length at least $0.1n$, has absolute Fourier
coefficient at most $C_Bn^{-B}$. Plancherel and Cauchy--Schwarz bound
the finest oscillation for one $(r,l)$ group by

$$C_B(3^n2^{-l})^{1/2}n^{-B}\leq C_Bn^{D_0/2-B}. \tag{11}$$

There are at most $O(n^2)$ groups. Given any desired exponent $A$,
first choose $D_0$ so that (10) is $O(n^{-A})$, then choose
$B>D_0/2+A+2$. This proves $M_n=O_A(n^{-A})$.
Equation (7), with one extra power, proves the same for $J_n$;
(6) gives it for $D_n^A,V_n^A$ and their untwisted counterparts.

In particular $\sum_n\delta_n<\infty$ and the global relative
entropies $\mathcal E_n$ stay bounded. If $X$ denotes the full
three-adic random variable, finite entropy of the head and decreasing
conditional entropy in (1) give

$$H(w_m\mid X)=m\log(4/3). \tag{12}$$

Finite global relative entropy is compatible with
[[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_index|failure of a finite global second moment]].
That failure is not an obstruction to (5).

## 4. Exact normalized variance loss

Let $\pi_w(l,h)$ be the actual head posterior given the output lower
residue and total size. Transport the tail's top-digit law through its
head-dependent permutation and write its coefficient as $z_w(l,h)$.
Conjugate the tail coefficient when $A_w$ is odd. Conditional variance
gives exactly

$$V_k^A-V_{k+m}^A
 =\mathbb E_{l,h}\left[
       \sum_w\pi_w|z_w|^2-\left|\sum_w\pi_wz_w\right|^2\right]
 =\frac12\mathbb E_{l,h}\sum_{w,v}\pi_w\pi_v|z_w-z_v|^2. \tag{13}$$

The same formula holds without size. The Hessian lower bound used in
(5) shows that the information gain in (4) is at least one third of
the variance loss. A relative loss $cV_k^A$ thus supplies an entropy
gain at least $cD_k^A/6$.

The diagonal terms cannot be omitted from the squared mean. Two equal
components $q=(2/3,1/6,1/6)$ with posterior weights $1/2$ have $z=1/2$.
Their off-diagonal contribution is half their input energy, but the
mixture has zero variance loss.

For comparison, if $T_k=3^k\sum_r\mu_k(r)^2$, then

$$T_k-T_{k-1}
 =2\,3^{k-1}\sum_l\mu_{k-1}(l)^2|z(q_k(\cdot\mid l))|^2,$$

whereas $V_k$ has only the single weight $\mu_{k-1}(l)$.
The two quadratic quantities must not be interchanged.

A sufficient fixed-block input is
$I(w_m;D\mid L,A_{k+m})\geq cD_k^A$ eventually, for fixed $m,c>0$.
It is not proved necessary: a nonincreasing sequence bounded
exponentially above can have arbitrarily long plateaus, for example
$e^{-2^j}$ on the integer interval $[2^j,2^{j+1})$.

Negation preserves all these identities. In base five the first-letter
identity instead gives $\delta_n^{(5)}\geq\log(5/4)$, and thus exact-size
entropy cannot decay. The exponential implication in L1150 additionally
uses positive-integer cylinders and CRT; the entropy calculation alone
constrains no single orbit.
