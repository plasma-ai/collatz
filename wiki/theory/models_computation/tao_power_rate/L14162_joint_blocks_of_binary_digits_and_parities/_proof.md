---
name: theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities/_proof
desc: |
  At a uniform position, estimate the entropy left in the two
  blocks after revealing the slope and intercept. A strict loss
  at any other candidate limit bounds the number of prefixes
  that can approach it.
tags: []
sources: []
created: 2026-12-22T05:55:36Z
updated: 2026-12-22T05:55:36Z
---

# theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities/_proof

***

For [[theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities/_index|L14162]]
we derive the entropy bound for finite rows in
`paper/parts/p03_long_parity_words/joint_digits.tex` and use it
to count prefixes. The labels beginning with `entropy_` below
refer to that file. Write $Z^r$ for the first $r$ letters of a
record $Z$, $S$ for the left shift and $[x]_r$ for the least
nonnegative residue modulo $2^r$.

## Recovering prefixes

Use the lifting identity of `lemma_parity_bijection` in
`paper/parts/front_matter/conventions_and_engines.tex`. Write
$J_i(x)$ for the number of odd departures before time $i$.
For $x,z\in\mathbb Z_2$ and $0\le i\le r$,
$$
 T^i(x+2^rz)-T^ix=2^{r-i}3^{J_i(x)}z.
$$
Indeed the difference is even before step $r$, so both starts
take the same branch, multiplying the difference by $1/2$ or
$3/2$. At $i=r$ the two lifts with $z=0,1$ have opposite
parities. Induction from the empty word proves the bijection
between residues and parity words at every length.

Write $q$ for its inverse, also on infinite words by compatible
reduction, and $d(u)=\sum_{i\ge0}2^iu_i$ for digit decoding.
If two words first differ at $j$, the difference of either
decoder's values has $2$-adic valuation $j$. Both words agree
modulo $2^j$ after decoding and differ modulo $2^{j+1}$.
The affine map with odd slope permutes all residues, including
for a negative slope. Thus either prescribed row recovers $X_n$
and its partner, prefix by prefix.

## Information on stationary sequences

Use entropy $H$ in bits with $0\log_2 0=0$. For finite laws
the chain rule follows by factoring masses, and concavity
gives $H(V\mid U)\le H(V)$. Comparison with any law $b$
positive on the support of $a$ gives
$H(a)\le-\sum a_j\log_2 b_j$ by Jensen applied to $b_j/a_j$.
In particular on $m$ points only the uniform law attains
$\log_2 m$. These are the finite cases of `lem_probability_entropy`
in `paper/parts/p07_machinery/probability_and_analysis.tex`.

For a stationary finite-alphabet law $\lambda$ let
$h(\lambda)=\lim_r H_\lambda(Z^r)/r$, the infimum by
subadditivity. We need the following form of
Shannon–McMillan–Breiman. For the stationary law and its
ergodic components $\lambda_z$,
$$
 \frac{-\log_2\lambda[Z^r]}r\longrightarrow h(\lambda_Z)
 \quad\text{almost surely and in }L^1 .
$$
Here $Z$ has law $\lambda$. In the ergodic case the limit is
$h(\lambda)$. The paper cites Gray, *Entropy and Information
Theory*, Theorem 3.1.1, (3.1)–(3.4), for this step in
`entropy_projection` and `entropy_affine`. We give the argument.

**Shift averages.** For integrable $f$ put
$A_nf=n^{-1}\sum_{i<n}f\circ S^i$. Then $A_nf$ tends almost
surely to the conditional mean given the invariant events
$\mathcal I$. To see this, for integrable $g$ write
$M_n=\max(0,\max_{1\le k\le n}kA_kg)$ and $M_0=0$. From
$M_n=\max(0,g+M_{n-1}\circ S)$ we have
$$
 g\,\mathbf 1_{\{M_n>0\}}\ge M_n-M_n\circ S .
$$
Integration and passage to the limit give
$\int_{\{\sup_k A_kg>0\}}g\,d\lambda\ge0$.
For bounded $f$, the upper limit $\bar f$ of $A_nf$ is
invariant. Apply the inequality to $g=f-\bar f+\delta$ for
$\delta>0$. The set of integration has full measure. Sending
$\delta$ to zero gives $\int\bar f\le\int f$. Applying this
to $-f$ gives the reverse inequality for the lower limit.
The limits agree almost surely, and integration on each invariant
event identifies their value. For integrable $f$ choose bounded
$f_j$ with $\|f-f_j\|_1\le2^{-2j}$. The same maximal inequality
for $|f-f_j|-2^{-j}$ bounds the probability of
$\sup_n A_n|f-f_j|>2^{-j}$ by $2^{-j}$. The conditional means
have the same error bound by Markov's inequality. Summability
gives the assertion.

In particular, for almost every $z$ the limiting cylinder
frequencies define $\lambda_z$. The cylinder masses are
consistent, stationary by telescoping and give the conditional
law given $\mathcal I$. Under $\lambda_z$ these same limits
equal their values at $z$ almost surely, since each is invariant
and there are only countably many cylinders. Thus $\lambda_z$
is ergodic. Indeed integrating the averages over any invariant
event under $\lambda_z$ makes that event independent of all
cylinders and hence of itself.

**Information of a prefix.** For each letter $a$ set
$p_k(a)=\Pr(Z_0=a\mid Z_1,\ldots,Z_k)$. These bounded
martingales converge almost surely to the probabilities given
the whole future. For completeness, for rational $b<c$ sum
the increments from each first value at most $b$ until the
next value at least $c$, up to a fixed horizon. The decision
to include an increment uses only earlier values, so the sum
has mean zero. Each completed crossing contributes at least
$c-b$ and an unfinished one at least $-1$. The expected number
of crossings is bounded by $1/(c-b)$ at every horizon.
Hence almost surely no rational interval is crossed infinitely
often. Integrating the limits on future cylinders identifies
the conditional probabilities.

Let $g_k=-\log_2 p_k(Z_0)$. On an alphabet of size $m$,
$$
 \Pr\{\sup_k g_k>t\}\le m2^{-t}.
$$
For each $a$ split by the first $k$ with $p_k(a)<2^{-t}$.
This event depends only on the first $k$ future letters, so
its intersection with $\{Z_0=a\}$ has at most $2^{-t}$ times
the mass of the event. Sum over $k$ and $a$. Thus
$G=\sup_k g_k$ is integrable and $g_k$ tends to a finite $g$
almost surely. Factoring from the last letter to the first,
$$
 -\log_2\lambda[Z^r]=\sum_{i<r}g_{r-1-i}\circ S^i .
$$
After division by $r$ we can replace these functions by $g$.
Except for the last $k$ terms the error is bounded by
$A_r(\sup_{j\ge k}|g_j-g|)$. Its limit decreases to zero as
$k\to\infty$ by the shift average formula and domination by
$2G$. For fixed $k$ the last terms contribute $o(1)$ almost
surely since $\sum_{i\ge1}\Pr(G\circ S^i>\delta i)<\infty$
for every $\delta>0$. Thus the limit is $\int g\,d\lambda_Z$.

Every invariant event is measurable modulo null sets in the
whole future, since it equals its inverse shift. Consequently
the limiting probabilities $p_\infty(a)$ are also conditional
probabilities given the future under almost every $\lambda_z$.
Indeed for each future cylinder $D$ we have
$$
 \int_D(\mathbf 1_{\{Z_0=a\}}-p_\infty(a))\,d\lambda_z
 =\mathbb E_\lambda\!\left[
    \mathbf 1_D(\mathbf 1_{\{Z_0=a\}}-p_\infty(a))
      \mid\mathcal I\right](z)=0
$$
almost surely. These tests are countable and determine the
conditional probabilities.
For any stationary law the rate is the limit of
$H(Z_0\mid Z_1,\ldots,Z_k)$ by the reverse chain rule. This
is the mean entropy of the limiting probability vector by
bounded convergence. Applying this under $\lambda_z$ identifies
$\int g\,d\lambda_z=h(\lambda_z)$. Finally, the probability
of information exceeding $rt$ is at most $m^r2^{-rt}$ by
counting words. This proves uniform integrability after division
by $r$ and gives the claimed $L^1$ convergence.

## Slope entropy

We prove `entropy_slope` for a stationary process $(B_i,M_i)$
with $B_i$ in a finite alphabet and $M_i\in\mathbb Z_2^\times$
satisfying $M_{i+1}=3^{g(B_i)}M_i$, with $g$ integer-valued.
Put $U_r=[M_0]_r$ and $D_i=\{g(B_i)\ne0\}$. If
$\Pr(\bigcup_{i\ge0} D_i)=1$ and $\Pr(D_0,U_r=t)\le K2^{-r}$ for
all $t$ and $r\ge3$, with a fixed $K$, then
$$
 H(U_r\mid B^r)=r-o(r).
$$

Indeed, given $B^i$, the residues $[M_i]_k$ and $U_k$ determine
each other. For fixed $k$ the chain rule for $H(B^r\mid U_k)$
therefore sums
$$
 H(B_i\mid B^i,[M_i]_k),\qquad 0\le i<r .
$$
Dropping the earliest column and using stationarity shows that
the terms are nonincreasing. Their average tends to the column rate
$s=h(\mathcal L(B))$, since $U_k$ costs at most $k$ bits.
Each summand is therefore at least $s$ for every $k$. Now
take $k=r$ to obtain
$$
 H(U_r)-H(U_r\mid B^r)
 \le H(B^r)-rs=o(r).
$$
Until the first change the slope remains fixed. If $p_L$ is
the probability of a change before $L$, the mass with such a
change and $U_r=t$ is at most $KL2^{-r}$ by summing over its
first possible dates. Conditioning on the event indicator gives
$H(U_r)\ge p_L(r-\log_2(KL/p_L))$ for $p_L>0$. First let
$r\to\infty$, then $L\to\infty$, using $p_L\to1$.

For later use, multiplication by three on odd residues modulo
$2^r$ for $r\ge3$ has two cycles of length $2^{r-2}$, given
by $1,3$ and $5,7$ modulo eight. Indeed $3^2-1$ has valuation
three and each further squaring increases the valuation by
one, since $3^{2^j}+1$ has valuation one for $j\ge1$.
Thus the order is $2^{r-2}$ and each indicated pair of classes
is invariant and has that size.

## Projection of two blocks

Here is `entropy_projection` with the two decoder choices.
Let $B=(A,E)$ be a stationary binary pair of law $\mu$ with
$$
 q(E)=C+M\mathcal D(A),\qquad \mathcal D=d\ \text{or}\ q,
 \qquad C\in\mathbb Z_2,\quad M\in\mathbb Z_2^\times .
$$
The parameters may be random and dependent on the pair. Put
$U_r=[M]_r$, $V_r=[C]_r$. If $H(U_r\mid B^r)=r-o(r)$, then
$$
 \limsup_{r\to\infty}\frac{H(B^r\mid U_r,V_r)}r
 \le P(\mu),\qquad
 P(\mu)=\int (h(\mu_z)-1)_+\,d\mu(z),
$$
where $x_+=\max(x,0)$ and $\mu_z$ is the component at $z$.

For a positive-mass word pair $w=(u,v)$ of length $r$ let
$$
 I_j(w)=-\log_2\mu[w^j],\qquad
 K_r(w)=\min_{0\le j\le r}\{r-j+I_j(w)\},\qquad I_0=0 .
$$
Write $P_t(w)=[q(v)-t\mathcal D(u)]_r$ and let $Q_t$ be its
law for $w=B^r$. Average over all residues $t$, even ones
included. The collision estimate `entropy_collision` is
$$
 2^{-r}\sum_t Q_t(P_t(w))
 \le\sum_{j=0}^r 2^{j-r}\mu[w^j]\le(r+1)2^{-K_r(w)} .
$$
Indeed if $u'$ first differs from $u$ at $j<r$, equality of
intercepts requires
$$
 t(\mathcal D(u')-\mathcal D(u))\equiv q(v')-q(v)\pmod{2^r}.
$$
The coefficient has valuation $j$, so $v'$ shares the first
$j$ letters of $v$ and at most $2^j$ residues $t$ work. When
$u'=u$ we must have $v'=v$, giving the term $j=r$.

On $U_r=t,V_r=b$ compare the conditional masses of $B^r$
with $\mu[w]/Q_t(b)$ on the fiber $P_t(w)=b$. This gives
$$
 H(B^r\mid U_r,V_r)
 \le \mathbb E\big[I_r(B^r)+\log_2 Q_{U_r}(V_r)\big].
$$
Given $B^r=w$ put $p_t=\Pr(U_r=t\mid B^r=w)$. Jensen applied
to $Q_t(P_t(w))/p_t$ with weights $p_t>0$ bounds the conditional
mean of the logarithm on the right by
$$
 \log_2\sum_t Q_t(P_t(w))-H(U_r\mid B^r=w).
$$
Thus the entropy is at most $\mathbb E(I_r-K_r)$ plus
$\log_2(r+1)+r-H(U_r\mid B^r)=o(r)$.

For $s_z=h(\mu_z)$ the information limit gives
$\max_{0\le j\le r}|I_j(z)-js_z|=o(r)$ almost surely,
since finitely many initial errors are bounded and subsequent
errors are at most an arbitrarily small multiple of $j$.
Hence $K_r/r\to\min(1,s_z)$. As $0\le I_r-K_r\le I_r$,
uniform integrability proves the bound with $P(\mu)$.

**Equality with a prescribed marginal.** Suppose either
coordinate $R$ has stationary ergodic law $\nu$ of rate $h>0$,
and call the other $W$. Then $P(\mu)\le h$, with equality
only if $(R,W)$ has law $\nu\otimes\beta$ for independent
fair bits $\beta$. Indeed the limiting frequencies of $R$
give the same marginal $\nu$ on almost every component.
Each component rate is at most $h+1$. Since $h>0$, equality
in the integral requires rate $h+1$ on almost every component.
On each such component $H(W^r\mid R^r)/r\to1$. These conditional
entropies are subadditive by stationarity and the chain rule,
so the ratio equals one at every length. The conditional
block is uniform for each positive-mass input word. This gives
the same product on almost every component and proves the
assertion, as in `entropy_product`.

## A uniform position in a finite pair

Give $X_n$ any law on $\{0,\ldots,2^n-1\}$. Continue its digits
$A$ by zeros and take all parities $E$ of $Y_n=c_n+m_nX_n$.
Write $B=(A,E)$ and put
$$
 L_n(B)=\frac1n\sum_{i=0}^{n-1}\delta_{S^i B}.
$$
If $\mathbb E L_n(B)\to\mu$ on cylinders along a subsequence,
then $\mu$ is stationary and on that subsequence
$$
 \limsup_{n\to\infty}H(X_n)/n\le P(\mu).
$$
This is `entropy_rows`. To prove it retain a subsequence
attaining the upper limit. After $i$ letters set
$$
 C_i=T^i(c_n+m_n[X_n]_i),\qquad M_i=m_n3^{J_i(Y_n)}.
$$
Both are known from the digits already read. Lifting gives
the relation and update of `entropy_state`,
$$
 \begin{aligned}
 q(S^i E)&=C_i+M_i d(S^i A),\\
 M_{i+1}&=3^{E_i}M_i,\qquad
 2C_{i+1}=3^{E_i}(C_i+M_iA_i)+E_i.
 \end{aligned}
$$
The update follows by removing the first unread digit and
applying the indicated branch of $T$.

Choose $I$ uniform on $0,\ldots,n-1$ independently of $X_n$.
Pass to a further subsequence on which $(S^I B,C_I,M_I)$
has a limiting law, writing $(B,C,M)$ for the limit. This
uses compactness, or diagonal extraction for all finite blocks
and residue precisions. The relation is closed and the update
continuous on it, since division by two is continuous on the
even $2$-adic integers.
A shift in the average changes only the two end terms. Hence
the limit is stationary under the update, with pair law $\mu$.

Write $U_r=[M]_r$, $V_r=[C]_r$. At finite $n$ the entropy of
the next $r$ digits given $I$ and the preceding digits is
$$
 \frac1n\sum_{j=0}^{n-1}\min(r,j+1)H(A_j\mid A^j)
 \ge\frac rn H(X_n)-\frac{r(r-1)}{2n}.
$$
Indeed each bit occurs for $\min(r,j+1)$ cuts and costs at
most one bit. The padded digits cost nothing. Keeping only
the two parameter residues from the past and including the
next $r$ parities can only increase this conditional entropy.
The finite tables converge at fixed $r$. Thus in the limit
$$
 \limsup_n H(X_n)/n\le H(B^r\mid U_r,V_r)/r.
$$

As in `entropy_cut` the event $E=0^\infty$ lies in its own
inverse shift and has the same mass, so it is invariant up
to null sets. On this part the two residues determine $B^r$,
since $C+Md(A)=0$ and $M$ is a unit. These components have
rate at most one. On the complementary part, if of positive
mass, normalize and retain stationarity. In the equation for
the slope law the terms with $E_0=0$ cancel, leaving
$$
 \Pr(U_r=t,E_0=1)=\Pr([3M]_r=t,E_0=1).
$$
These masses are constant on each cycle, hence at most
$4\cdot2^{-r}$ for $r\ge3$. Some odd step occurs almost surely
here, so the slope estimate applies with $g(B_i)=E_i$.
Apply the projection bound with $\mathcal D=d$. Revealing
the invariant event costs at most one bit. After division
by $r$ and passage to the limit the two parts give $P(\mu)$,
since the event separates entire components. This proves the
row bound even if one part has zero mass.

## Counting and sampling

Order the pair as $(R,W)$, sampled row first. Swapping coordinates
preserves the component rates. Also $H(R^n)=H(X_n)$ by the
bijection. Every limit of $L_n(R,W)$ is stationary by telescoping.
Almost surely every such limit has first marginal $\nu$ by the
shift averages of the one sample. Indeed for any fixed length
$\ell$ at most $\ell-1$ of the $n$ positions use a continuation,
so the empirical mass differs from the complete-window frequency
by at most $(\ell-1)/n$.

Fix a stationary candidate $\mu$ with that marginal other than
$\nu\otimes\beta$. We have $P(\mu)<h$. There is an open convex
neighborhood of $\mu$ and some $0<\eta<h$ such that for every
large enough $n$ and each allowed coefficient pair, at most
$2^{(h-\eta)n}$ sampled words have empirical law in the
neighborhood. Otherwise use a shrinking basis of neighborhoods
defined by finitely many cylinder inequalities. Choose
$\eta\downarrow0$, increasing lengths and violating coefficient
pairs and word lists. Use the uniform law on each list.
By convexity the mean empirical laws tend to $\mu$. The entropy
per letter has lower limit at least $h$, contradicting the row
bound.

Choose a countable subcover of these candidates, possible since
cylinder probabilities give a countable base using rational
intervals. For one neighborhood and the prescribed coefficient
sequences, the probability of a listed word whose prefix mass
is at most $2^{-(h-\eta/2)n}$ is at most $2^{-\eta n/2}$
for all sufficiently large $n$. These probabilities are summable.
The mass condition holds eventually almost surely by the ergodic
information limit for $\nu$. Hence almost surely each neighborhood
is visited only finitely often, simultaneously for the countable
cover. No candidate in the cover can be a limit point.

Compactness now gives convergence to $\nu\otimes\beta$.
Removing incomplete windows gives the stated limit on every
cylinder at once. Only the count of words was uniform over
coefficient pairs. The probability estimate used one prescribed
pair at each length.
