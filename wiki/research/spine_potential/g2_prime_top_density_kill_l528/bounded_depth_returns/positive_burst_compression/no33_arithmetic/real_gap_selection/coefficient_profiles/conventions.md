---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions
title: "Full original pairs and coefficient profiles"
desc: "One fixed word, exact coefficient equations, variable rectangles, and honest native prices."
tags: []
sources: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:10:00Z
---

# Full original pairs and coefficient profiles

***

Fix one infinite binary word $\epsilon_j\in\{0,1\}$, $C_j=\sum_{a<j}\epsilon_a$,
$q=8/9$, $z=128/243$ and $a_j=q^{\binom j2+C_j}$.
$F(X)=\sum_{j\ge0}a_jX^j$ is formal; $F_2(z)$ is its convergent two-adic value.
Real estimates below concern rational partial sums, never an identification of
the real and two-adic infinite values. Write $S_j=\sum_{i=0}^j a_i z^i$.

For $M\ge d$ let $\Phi(h)=\binom h2+C_{M+h}-C_M$ and
$T_{i,k}=Y^{\Phi(i-k)}$, $1\le i\le n$, $0\le k\le d$.
All exponents are nonnegative. A polynomial row $R$ belongs to the full
kernel only when every coefficient equation of $TR=0$ holds. At a cutoff
or specified coordinate intervals this is the saturated integer kernel of a
literal zero-one matrix. A selected submodule must retain all its extra equations.

Use the actual row degree $D$, $r=9^D R(q)\in\mathbb Z^{d+1}$, and
$t=q^Mz$. The original rational pair is

$$P_r(z)=\sum_{k=0}^d r_k t^k S_{M-k},\qquad
Q_r(z)=\sum_{k=0}^d r_k t^k.$$

The coarse native exponent is $E=M^2+d^2+6M-d$ and the tail precision
is $V=(3M^2+6Mn+17M+14n+14)/2$. At $M=8n,d=2n$ these are
$68n^2+46n$ and $120n^2+75n+7$. The coarse price is
$5\|r\|_\infty3^E$. Exact division of both original integers by a proved
common power of three is permitted and repriced explicitly; it leaves the
coefficient row unchanged. For an integer pair of height $H$ and proved
precision $W$, its surplus means $W-\log_2 H$. A reported strict integer
floor is $W-\operatorname{bitlength}(H)$, a rigorously smaller quantity.

At the fixed rectangle put $G=\ker_{\mathbb Z[Y]}T$, $K_D=G_{\le D}\otimes\mathbb Q$,
and let $G'$ be the kernel with rows $0,\ldots,n$ and columns $0,\ldots,2n-1$.
The shift $S$ prepends a zero coordinate. The boundary is
$\beta(R)=(R_0,f_R)$, $f_R=\sum_{k=1}^{2n}R_kY^{\Phi(n+1-k)}$,
and $\Delta(R,U)=R_0f_U-U_0f_R$. Its polynomial kernel is $SG'$.
The exact original-pair zero fibre at $q$ is $(bS-a)\Lambda'$,
$a=2^{24n+7},b=3^{16n+5}$. The sufficient boundary condition is
$v_2(\Delta(q))<24n+7$; polynomial nonvanishing alone is insufficient.

The positive ordinary source enters through L4467's identity and the integer
$vA-uB$ for the same rational $u/v$ at every order. No local word, rational
source or exceptional prefix changes with the order. Center fixtures indexed
by $n$ are different finite words, not a cofinal source.

At multiplier five use $q=8/25$, $z=128/5^5$, $25^D$ and the entire $5^E$;
any exact native-five content is removed from both full integers. Sign reflection
preserves the local rank calculations. The native-three surplus and the eligible
ramp-source hypothesis, not a generic lattice claim, distinguish the application.

If a nonzero polynomial row evaluates to the zero vector, its original pair is zero. The bounds on height and precision hold trivially; no image direction is contributed. Conditional surplus bounds may always use the stated positive upper bound on height, including for zero original pairs.
