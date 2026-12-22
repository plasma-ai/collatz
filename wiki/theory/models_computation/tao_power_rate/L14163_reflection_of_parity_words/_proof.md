---
name: theory/models_computation/tao_power_rate/L14163_reflection_of_parity_words/_proof
desc: |
  Keep the affine relation between the two current sites.
  At a disagreement the slope moves around a long cycle.
  Its entropy forces a product law at stationarity. Uniform
  conditional means on successive pieces give concentration.
tags: []
sources: []
created: 2026-12-22T05:57:28Z
updated: 2026-12-22T05:57:28Z
---

# theory/models_computation/tao_power_rate/L14163_reflection_of_parity_words/_proof

***

For [[theory/models_computation/tao_power_rate/L14163_reflection_of_parity_words/_index|L14163]]
we derive the stationary law and the estimate for finite words
in `paper/parts/p03_long_parity_words/reflected_words.tex`
with common bias $p$. Labels beginning with `reflection_`
refer to that file. The
[[theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities/_proof|entropy argument for L14162]]
gives the auxiliary bounds used below. Its labels beginning
with `entropy_` refer to
`paper/parts/p03_long_parity_words/joint_digits.tex`.

## Two parity records

Write $[x]_r$ for reduction modulo $2^r$. By the prefix
bijection derived in L14162 from `lemma_parity_bijection` in
`paper/parts/front_matter/conventions_and_engines.tex`,
each parity word $w$ of length $n$ decodes to a unique
residue $q(w)$ modulo $2^n$. Its
least nonnegative representative is $X_n$. Assigning each
word with $j$ ones mass $p^j(1-p)^{n-j}$ gives total mass
$(p+1-p)^n=1$. We may continue the independent bits $E$
indefinitely and use $X=q(E)\in\mathbb Z_2$, since the first
$n$ parities of $a-X$ use only $[X]_n$.

The starting relation is $Y=a-X$. To include later dates
allow the set of lines
$$
 T^iY=C_i+M_i T^i X,\qquad C_i\in\mathbb Z_2,\qquad
 M_i\equiv5\ \text{or}\ 7\pmod 8.
$$
It contains $(M_0,C_0)=(-1,a)$. Write $E_i,F_i$ for the two
parities and $B_i=(E_i,F_i)$ for the column. The disagreement
$D_i=E_i\oplus F_i$ is known before choosing $E_i$. Indeed
oddness of $M_i$ and substitution of the two shortcut branches
give `reflection_update`,
$$
 \begin{aligned}
 D_i&=[C_i]_1,\qquad F_i=E_i\oplus D_i,\\
 M_{i+1}&=3^{F_i-E_i}M_i,\qquad
 2C_{i+1}=3^{F_i}C_i+F_i-M_{i+1}E_i .
 \end{aligned}
$$
Here $\oplus$ denotes addition modulo two. The expression for
$2C_{i+1}$ is even. Multiplication by $3$ or its inverse preserves the
allowed slope classes. Each update loses at most one bit of
precision, so the line modulo $2^r$ and the next $r$ input
bits determine the $r$ columns. Conversely the recursion gives
the true parities for $X=q(E)$ and $Y=C_0+M_0X$ from any such
initial line.

## The stationary column law

The case of `reflection_stationary` needed here is as follows.
Start the line with any stationary distribution for the update
on these slope classes. At each step use a fresh independent
bit with probability $0<p<1$ of one. Then the stationary pair
of records has law $\beta_p\otimes\beta_{1/2}$, where $\beta_b$
denotes the law of independent bits of bias $b$.

To prove it, permanent agreement would give $q(E)=q(F)$ and
hence $(M_0-1)q(E)=-C_0$. Given the line this fixes at most
one input, since $M_0\ne1$ and $\mathbb Z_2$ has no zero
divisors. The chance of its first $r$ bits is at most
$\max(p,1-p)^r$. Thus some disagreement occurs almost surely.

Set $U_r=[M_0]_r$, $V_r=[C_0]_r$ and
$\xi(t)=\Pr(D_0=1,U_r=t)$. On agreement the slope stays
fixed. At a disagreement it is multiplied by $3$ when
$E_0=0$ and by $1/3$ when $E_0=1$. Cancel the agreement terms
in the stationarity equation to get
$$
 \xi(t)=(1-p)\xi(t/3)+p\,\xi(3t).
$$
For $r\ge3$ the allowed residues form a single cycle of length
$2^{r-2}$ under multiplication by three, as proved in L14162.
Both weights are positive, so a maximum propagates around the
cycle. It follows that $\xi(t)\le4\cdot2^{-r}$.

We use `entropy_slope` from L14162. For a stationary process
of finite columns and unit slopes updated by $3^{g(B_i)}$,
if some change occurs almost surely and the joint mass of
a change at zero and any slope residue modulo $2^r$ is
$O(2^{-r})$ uniformly, then $H(U_r\mid B^r)=r-o(r)$ in
bits. The preceding calculation gives this with $g(B_i)=F_i-E_i$.

Now `entropy_projection` for $q(F)=C_0+M_0q(E)$ bounds the
entropy of a stationary pair $\mu=\mathcal L(E,F)$ under
that conditional slope estimate by
$$
 \limsup_{r\to\infty}\frac{H(B^r\mid U_r,V_r)}r
 \le\int (h(\mu_z)-1)_+\,d\mu(z),
$$
where $B^r$ denotes the first $r$ columns, $h$ is the entropy
rate and $\mu_z$ is the ergodic component at $z$. This uses
the parity decoder on both coordinates. The first marginal
$\beta_p$ is ergodic, since any invariant event belongs to
the independent tail and is independent of each prefix.
Its rate is $h_p=-p\log_2p-(1-p)\log_2(1-p)>0$.
By the equality argument of L14162 (`entropy_product`), a
prescribed ergodic marginal of positive rate bounds the
integral by that rate, with equality only for the product
with fair bits. Here the bound is $h_p$.

Given the two residues, the first $r$ independent bits retain
their entire entropy and determine all $r$ partner bits by
the update. Thus $H(B^r\mid U_r,V_r)=rh_p$ exactly. The
bounds coincide and give the stated stationary law. This uses
the common bias of the opening statement.

## Uniform conditional means

For fixed $\ell$ let $Z_L$ be the vector of $4^\ell$ joint
frequencies in a piece of length $L\ge\ell$. Write
$b(p)_{u,v}=\beta_p[u]2^{-\ell}$. The form of `reflection_means`
we need is
$$
 \sup_{p\in I,\,(M,C)}
 \left\|\mathbb E_{p,M,C}Z_L-b(p)\right\|_\infty\longrightarrow0 ,
$$
with the supremum over the allowed initial lines. If this
failed, choose lengths tending to infinity and violating lines
and parameters. Pass to a subsequence with $p_L\to p\in I$
and with the mean line laws
$$
 \rho_L=\frac1L\sum_{i=0}^{L-1}\mathcal L(M_i,C_i)
$$
converging weakly to $\rho$. The line space is compact by
diagonal extraction of the residues. Both choices of the input
bit give continuous updates there. For any continuous test
$\varphi$ the one-step conditional mean $P_{p_L}\varphi$
therefore tends uniformly to $P_p\varphi$, by linearity in
the bias. Telescoping gives
$$
 \left|\int(P_{p_L}\varphi-\varphi)\,d\rho_L\right|
       \le 2\|\varphi\|_\infty/L ,
$$
so $\rho$ is stationary at $p$.

For a fixed block pair, its probability from a line depends
only on the line modulo $2^\ell$ and polynomially on the
bias. Integrating this probability against $\rho_L$ gives
the expected frequency using all $L$ starts with continuation.
Removing the last $\ell-1$ starts changes it by at most
$(\ell-1)/L$. Thus the limiting expectation is the stationary
vector $b(p)$, contradicting the violations since $b(p_L)\to b(p)$.
Given all preceding columns from a fixed initial line, the
current line is known and still allowed. The input bits ahead
are fresh. The same uniform bound therefore holds for the
conditional mean on every such piece.

## Complete windows and the exponential bound

Use the single target case of `entropy_concentration`. The
probability is zero for $\epsilon\ge1$. For $0<\epsilon<1$
choose an integer $L\ge8\ell/\epsilon$ large enough that
every conditional mean above is within $\epsilon/4$ of $b(p)$
in maximum norm. This choice depends only on $\ell,\epsilon,I$.
If $n\ge8L/\epsilon$, take $k=\lfloor n/L\rfloor$ successive
full pieces of length $L$. Averaging their frequency vectors
weights all retained windows equally. The fraction omitted
from the $n-\ell+1$ complete windows is
$$
 1-\frac{k(L-\ell+1)}{n-\ell+1}
 \le\frac Ln+\frac{\ell-1}L\le\epsilon/4 .
$$
This bounds the change in each frequency. The average of
conditional means differs from the target by at most another
$\epsilon/4$.

In each coordinate let $D_j'$ be the observed frequency in
piece $j$ minus its conditional mean given the earlier pieces.
Then $|D_j'|\le1$ and the conditional mean is zero.
The chord of $e^{tx}$ on $[-1,1]$ bounds its conditional
exponential moment by $\cosh t\le e^{t^2/2}$. Iterating over
pieces and using $t=\pm\epsilon/2$ bounds the probability
that the average differs from zero by more than $\epsilon/2$
by $2\exp(-k\epsilon^2/8)$. A union bound and $k\ge n/(2L)$
give
$$
 \Pr\{\|Z_n-b(p)\|_\infty>\epsilon\}
 \le 2\cdot4^\ell\exp\left(-\frac{n\epsilon^2}{16L}\right).
$$
Increase the prefactor to cover $\ell\le n<8L/\epsilon$.
This proves the estimate for every allowed initial line, as
in `reflection_uniform` with the two input biases equal.
Taking $M=-1$, $C=a\in\mathbb Z$ gives the claimed reflection
without any conditioning on the number of ones.
