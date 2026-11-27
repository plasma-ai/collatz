---
name: theory/g1_tower/L3200_normal_cut_quotient_norm/_proof
desc: Overlap of low-degree approximants forces cofinal balance, after which evaluation has no kernel and primitive clearing pays the exact norm.
tags: []
sources: []
created: 2026-10-27T01:24:55Z
updated: 2026-10-27T01:24:55Z
---

# theory/g1_tower/L3200_normal_cut_quotient_norm/_proof

***

Take $n\ge1$ and use the reduced basis of $\mathcal M_N$ constructed in L3187. Its two
rows have different leading positions, degrees summing to $N$, determinant
$Cq^N$ with $C\ne0$, and predictable degree

$$\deg(A_1r_1+A_2r_2)=\max_i(\deg A_i+\deg r_i).$$

Suppose there are only finitely many normal cuts. For every sufficiently
large $n$, choose a smaller row $s_n=(P_n,B_n)$ of $\mathcal M_{2n}$.
Unbalance and the degree sum give $\deg s_n\le n-1$ and
$\deg s_{n+1}\le n$. The cross determinant
$P_nB_{n+1}-P_{n+1}B_n$ has order at least $2n$ but degree at most
$2n-1$, so it is zero. Here $P_n\ne0$: a nonzero row with first
component zero has second component of degree at least $2n$.

Consequently every $B_n/P_n$ is the same rational function $R$.
It is regular at zero, since
$P_nf-B_n=O(q^{2n})$ and $\deg P_n<2n$. Cancelling $P_n$ gives

$$\operatorname{ord}_0(f-R)\ge2n-\operatorname{ord}_0P_n
   \ge2n-\deg P_n\ge n+1.$$

Thus $f=R$, contradicting nonrationality. Normal cuts are cofinal.

At a normal cut both row degrees are $n$. Predictable degree says every
element of $\mathcal M_{2n}$ of degree at most $n$ is a constant rational
combination of the two basis rows. Since $n<2n$, its second component is
necessarily $B=[Pf]_{\le n}$, and its first component belongs to $K$.
Conversely every $P\in K$ yields that module row. The correspondence is
injective: a row with $P=0$ and degree at most $n$ is zero. Therefore
$\dim K=2$.

Evaluation of the two module rows at $\theta=2/3$ has determinant
$C\theta^{2n}\ne0$. Multiplication by $3^n$ and the invertible
coordinate change $(A,B)\mapsto(A,A+B)$ preserve independence. Hence
$\pi:K\to\mathbb Q^2$ is an isomorphism. The same holds over the reals.
Every rational target has exactly one rational preimage; there is no
zero-image direction over which to minimize. Its quotient norm is
therefore exactly $D(P_z)$.

For integral $f$, the coefficient lattice is rational and the displayed
map is integral on integral polynomials. It meets L3184's explicit
rational-lattice hypothesis. If $L$ clears $P_z$, then $LP_z$ is an
integral kernel row and $\pi(LP_z)=Lz$. For primitive integral $z$,
the entire coefficient gcd of this image is $L$. Homogeneity gives
$D(LP_z)/L=D(P_z)=h(z)$. In particular, a large content factor is not
being credited without its full preimage cost.

This is a structural and norm identity. It supplies no upper bound on
$h(a,b)$ subject to high source valuation and $aM+b\ne0$.
