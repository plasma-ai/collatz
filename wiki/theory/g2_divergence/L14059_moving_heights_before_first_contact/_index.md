---
name: theory/g2_divergence/L14059_moving_heights_before_first_contact
desc: |
  Count starts that climb before a smaller orbit reaches them.
  Allow arbitrary arrival dates for every smaller start.
tags: []
sources: []
id: L14059
statement: |
  For the positive shortcut map let tau(n) be the first date
  on n reached by a smaller positive start at any date. Put
  P(n)=sup({1} union {T^i(n)/n: 0<=i<tau(n)}), I=floor(log_2 X)
  and eta=1-H_2(log_3 2) with binary entropy. Uniformly for
  2<=R<=B(X), B(X)=o(X^eta (log X)^(3/2)), the count of n<=X
  with P(n)>=R is at most (1+o(1))X/R. At least cX/R starts
  have P(n)>R and T^I(n)<n for an absolute c>0. This includes
  R through X^(1/20). As R tends to infinity in that range,
  under either count the departure bits up to the first
  crossing of Rn have Bernoulli 3/4 frequencies in probability
  for every fixed block. The date divided by log_2 R converges
  in probability to 1/((3/4)log_2 3-1). Separately, assuming
  the finite-place rational Subspace Theorem as in L13842, the
  same conclusions hold through X^(eta+epsilon) for some
  absolute epsilon>0. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13842]
created: 2026-12-17T14:50:45Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14059_moving_heights_before_first_contact

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14059_moving_heights_before_first_contact/_proof|_proof]]: Count target residues by a second moment. Separate their least sources by a later drop.

***

Use $T(2x)=x$ and $T(2x+1)=3x+2$. Put
$$
 \tau(n)=\inf\{i\ge0:T^i n=T^j m\text{ for some }1\le m<n,\ j\ge0\},
 \quad P(n)=\sup\big(\{1\}\cup\{T^i n/n:0\le i<\tau(n)\}\big).
$$
The infimum of the empty set is infinity. A smaller start can
reach the same site at any date, including zero. Its path has no
height restriction. In particular $\tau(n)$ can be zero.

Let $I=\lfloor\log_2 X\rfloor$, $\alpha=\log_3 2$ and
$\eta=1-H_2(\alpha)$ with binary entropy $H_2$. For each
$B(X)=o(X^\eta(\log X)^{3/2})$, uniformly for real $2\le R\le B(X)$,
$$
 c\frac XR\le
 \#\{1\le n\le X:P(n)>R,\ T^I n<n\}
 \le\#\{1\le n\le X:P(n)\ge R\}
 \le(1+o(1))\frac XR                                         \tag{1}
$$
for an absolute $c>0$. In particular $B(X)=X^{1/20}$ works.

Suppose $R=R(X)$ tends to infinity in this range. Choose a start
uniformly from either set in (1). Put $s=\min\{i:T^i n\ge Rn\}$.
It exists since the sites are integers. Then in probability
$$
 \frac{s}{\log_2 R}\longrightarrow
 \frac1{(3/4)\log_2 3-1}.                                    \tag{2}
$$
For each fixed binary word with $a$ ones and $b$ zeros, its number
of occurrences wholly within the $s$ departure bits, divided by $s$,
converges in probability to $(3/4)^a(1/4)^b$. Occurrences may overlap.

## A further range with the Subspace Theorem

The bounds above are elementary. Assuming the finite-place rational
Subspace Theorem as in L13842, one may take $B(X)=X^{\eta+\epsilon}$
for some absolute $\epsilon>0$ throughout (1), (2) and the block law.

## Roadmap

The estimates allow an exceptional fixed start. They concern heights
before contact and impose no bound on the time of the smaller visitor.
