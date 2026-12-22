---
name: theory/g2_divergence/L14054_summable_errors_of_cycle_profiles/_proof
desc: |
  Cut at the first tilted minimum. A single range of arrival
  dates covers every phase of a lap.
tags: []
sources: []
created: 2026-12-17T12:06:24Z
updated: 2026-12-17T12:06:24Z
---

# theory/g2_divergence/L14054_summable_errors_of_cycle_profiles/_proof

[[theory/g2_divergence/L14054_summable_errors_of_cycle_profiles/_index|..]]

***

## 1. Incoming marks

Use the [[theory/g2_divergence/L14054_summable_errors_of_cycle_profiles/_index|statement]] and set $B=\log_2(29/20)$. Take a first tilted minimum $z=T^kx$. The strict inequalities $T^ix>2^{(k-i)/128}z$ for $0\le i<k$, together with $z\in D$, characterize this cut, including ties later in the path. Let $\mu_{z,k}$ place mass $1/x$ at $v=1/W_k(x)$ for each such strict prefix. Include $k=0$ with mark one.

For $z\in D$, [[theory/g2_divergence/L14021_first_crossing_curve/_proof|L14021, Sections 2 and 3]] gives measures $\mu_z$ with
$$
 \|\mu_z\|=c\pi(z)\ll1/z,\qquad
 \sup_I|\mu_{z,k}(I)-\mu_z(I)|\ll z^{-1}(1+k)^{-8},\qquad
 \sum_{z\in D}1/z<\infty.
$$
Here $I$ runs through left-closed, right-open intervals. Take left limits at both ends in the distribution function estimate. The reciprocal sum includes heads of zero limiting mass.

A strict prefix cannot depart from one. Any repetition before its endpoint would force an earlier occurrence of the endpoint. Thus L13889 on distinct odd departures gives $v\in[2^{-B},1]$, also a closed support for $\mu_z$.

## 2. Uniformity over a lap

Fix $C$ and abbreviate $P=P_C$, $\lambda=\lambda_C$, $\gamma=\gamma_C$. The product $2^\gamma$ over a lap exceeds one. It is $4/3$ on the ordinary lap and at most $29/20$ by L13889 on any other lap. For $z\in D_C$ put $\tau=\tau_C(z)$ and extend $a_i=\log_2 W_i(z)$ from $i\ge\tau$ to all integers by $a_{i+P}=a_i+\gamma$. This is nondecreasing. The pre-entry product gives $0\le a_\tau\le B$, hence
$$
 (i-\tau)\lambda-\gamma\le a_i\le B+(i-\tau)\lambda+\gamma .
$$
For an arrival of length $k$ and mark $v$, the extended log product from $x$ at date $n$ is $a_{n-k}-\log_2 v$. This holds at all sufficiently late dates by multiplication and then at every integer date by the common lap increment. The prefix may already have entered $C$ before the cut.

Choose $0\le l<P$ with $N+l\equiv b\bmod P$ and put $w=u+l\lambda$. Evaluating the extended profile in [[theory/g2_divergence/L14053_moving_levels_of_first_crossings/_proof|L14053, (4)]] at representative $N+l$ gives
$$
 F_{C,b}(-N\lambda+u)=\sum_{z\in D_C}\sum_{k\ge0}\mu_{z,k}(I_k),
 \qquad I_k=[2^{a_{N+l-k}-w},2^{a_{N+l-k+1}-w}).
$$
This uses the profile even if the finite crossing formula is unavailable at level $2^w$. For fixed $z$ the intervals over all integer $k$ partition $(0,\infty)$, allowing empty intervals at halvings.

If $I_k$ meets the support, $i=N+l-k$ satisfies $a_i\le w$ and $a_{i+1}>w-B$. Cancel $l\lambda$ in the bounds on $a$ and use $0\le u<\gamma$ to obtain
$$
 -1-(2B+\gamma)/\lambda<N-\tau-k<2P .
$$
Thus $|N-\tau-k|\le R=\lceil1+3B/\lambda\rceil$ for every admissible $b,u$. After replacing the finite measures by $\mu_z$, the nonnegative rows cover the support if $N-\tau>R$ and miss it if $N-\tau<-R$. By disjointness the cost of comparison to $c\pi(z)[\tau\le N]$, including replacement, is at most
$$
 c\pi(z)[|N-\tau|\le R]+
 \frac{O(1)}z\sum_{k\ge0}(1+k)^{-8}[|N-\tau-k|\le R].
$$
The bound is independent of both phase choices. Each $k$ costs at most $2R+1$ dates. Sum over $N$ and $z$ to get the first part of (1). Multiplying by $\lambda$ absorbs this cost uniformly, and the $D_C$ are disjoint, proving the second part.

## 3. Integration and the ordinary cycle

By [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]], $\pi(D_C)=p_C$ and every component has positive mass. For $s<0$ use $N=\lceil-s/\lambda\rceil$, so $s+N\lambda\in[0,\lambda)$. The difference between $\sup_b|F_{C,b}(s)-cp_C|$ and $c(p_C-A_{C,N})$ has magnitude at most $E_{C,N}$. Its integral sums absolutely over cycles by (1). The step function integrates to $c\lambda\sum_{z\in D_C}\pi(z)(\tau_C(z)-1)_+$. Replacing the truncated time by $\tau_C(z)$ costs at most $c\lambda p_C$, proving (2).

For $n\ge20$ set $m=\lfloor n/4\rfloor$. A miss avoids the first six positive integers, so
$$
 W_{n+1}\le (22/21)^{n+1}<(4/3)^m
$$
by $n+1\le6m$ and $(22/21)^6<4/3$. A hit cannot cross this level before reaching one by L13889. Only departures from one contribute. On the ordinary cycle $\lambda=\tfrac12\log_2(4/3)$, so $b_n$ equals the phase $n\bmod 2$ profile at $-N_n\lambda$ with $N_n=n-2m$.

Entry to the ordinary cycle precedes the first hit of one by at most one step. Thus replacing its entry distribution by the first-hit distribution costs a summable error over integer thresholds. Since $N_{4m+j}=2m+j$ for $0\le j<4$, the multiplicity of $N_n$ is at most two. Apply (1) at $N_n$. Finally $0\le N_n-\lfloor n/2\rfloor\le2$, so the cost of this last change of threshold is summable by monotonicity and telescoping. This proves (3).

The comparison sequence increases to $c\Pr_\pi(h<\infty)\le c$, equal to $c$ exactly when every start hits one by component positivity. An absolutely summable error has finite total variation and summable positive part. Taking the positive part of the deficit changes each comparison error by at most its absolute value. Summing the comparison deficits from $n=0$ to $2K-1$ gives $2c\sum_{j=0}^{K-1}\Pr_\pi(h>j)$. Absorb the first twenty terms and the convergent sum of errors into $C_0$ to obtain (4).

## 4. Heads divisible by three

First, the reciprocal sum of $D$ in $[2^l,2^{l+1})$ is $O(2^{-\delta l})$. Indeed $T^lz\ge2^{127l/128}$ there on $D$, and $T^lz<3\cdot3^{J_l(z)}$ by iterating the affine rule (divide out the odd multipliers at each step). Thus $J_l(z)>\alpha l-1$ for $\alpha=127/(128\log_2 3)>1/2$. The first $l$ parities are uniform on the octave by binary lifting. At $\lfloor\alpha l\rfloor$ the binomial probability is $O(2^{-\delta l}/\sqrt l)$ for $l\ge1$ by Stirling, and the ratios of successive masses above this cutoff are bounded away from one for large $l$.

For (5) take $S=\bigcup_C D_C$ and $H(z)=\lambda_C\tau_C(z)$ on $D_C$. For (6) take $S=D$ and $H=h$. Write $H_K=\min(K,H)$ and $M_S=\sum_{z\in S}\pi(z)H_K(z)^q$. In either case
$$
 \sum_{z\in S}\frac{(1+H_K(z))^a}{z}
 \ll_q (1+M_S)^{a/q}.                                        \tag{7}
$$
For $q\le1$ use reciprocal summability. For $q>1$ the heads prime to three satisfy (7) by Hölder since $\pi(z)\asymp1/z$ there by L13778.

Every head is odd since an initial halving decreases the tilted value. For $z\in S$ divisible by three put $y=Tz$ and take the first tilted minimum $v$ from $y$ at date $k$. All iterates of $y$ are prime to three, so $v$ is a head prime to three in $S$. In each group $(v,k)$ let $m_{vk}$ be the sum of $1/z$. The map $z\mapsto y$ is injective, $y\le2z$, and the arrival from $y$ is strict. Thus
$$
 m_{vk}\le2\|\mu_{v,k}\|\ll1/v\ll\pi(v).
$$
Also $2z\ge y\ge2^{k/128}v$. The octave tail gives $m_k=\sum_v m_{vk}\ll 2^{-\delta k/128}$. We only need $H_K(z)\le1+k+H_K(v)$, even for entry before the minimum. At fixed $k$ Hölder therefore bounds the contribution to (7) by
$$
 (2+k)^a m_k^{1/q}
 \left(\sum_v m_{vk}(1+H_K(v))^q\right)^{a/q}
 \ll_q (2+k)^a 2^{-\delta k/(128q)}(1+M_S)^{a/q}.
$$
Sum over $k$ to obtain (7).

## 5. Truncated comparisons

At $0<t<K$ use $N=\lceil t/\lambda\rceil$ as in Section 3. By Section 2 the error for each cycle is at most
$$
 O(1)\sum_{z\in D_C}\frac1z\sum_{j\ge0}
 (1+j)^{-8}[|N-\tau_C(z)-j|\le R].
$$
The boundary term is included at $j=0$. The indicator requires
$|t-\lambda(\tau_C(z)+j)|\le\lambda(R+1)\le 3+3B$.
Thus its integral against $t^{q-1}$ is
$O_q((1+H_K(z))^a(1+j)^a)$ uniformly even as $\lambda$ tends to zero.
For $q<1$ the first unit interval costs at most $1/q$ and on the rest the weight is at most one. For $q\ge1$ use $t\le H_K(z)+j+3+3B$. The sum of $(1+j)^{a-8}$ converges for $q<8$. Apply (7) to all cycles together.

The integrated comparison term uses $\lceil t/\lambda\rceil<\tau_C(z)$, so its value per unit of head mass is
$c\min(K,\lambda(\tau_C(z)-1)_+)^q/q$. Restoring one step changes the truncated argument by at most one, hence costs $O_q((1+H_K(z))^a)$ by the power difference bound. Use (7) again, proving (5).

For the ordinary cycle $R$ is fixed. For $n<2K$ the dates $N_n$ have multiplicity at most two and $N_n\le K+1$. For fixed $z,j$ the indicator of Section 2 therefore covers boundedly many $n$. Each costs $O_q((1+H_K(z))^a(1+j)^a)$ with weight $\Delta_q(n)$, since $n\le2N_n$ and on these dates $N_n\le h(z)+j+R$. The changes from entry to hitting time and from $N_n$ to $\lfloor n/2\rfloor$ affect boundedly many dates per finite hit with the same bound at $j=0$. Infinite times do not enter the comparison errors. Apply (7) on $D$ and use the Lipschitz positive part as in Section 3. Pairing $n=2i,2i+1$ gives combined weight $2^q\Delta_q(i)$. Summing against $\Pr_\pi(h>i)$ through $i=K-1$ and absorbing the first twenty dates proves (6).

Since $a/q<1$, boundedness of either left side is equivalent to boundedness of its moment by (5) or (6). Use monotone convergence and $\Delta_q(n)\asymp_q n^{q-1}$ for $n\ge1$.

## 6. Individual times

If $\mathbb E_\pi h^q<\infty$, strip initial halvings from $x$, then take one odd step if needed to reach a unit $u$ modulo three. This costs at most $1+\log_2 x$ steps with $u\le2x$. Its tilted head $v$ occurs by $128\log_2(2x)$ and satisfies $v\le2x$. Thus by L13778,
$$
 h(x)\le1+\log_2 x+128\log_2(2x)+h(v),\qquad
 h(v)^q\le\frac{\mathbb E_\pi h^q}{\pi(v)}\ll x\,\mathbb E_\pi h^q.
$$
Conversely, if $h(x)\ll x^d$ everywhere, Section 4 gives
$$
 \mathbb E_\pi h^q\ll_{q,d}\sum_{l\ge0} 2^{l(dq-\delta)}<\infty
 \qquad(0<q<\delta/d).
$$
Choosing $q<8$ as well proves the last equivalence.
