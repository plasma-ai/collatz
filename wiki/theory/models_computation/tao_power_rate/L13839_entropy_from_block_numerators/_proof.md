---
name: theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_proof
desc: |
  Average a unit multiplier before revealing
  the observed sum. Couple at fixed piece
  counts to retain the coefficients between
  pieces. Then transfer the addition estimate
  by conditioning a uniform digit.
tags: []
sources: []
created: 2026-12-13T13:29:16Z
updated: 2026-12-13T13:44:42Z
---

# theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_proof

[[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_index|..]]

***

Use the notation of the statement.

## 1. A short interval of digits

Let $s=2$ if $a<1$ and $s=3$ otherwise. Multiply $P$
by the unit $3^{-m}$ in the first case and $2^{-d}$
in the second. Modulo $Q$ the two series are respectively
$$
 \sum_{i=1}^m 2^{s_i}3^{-i},\qquad
 \sum_{i=1}^m 3^{i-1}2^{-H_i},\quad H_i=d-s_{m+1-i}.
$$
Read the first in forward binary order. Read the second
in reverse word order, one trit per one. Begin with the
corresponding infinite independent model. At two use
independent letters of bias $p$. At three take $H_0=0$
and independent differences $H_i-H_{i-1}$ with masses
$p(1-p)^{g-1}$ at $g\ge1$. Denote the first $b$ base $s$
digits of the resulting series by $V$, read from the low end.

For a random residue $Z$ write $I_Z(i)$ for minus the log
of the probability of its sampled first $i$ digits. We need
$$
 E\max_{0\le i\le b}(\alpha i\log s-I_V(i))_+
       =O_p(\sqrt b+\log(2b)).                              \tag{3}
$$
At two, the first $i$ letters determine the first $i$
digits bijectively. Changing just the last letter toggles
the last digit without changing earlier digits. Hence
$I_V(i)$ is a sum of independent information increments
of mean $h$. Apply the $L^2$ maximal inequality to the
centered sums.

At three the information of the first $i$ gaps has independent
increments of mean $h/p=\alpha\theta$ and finite variance.
Its excess over $I_V(i)$ is the conditional information of
these gaps given the trits. To recover the gaps for $i\ge1$
it suffices to give
$$
 H_i,\qquad B_i=\left\lfloor 3^{-i}
        \sum_{\ell=1}^i 3^{\ell-1}2^{H_i-H_\ell}\right\rfloor .
$$
The trits and $H_i$ give the sum modulo $3^i$, so $B_i$
gives the full integer. Subtract $3^{i-1}$ when $i>1$.
The binary valuation is the last gap, since the remaining
factor is odd. Divide out that power of two and repeat.
The duration supplies the first gap.

As $1/p\le\theta$, for each $\ell\le i\le b$,
$$
 H_i-H_\ell-(i-\ell+1)\theta
       \le 2\max_{k\le b}|H_k-k/p|.
$$
Consequently $E\max_{1\le i\le b}\log(2+B_i)$ is
$O_p(\sqrt b+\log(2b))$ by the same maximal inequality,
and $E\log(2+H_b)=O_p(\log(2b))$. Compare the conditional
masses of the pairs to reference masses proportional to
$(1+H_i)^{-2}(1+B_i)^{-2}$. Given the trits, the probability
that the actual information exceeds minus the log reference
mass by $u$ is at most $2^{-u}$ by summation. A union bound
over $i$ and integration give (3).

Let $U$ be arbitrary modulo $s^b$, independent of $V$.
Independently choose $C$ uniformly among powers of the other
prime modulo $s^b$. For $1\le k\le b$ this projects to the
uniform law on at least $s^k/4$ residues modulo $s^k$.
Indeed $v_3(2^{2\cdot3^i}-1)=1+i$ and
$v_2(3^{2\cdot2^i}-1)=3+i$ by successive cubing and
squaring. The small moduli satisfy the bound directly.

Fix samples of $V,U$. For an independent pair of copies,
average over $C$ the probability of producing the same
$[V+CU]_{s^b}$ as the fixed pair. A difference of valuation
$i<b$ in $U$ requires both prefixes of length $i$ to match
and specifies at most one residue of $C$ modulo $s^{b-i}$.
Including equality at $i=b$, the average is bounded by
$$
 4\sum_{i=0}^b s^{-(b-i)}2^{-I_V(i)-I_U(i)} .
$$
Also $E\max_i(I_U(b)-I_U(i)-(b-i)\log s)=O(\log(2b))$.
Indeed there are at most $s^{b-i}$ continuations, so the
probability of excess above $u$ at a given $i$ is at most
$2^{-u}$. Use Jensen's inequality for minus log and bound
the sum by $b+1$ times its largest term. By (3) and
$$
 (b-i)\log s+\alpha i\log s+I_U(i)
 \ge\alpha b\log s+(1-\alpha)((b-i)\log s+I_U(i))
$$
we obtain
$$
 H([V+CU]_{s^b}\mid C)
 \ge\alpha b\log s+(1-\alpha)H(U)
                    -O_p(\sqrt b+\log(2b)).                 \tag{4}
$$

## 2. A uniform word at fixed count

Scale $D$ by the same unit as $P$. Apply the chain rule to
successive groups of $b$ low-to-high digits of the sum. In
the term beginning at digit $i$ also give the first $i$
digits of the scaled $D$ and the actual preceding letters at
two, or preceding gaps at three. These determine the earlier
sum digits and the full contribution of the revealed word.
After subtracting the known contribution including the carry
and removing the first $i$ digits, the next series is multiplied
by $3^{-J_i}$ at two, or by $2^{-H_i}$ at three. Here $J_i$
is the number of ones among the first $i$ letters. Scaling by
the inverse unit leaves the new series plus the next $b$
digits of the other summand multiplied by $3^{J_i}$ or
$2^{H_i}$. Negating the whole sum if necessary just changes
the independent summand.

Fix $b$ and omit a fixed positive fractional margin at both
ends. Uniformly over the remaining cuts the following facts
apply as $d$ increases.

- In mean conditional total variation the next series digits
  have the law of $V$ up to $o(1)$. The remaining proportion
  of ones tends to $p$ in probability, and drawing a fixed
  number of letters without replacement gives the independent
  limit. At two this proportion estimate follows from
  hypergeometric variance. At three apply the same variance
  bound to the two reverse counts at positions a fixed small
  fraction of $d$ on either side of $id/m$. This locates
  $H_i=id/m+o_{\Pr}(d)$. Truncate the next $b$ gaps to a fixed
  total number of letters, then let that bound tend to infinity
  using the independent limit.
- The multipliers tend in total variation to the uniform law
  used in (4). Indeed the masses at $k$ for $J_i$ and $H_i$
  respectively are proportional to
  $$
   \binom i k\binom{d-i}{m-k},\qquad
   \binom{k-1}{i-1}\binom{d-k}{m-i}.
  $$
  Both sequences are unimodal by consecutive ratios. The
  maxima occur within bounded distance of $im/d$ and $id/m$
  respectively, again by the ratios. Dividing by $\binom d m$
  and using Stirling's bounds gives maximum mass $O(d^{-1/2})$
  with constants depending on $p$ and the margin. The sum of
  absolute first differences is twice the maximum. Thus masses
  of any two adjacent classes modulo a fixed period differ by
  $o(1)$, proving the assertion.

Let $U_r$ have the law of the next group of the independent
summand given its first $i$ digits $r$. Let $V_R$ be the
next series digits given word history $R$ and $C_R$ the
corresponding multiplier. The chain rule term is bounded
below by
$$
                    E_r E_R H([V_R+C_R U_r]_{s^b}),
$$
with independent summands inside each entropy. The multiplier
is fixed at a given history. Replace the noise
law first, using uniform continuity of entropy on the fixed
alphabet. Now average the multiplier, still at that same law
of the other summand. This gives (4) up to $o(1)$ uniformly in
that conditional law. Summing by the chain rule proves (1) by
first sending $d$ to infinity, then $b$ to infinity and the
margin to zero. The omitted groups cost at most their total
bit capacity, including the last partial group.

## 3. Giving counts on short pieces

Write $J=o(N)$ for the relative entropy in (2). Choose
$\ell\to\infty$ with $\ell(1+J)=o(N)$. Partition each block
into pieces of length $\ell$ allowing a last shorter piece.
Give all piece counts at cost $o(N)$. At fixed counts compare
to independent uniform pieces of the indicated counts.
By the chain rule the mean conditional relative entropy to
this comparison law is at most $J$.

Couple pieces successively, using at each step maximal
coupling between the actual conditional law given its past
and the uniform piece law. The second marginal is the
product law. By Pinsker's inequality and Cauchy–Schwarz,
the expected length of differing pieces is
$O(\ell\sqrt{(N/\ell+K)J})=o(N)$. Give one flag per piece
and both strings on the differing pieces. At cost $o(N)$
in entropy this specifies the shift of the full numerator,
since the counts agree at every boundary. The translation
hypothesis compares the two conditional observation
entropies in either direction at additional cost $\log C$.

For any fixed tolerance and fixed positive fraction, the
event that pieces outside tolerance of bias $p$ occupy at
least that fraction has exponentially small product
probability. Apply binomial tails and independence, summing
over $2^{o(N)}$ subsets of full pieces. The shorter pieces
cost $o(N)$ length. Binary data processing bounds the actual
probability of any event of product probability $\le2^{-cN}$
by $(J+1)/(cN)$. Thus with probability tending to one, all
but $o(N)$ length has proportions $p+o(1)$, using slowly
decreasing tolerances.

Fix such counts. Estimate (1) still holds for each whole
block in the product comparison with error $o(N)$. Indeed
read the piece contributions in the order of their digits,
forward for bits, backward for trits. At each piece, give the
previous pieces and the preceding digits of the independent
summand. As in Section 2, after removing known shifts and
a fixed unit, (1) applies to the piece with any independent
summand given its past. The digits read there have length
the piece length at two or its count at three. Sum by the
chain rule, charging the exceptional pieces their capacity.
The errors are uniform by (1) and the choice of tolerances.

Within a block of length $d$ and count $m$, every string at
these piece counts has maximal prefix count deviation from
bias $p$ of size $o(N)$ by allowing one whole piece at a cut.
For each term of its numerator,
$$
 s_i+\theta(m-i)=a d+(1-a)s_i+o(N)
                     \le \log Q(d,m)+o(N).
$$
Thus the quotient of the numerator by $Q(d,m)$ costs $o(N)$
bits. All estimates in this section hold with $K$ fixed.

## 4. Passing the estimate through the observation

Work under the comparison law at fixed good counts. Write
one block contribution as $bP$, and the remaining integer
as $T$, independent of $P$. Use $Z=[P]_Q$. Take an independent
uniform $U$ in $[0,Q)$ and put
$$
 G=f(T+bU),\qquad D=[U-Z]_Q .
$$
Then $D$ is independent of $(T,P)$. Given $D$ and $f(T+bP)$,
the quotient of $P$ by $Q$ and one wrap of $D+Z$ specify
the translation to the argument of $G$. Hence
$$
 H(f(T+bP))\ge H(G\mid D)-o(N).
$$
Given $G$, the law of $Z$ is unchanged and independent of
the conditional $U$. Apply Section 3 with the minus sign
to find
$$
 \begin{aligned}
 H(D\mid G)&\ge\alpha\log Q+(1-\alpha)H(U\mid G)-o(N),\\
 H(G\mid D)&\ge\alpha H(G)+(1-\alpha)H(G\mid U)-o(N).
 \end{aligned}
$$
The second line uses uniformity of $D$ and $U$. Moreover
$H(G)\ge H(G\mid U)\ge H(f(T))-\log C$ by translation.
Thus we may lower the weight $\alpha$ to $\lambda$ and
use $H(f(T))$ in the second term, up to $o(N)$.

Iterate over the $K$ blocks, conditioning on the previous
replacement choices, which preserves the required independence.
The final conditional law depends on the piece counts only
through the block counts. Bad count vectors have probability
$o(1)$ and cost $O(N)$ bits each, since the full replacement
list has that capacity. Averaging and using the coupling proves
(2).
