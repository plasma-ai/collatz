---
name: theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations
desc: |
  At linear binary precision the least endpoint, the exact odd
  endpoint and the unreduced sum for geometric gaps each have
  relative uniformity on their allowed residues. The profile
  estimate works for independent biases away from zero and one.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients, Acta Arith. 31 (1976), p. 395, Theorem 4.1, (4.1), rational case"
  - "M. Rees, Push-forward of geometric distributions under Collatz iteration: Part 1, arXiv:2404.12279v2 (2024), Conjectures 1 and 4.1 (questions)"
  - "u/lyapunov_weaver, Binary entropy, character decay and weighted resonances for geometric Collatz words, rStation paper 30 v2, equations (8) and (9), Theorems 3 and 6 (identity and comparison)"
id: L14504
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3.
  Use T(2u)=u, T(2u+1)=3u+2 and f(t)=t^2/(1+ln(1/t)).
  (1) For m>=1, x_0>=1 and 0<=K<=cm integers, let x=x_0+3^K u
  with 0<=u<2^m. Prescribe the first m parities outside one
  interval of length >=zeta m and choose them independently
  inside with probabilities of one in [kappa,1-kappa], where
  0<kappa<=1/2, 0<zeta<=1 and c>=0 are fixed. In the interval
  fix disjoint adjacent pairs so every r consecutive positions
  contain a pair start, for an integer r>=3. The profile P gives
  the pair sums and each unpaired letter. Let A require every
  prefix count of ones to belong to its own prescribed set.
  There exists b=b(kappa,zeta,r)>0 such that for every D>0
  sum_pi sup_(l,a,I) abs((2^l/|I|) Pr(A,P=pi,T^m x=a mod 2^l,
  u/2^m in I)-Pr(A,P=pi))=O_{kappa,zeta,r,c,D}(m^(-D)).
  Here 0<=l<=bm, a is any residue and I is an interval in [0,1)
  of length >=2^(l-bm). For equal biases b>=c_(zeta,r) f(kappa)
  with c_(zeta,r)>0.
  (2) Choose a uniform composition x_1+...+x_k=m, x_i>=1, with
  kappa m<=k<=(1-kappa)m and 0<kappa<1/2. Let Y be T^m at
  the least positive start with word 1 0^(x_1-1) ... 1 0^(x_k-1),
  Y_* the odd one of Y and Y+3^k. Set s_i=x_i+...+x_k and
  W=sum_(i=1)^k 3^(k-i)[2^(-s_i)]_(3^i) with least nonnegative
  modular representatives. There is an absolute c_1>0 such that
  for 1<=p<=c_1 m f(kappa), Y and W each have mass
  2^(-p)(1+O_{kappa,D}(m^(-D))) at every residue modulo 2^p,
  and Y_* has twice this asymptotic mass on odd residues and
  none on even ones, for every D>0.
  (3) For independent geometric x_i on positive integers of
  mean mu>1 use kappa=min(1/mu,1-1/mu)/2. The same estimates
  hold for 1<=p<=c_* mu k f(kappa) with an absolute c_*>0
  and relative error O(k^(-D)) for all D>0, uniformly on
  compact intervals of means in (1,infinity). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T18:09:41Z
updated: 2026-12-23T18:09:41Z
---

# theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14504_geometric_gaps_and_continuations/_proof|_proof]]: Encode the binary carries in blocks chosen by their valuations.
Estimate the record length by reading in both directions. Sum
over the frequencies and pass from fixed totals to geometric gaps.

***

For the shortcut map $T(2v)=v$, $T(2v+1)=3v+2$, let $J_j$
count odd sites at times $0,\ldots,j-1$. Set
$$
                    f(t)=\frac{t^2}{1+\ln(1/t)}.
$$

## Three residues from a list of gaps

Let $x_1,\ldots,x_k$ be positive integers in chronological
order, $s_i=x_i+\cdots+x_k$ and $m=s_1$. Write $x$ for the
least positive start whose first $m$ parities form the word
$$
              1\,0^{x_1-1}\cdots1\,0^{x_k-1}.
$$
Put
$$
 Y=T^m x,\qquad
 Y_*=Y+3^k{\bf1}_{Y\text{ even}},\qquad
 W=\sum_{i=1}^k3^{k-i}[2^{-s_i}]_{3^i}.
$$
Brackets give least nonnegative representatives, taking
the inverses modulo the indicated moduli. The endpoint $Y_*$
comes from the least positive odd start with all the gaps
between odd sites exact, including the last one. We have
$Y=[W]_{3^k}$. For $(2,2,1)$ the three integers are $2,29,56$.

For a uniform composition with $k$ parts and total $m$, assume
$\kappa m\le k\le(1-\kappa)m$, $0<\kappa<1/2$. There is an
absolute $c_1>0$ such that for $1\le p\le c_1 m f(\kappa)$,
uniformly in the residue $a\bmod 2^p$ and for each $D>0$,
$$
 \begin{aligned}
 \Pr(Z\equiv a\bmod 2^p)
      &=2^{-p}(1+O_{\kappa,D}(m^{-D}))\quad (Z=Y,W),\\
 \Pr(Y_*\equiv a\bmod 2^p)
      &=2^{1-p}{\bf1}_{a\text{ odd}}(1+O_{\kappa,D}(m^{-D})).
 \end{aligned}
$$

For independent geometric gaps of mean $\mu>1$, put
$q=1/\mu$, so $\Pr(x_i=j)=q(1-q)^{j-1}$ for $j\ge1$.
Take $\kappa=\min(q,1-q)/2$. The estimates hold with relative
error $O(k^{-D})$ for each $D>0$ in the range
$$
                   1\le p\le c_*\mu k f(\kappa)
$$
with an absolute $c_*>0$. The constants in the error depend
only on $D$ and a fixed compact interval of means in $(1,\infty)$.

The bound on $Y_*$ proves
[Rees's Conjecture 1](https://arxiv.org/pdf/2404.12279v2#page=3).
The bound on $W$ gives the conclusion of
[Conjecture 4.1](https://arxiv.org/pdf/2404.12279v2#page=17)
on compact intervals of means. It leaves open the uniform
choice of a positive slope for arbitrarily large means.
For the distinction between $Y$ and $W$, see also
[rStation paper 30, version 2](https://rstation.ai/problems/collatz/papers/30/v2),
equations (8) and (9). The proof below derives the identity.

## The profile estimate

Take $x=x_0+3^Ku$, $0\le u<2^m$, with $x_0\ge1$ and $0\le K\le cm$.
Prescribe the first $m$ parities outside an interval of at least
$\zeta m$ letters. Choose the letters inside independently with
probabilities of one in $[\kappa,1-\kappa]$. Here $c\ge0$,
$0<\zeta\le1$ and $0<\kappa\le1/2$ are fixed. Fix disjoint pairs
of adjacent positions inside the interval so that every $r$
successive positions there contain the start of a pair, for a
fixed integer $r\ge3$. Let $\Pi$ record each pair sum and every
unpaired bit. Let $\mathcal A$ require $J_j\in B_j$ for each
$1\le j\le m$, with the sets $B_j$ fixed in advance.

There exists $b=b(\kappa,\zeta,r)>0$ such that for every $D>0$
$$
 \sum_\pi\sup_{\ell,a,I}\left|
 \frac{2^\ell}{|I|}
 \Pr(\mathcal A,\Pi=\pi,T^mx\equiv a\bmod 2^\ell,u/2^m\in I)
 -\Pr(\mathcal A,\Pi=\pi)\right|
 \ll_{\kappa,\zeta,r,c,D} m^{-D}.
$$
The supremum ranges over $0\le\ell\le bm$, all residues $a$ and
intervals $I\subseteq[0,1)$ with $|I|\ge2^{\ell-bm}$. All biases
equal inside the interval permit $b\gg_{\zeta,r} f(\kappa)$.

For the uniform law on the progression, condition on the ballot
event $J_j\ge\alpha j$ through $m$, $J_m=\lceil\alpha m\rceil$.
Every particular continuation of length $\ell\le b m$ then has
probability $2^{-\ell}(1+O_{\kappa,c,D}(m^{-D}))$ for
$\kappa\le\alpha\le1-\kappa$, with $b\gg f(\kappa)$. This extends
the short continuation range of
[[theory/models_computation/tao_power_rate/L14144_continuation_of_a_ballot_prefix/_index|L14144]].
It makes no assertion about long continuations outside the original range.

## Inputs and limits

The proof uses the rational Subspace Theorem at infinity, two
and three. The pair estimates and the passage to arbitrary
biases are derived here. No earlier continuation estimate or
unproved uniformity conjecture is an input. The result is at
tier 0. Its thresholds are ineffective. It supplies neither an
optimal binary precision nor an iteration of the estimate on a
single starting orbit.
