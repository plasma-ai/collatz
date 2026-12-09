---
name: theory/g2_divergence/L9341_biased_pair_merger_bound/_proof
desc: "The odd-count discrepancy is a predictably thinned biased walk; nonidentity finite-word mergers pin a rational source."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g2_divergence/L9341_biased_pair_merger_bound/_proof

***

For odd $q,c$, every parity word of length $r$ specifies exactly one
residue modulo $2^r$. This follows inductively: lifting a residue by
$2^r$ changes the next state by the odd number $q^{O_r}$ and hence
toggles the next parity. (In the (3, +1) shortcut case, this parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) The nested residues define a unique two-adic
source for every infinite parity sequence.

Put $x_t=T^t(n)$ and $y_s=T^s(m)$. After the first input odd step,

$$
y_0=A_0x_1+B_0,\qquad A_0=1/q,\qquad B_0=-(q+c)/(2q).
$$

At paired clocks $(s+1,s)$, let $e$ be the next input parity and
$\delta$ the next output parity. The canonical row evolves as

$$
\delta=(e+B_s)\bmod2,\qquad
A'=q^{\delta-e}A_s,\qquad
B'=\frac{q^\delta B_s+c\delta-ceA'}2. \tag{1}
$$

Here every $A_s$ is an odd rational two-adic unit. The rational $B_s$
has odd denominator: the choice of $\delta$ makes the numerator in
(1) even. Its parity is determined before the new independent input bit.
The parity of $A_sx_{s+1}$ is the input parity, which proves the first
identity in (1).

Let $K_s=O_x(s+1)-O_y(s)$, so $A_s=q^{-K_s}$ and $K_0=1$.
If $B_s$ is even, then $\delta=e$ and $K_{s+1}=K_s$.
If $B_s$ is odd, then $\delta=1-e$ and

$$
K_{s+1}-K_s=2e-1. \tag{2}
$$

Thus two independent parity coins are not present: the one input coin
is used at a predictable subset of times.

Put $\rho=(1-p)/p\in(0,1)$ and let $\tau$ be the first time
$K_s=0$. Since $p\rho+(1-p)/\rho=1$,
$\rho^{K_{s\wedge\tau}}$ is a martingale. Before $\tau$ the integer
$K_s$ is positive, so this stopped martingale is bounded by one.
For any finite $N$ its expectation is $\rho$, and it equals one on
$\{\tau\le N\}$. Hence
$\mathbb P(\tau\le N)\le\rho$. Passing to the increasing union gives

$$
\mathbb P(\tau<\infty)\le\rho. \tag{3}
$$

It remains to include mergers at arbitrary clocks. Fix finite histories
of lengths $t,s$ for a proposed merger. Both endpoints are affine rational
functions of the original $n$, using $m=(n-1)/2$. If their slopes agree,

$$
q^{O_x(t)-O_y(s)}=2^{t-s-1}.
$$

The odd integer $q>1$ and two are multiplicatively independent. Thus
$t=s+1$ and $O_x(t)=O_y(s)$, which implies $K_s=0$. If the slopes
differ, equality of the endpoints fixes a single rational value of $n$.
There are countably many pairs of finite histories, so every merger not
already covered by $\tau<\infty$ lies in a countable rational set.

Every single parity sequence has probability zero: its prefix
probability is at most $\max(p,1-p)^r$, which tends to zero.
The parity-source bijection therefore gives measure zero to that
countable rational set. Equation (3) proves the claim.

The restrictions $1/2<p<1$ and fixed odd $q,c$ are essential to this
formulation. The same proof applies to signed three and positive five.
In particular it has no arithmetic feature that singles out ordinary
positive-three sources. Every ordinary integer belongs to the exceptional
countable set on which the proof makes no individual assertion.
