---
name: theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_proof
desc: |
  Compare a law with a mixture of its translates.
  Condition on lower digits to bound the entropy loss.
tags: []
sources: []
created: 2026-12-17T10:22:00Z
updated: 2026-12-17T10:22:00Z
---

# theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_proof

[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|..]]

***

## Rate

Use binary logs, write $H$ for Shannon entropy and fix $1<p<\infty$. Take independent positive integer gaps $g_i$ of law $\pi$ with an exponential tail. Write
$$
 H_i=\sum_{j=1}^i g_j,\qquad Y_i=\sum_{j=1}^i3^{j-1}2^{-H_j},
 \qquad \mu_i=\mathcal L(Y_i\bmod 3^i).
$$
Use counting measure norms, $T_k=3^{k(p-1)}\|\mu_k\|_p^p$ and $R=3^{p-1}\sum_g\pi(g)^p$. Then
$$
 \beta=\lim_{k\to\infty}k^{-1}\log T_k=\max(0,\log R). \tag{1}
$$

Read digits from the low end. The decomposition $Y_{i+l}=Y_i+3^i2^{-H_i}Y_l'$ with independent tail shows that given the first $i$ gaps, the next $l$ digits have a translated unit multiple of law $\mu_l$. Indeed, for $u=Y_i\bmod3^i$ the upper digits are $(Y_i-u)/3^i+2^{-H_i}Y_l'$ modulo $3^l$. This affine map is invertible since $2$ is a unit. Given just the first $i$ digits, the next block law $Q$ is a mixture of these images. Hence $3^{l(p-1)}\|Q\|_p^p\le T_l$ by convexity. Summing over prefixes gives $T_{i+l}\le T_iT_l$, so the limit exists and equals the infimum. Also $T_k\ge1$ by convexity and $T_k\ge R^k$ since merging gap words increases the sum of $p$th powers.

### A shift with small atoms

Assume $\beta>\max(0,\log R)$. Fix a large integer $C$, put $k=Cn$ and discard prefixes with $H_n>k$. For a fixed prefix the remaining digits are a permuted copy of $\mu_k$, so in the norm $3^{(n+k)(1-1/p)}\|\cdot\|_p$ the discarded part has size at most
$$
 3^{n(1-1/p)}\Pr(H_n>k) T_k^{1/p}.
$$
Choose $C$ so the factor before $T_k^{1/p}$ decays exponentially, using a finite positive exponential moment of $\pi$. By the triangle inequality and $T_{n+k}/T_k=2^{\beta n+o(n)}$, at least half the full norm remains.

Group the retained prefixes by $u=Y_n\bmod 3^n$ in $[0,3^n)$ and $h=H_n$. Write $w_{u,h}$ for their original probabilities. On a nonempty group the next $k$ digits multiplied by $2^h$ have law $\nu_{u,h}*\mu_k$, where $\nu_{u,h}$ is the conditional law of
$$
 (2^h Y_n-2^h u)/3^n\bmod 3^k .
$$
These shifts are distinct within each group. The odd integer $M_n=2^hY_n$ satisfies $M_n-3^{n-1}=2^{g_n}M_{n-1}$ with $M_1=1$. The valuations recover $g_n,\ldots,g_2$, then $h$ fixes $g_1$. Since $0<M_n<2^h3^n$ and $2^h<3^k$, reducing the shifts loses no distinctions.

Put $W_{u,h}=3^{n(p-1)}w_{u,h}^p$ and $b_{u,h}=\|\nu_{u,h}*\mu_k\|_p^p/\|\mu_k\|_p^p\le1$. For each $u$ there are at most $k$ totals $h$. Hölder on their contributions at every output gives
$$
 \frac{T_{n+k}}{2^p k^{p-1}T_k}\le\sum W_{u,h}b_{u,h},
 \qquad \sum W_{u,h}\le T_n,\qquad
 \sum W_{u,h}\|\nu_{u,h}\|_p^p\le R^n .
$$
The last inequality uses the distinct shifts. Choose $0<\delta<(\beta-\log R)/(pC)$. Groups having an atom larger than $2^{-\delta k}$ have total weight at most $2^{p\delta k}R^n$, exponentially smaller than $T_n$. The first lower bound is $2^{-o(k)}T_n$. Thus some remaining $\nu$ satisfies
$$
 \|\nu\|_\infty\le2^{-\delta k},\qquad
 \|\kappa\|_p/\|\mu\|_p\ge2^{-o(k)},\qquad
 \mu=\mu_k,\quad\kappa=\nu*\mu . \tag{2}
$$

### Tilt and digit blocks

The change of measure is the convolution identity of [Garcia-Labiad, Proposition 4.1](https://doi.org/10.5281/zenodo.24295035). We give its short derivation to specify both conditional laws used below.

For a law $a$ put $\rho_a=a^p/\|a\|_p^p$. Give $(X,Z)$ the probability mass
$$
 \frac{\nu(x)\mu(z)\kappa(x+z)^{p-1}}{\|\kappa\|_p^p},
 \qquad Y=X+Z\bmod 3^k .
$$
Then $Y$ has law $\rho_\kappa$. On the tilted support the ratios of the two joint laws to $\nu\otimes\rho_\mu$ and $\nu\otimes\rho_\kappa$, respectively, are
$$
 \frac{\|\mu\|_p^p}{\|\kappa\|_p^p}
 \left(\frac{\kappa(Y)}{\mu(Z)}\right)^{p-1},
 \qquad \frac{\mu(Z)}{\kappa(Y)}.
$$
The change from $(X,Z)$ to $(X,Y)$ is bijective. Taking expected logs proves
$$
 D((X,Z)\Vert\nu\otimes\rho_\mu)
 +(p-1)D((X,Y)\Vert\nu\otimes\rho_\kappa)
 =p\log(\|\mu\|_p/\|\kappa\|_p)=o(k). \tag{3}
$$
Here $D$ denotes relative entropy. Each divergence decomposes into mutual information and the two marginal divergences. Thus $D(Z\Vert\rho_\mu)$, $I(X;Z)$, $I(X;Y)$ and $D(X\Vert\nu)$ are $o(k)$. In particular $H(X)\ge\delta k-o(k)$ by (2).

For an $l$-digit block, let $P,Q$ be its conditional laws given the same lower digits under $Z,\mu$, respectively. The first is absolutely continuous with respect to the second. Direct expansion gives
$$
 (p-1)(l\log3-H(P))-pD(P\Vert Q)
 =\log(3^{l(p-1)}\|Q\|_p^p)-D(P\Vert\rho_Q)\le\log T_l. \tag{4}
$$
For any consecutive partition the expectations of the left sides sum by the chain rule to $\log T_k-D(Z\Vert\rho_\mu)=\beta k+o(k)$. Call a block and past high when
$$
 H(P)\ge l\log3-\beta l/(2(p-1)).
$$
On a high block the left side of (4) is at most $\beta l/2$, losing at least $\beta l/2$ from $\log T_l$. For fixed $l$ use each of the $l$ offsets of the length $l$ partition. Each partition has boundary pieces of total length at most $2l$, with total upper bound $2l(p-1)\log3$. Each length $l$ block occurs once. Hence for a uniform position $i\in\{0,\ldots,k-l\}$ and the actual past of $Z$,
$$
 \Pr(\text{high})\le\frac{2}{\beta}
 \left(\frac{\log T_l}{l}-\beta\right)+o(1). \tag{5}
$$

Let $A,B,F$ be these blocks of $X,Z,Y$ and $G$ the position and the two lower prefixes of $X,Z$. The lower prefixes of $X,Y$ give the same conditioning. Thus $F=A+B+c\bmod 3^l$ with carry $c$ fixed given $G$. In the chain rule for $I(X;Z)$ on one partition, the contribution for a block is the expected divergence of the joint block law given both pasts from the product of the two block laws given their own pasts. This bounds both the conditional mutual information of $A,B$ and the average divergence of the conditional law of $B$ from $P$. In detail, write $X^-,Z^-$ for the two lower prefixes. At fixed position the chain rule term is
$$
 I(A;B\mid G)+
 \mathbb E D(\mathcal L(A\mid G)\Vert\mathcal L(A\mid X^-))+
 \mathbb E D(\mathcal L(B\mid G)\Vert P).
$$
Here $P=\mathcal L(B\mid Z^-)$ is the very law in (4). Repeat for $I(X;Y)$ and $A,F$. The second conditioning uses $X^-,Y^-$, which determine $G$ and conversely. Summing over offsets and dividing by $k-l+1$ gives $o(1)$ for all three quantities by (3).

The mean entropy of the first trit of $A$ given $G$ is at least $\delta-o(1)$. Indeed the sum of single-trit entropies given both pasts is at least $H(X\mid Z)$, and the omitted final $l-1$ trits cost $O(l)$. A proportion bounded below independently of $l$ therefore has first-trit entropy at least $\delta/2$. For fixed $l$, all but a vanishing fraction of this proportion must be high. Otherwise a convergent subsequence of conditional laws, past laws $P$ and carries would give both independences $A\perp B$, $A\perp F$ and the law of $B$ equal to $P$, with $H(P)\le l\log3-\beta l/(2(p-1))$. This uses compactness on finite alphabets and lower semicontinuity of divergence. Two possible $A$ values differ by a unit because the first trit has positive entropy. The two translated laws of $B$ must coincide. Invariance by this unit makes $P$ uniform, a contradiction.

This lower bound for the high probability contradicts (5) by taking $k\to\infty$ first and then $l\to\infty$. This proves (1).

## Further consequences

For Rényi entropy $H_p(a)=(1-p)^{-1}\log\sum a^p$, (1) says
$$
 \lim_k k^{-1}H_p(\mu_k)=\min(\log3,H_p(\pi)).
$$
The same holds at $p=\infty$, where $H_\infty(a)=-\log\max a$. Indeed $(1-1/p)H_p(a)\le H_\infty(a)\le H_p(a)$. Take the length limit first, then let $p$ increase. At $p=1$, Shannon entropy is at least every $H_p$ with $p>1$ and at most $k\min(\log3,H(\pi))$ by the alphabet size and the deterministic map from the gaps. Taking $p$ down to one gives the Shannon rate since the exponential tail ensures finite entropy. No uniform error in $p$ is needed.

## Fixed odd count

Let $N_{j,u}$ count length $n$ words with $j$ ones and $Y_j=u\bmod 3^j$, using the backward distances $H_i$ to the ones, so $H_j\le n$. Set $Y_0=0$ and $N_{0,0}=1$. Write $h$ for binary entropy and $S_p(n,j)=\sum_u N_{j,u}^p$. For fixed $1<p<\infty$ and $j/n\to x$, the limit of $n^{-1}\log S_p(n,j)$ is the following function. Let $b\in(0,1)$ be the unique root there of
$$
 (1-b)^p+3^{p-1}b^p=1,\qquad d=1-(1-b)^p>b .
$$
Existence and uniqueness follow from strict convexity and the negative derivative at zero. Use
$$
 f(x)=p h(x)-(p-1)x\log3.
$$
The limit equals $f(x)$ on $[0,b]$, the straight segment joining $(b,f(b))$ to $(d,h(d))$ on $[b,d]$, and $h(x)$ on $[d,1]$.

For the upper bound use $\pi(g)=s(1-s)^{g-1}$ with fixed $0<s<1$. Each admissible word has gap probability at least $s^j(1-s)^{n-j}$. Thus (1) gives the upper rate
$$
 -p[x\log s+(1-x)\log(1-s)]
 +x\max\left(-(p-1)\log3,\log\frac{s^p}{1-(1-s)^p}\right).
$$
Choose $s=x$ for $0<x\le b$, $s=b$ for $b\le x\le d$, and $s=1-(1-x)^{1/p}$ for $d\le x<1$. At $s=b$ the two terms in the maximum coincide. The middle bound is affine and agrees with the stated endpoints. At $x=0,1$ use $S_p\le\binom nj^p$.

The elementary bounds $S_p\ge 3^{-j(p-1)}\binom nj^p$ and $S_p\ge\binom nj$ give the two outer rates. For $b<x<d$ split a word into lengths $n_1,n_2$ and counts $j_1,j_2$ summing to $n,j$ with $n_1/n\to(d-x)/(d-b)$, $j_1/n_1\to b$ and $j_2/n_2\to d$. For each fixed suffix of length $n_2$ and count $j_2$, the prefix residues inject into the combined residues by
$$
 u\longmapsto Y_{j_2}(\text{suffix})+3^{j_2}2^{-n_2}u\bmod3^j .
$$
The suffix term is its exact rational value reduced at full precision. Summing over suffixes can only increase the power sum beyond the sum of their separate contributions. Hence $S_p(n,j)\ge\binom{n_2}{j_2} S_p(n_1,j_1)$, giving the straight segment.

At $p=\infty$ the resulting limit for $n^{-1}\log\max_u N_{j,u}$ is $h(x)-x\log3$ for $x\le1/3$ and $(1-x)\log(3/2)$ for $x\ge1/3$. For example, use the same geometric upper bound with $\|\mu_j\|_\infty^{1/j}\to\max(1/3,s)$ and choose $s=\min(x,1/3)$ for $x>0$. The matching lower bound uses the average for $x\le1/3$. Above $1/3$, append a fixed string of ones to a prefix of length $\lfloor3(n-j)/2\rfloor$ containing all $n-j$ zeros. Its count fraction tends to $1/3$ for $x<1$. The endpoint $x=1$ is trivial.

All the limiting functions just obtained are continuous in $x$. If uniformity over $j$ failed, a subsequence with $j/n$ converging would contradict the corresponding limit. The first branch of the maximum exponent has derivative $\log((1-x)/(3x))$ and the second decreases. Thus the unique maximum is $\log(4/3)$ at $x=1/4$.
